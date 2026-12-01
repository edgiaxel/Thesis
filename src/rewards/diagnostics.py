"""Pilot P3 diagnostics for PBRS accounting, terminal semantics, occlusion, and Q_init."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any, Sequence

import numpy as np
import torch

from src.algorithms.factory import ALGORITHM_REGISTRY, build_algorithm
from src.rewards.pbrs import compute_speed_headway_exp_potential
from src.utils.checkpoints import CheckpointManager
from src.utils.config import (
    AlgorithmConfig,
    EnvironmentConfig,
    PBRSConfig,
    load_experiment_config,
)
from src.utils.logging_schema import TRAIN_EPISODES_FILENAME
from src.utils.metadata import json_sanitize


def _series_stats(values: Sequence[float]) -> dict[str, float]:
    arr = np.asarray(values, dtype=np.float64)
    if len(arr) == 0:
        return {"mean": math.nan, "std": math.nan, "min": math.nan, "max": math.nan}
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def audit_train_episodes_csv(train_csv: Path) -> dict[str, Any]:
    """Audit separated training episode rewards against additive PBRS conservation."""
    if not train_csv.exists():
        raise FileNotFoundError(f"Training episodes CSV not found: {train_csv}")

    ep_r_env: list[float] = []
    ep_f_shaping: list[float] = []
    ep_r_train: list[float] = []
    additive_errors: list[float] = []
    terminated_count = 0
    truncated_count = 0
    crashed_count = 0

    with train_csv.open("r", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            r_env = float(row["ep_r_env"])
            f_shap = float(row["ep_f_shaping"])
            r_train = float(row["ep_r_train"])
            ep_r_env.append(r_env)
            ep_f_shaping.append(f_shap)
            ep_r_train.append(r_train)
            additive_errors.append(abs(r_train - (r_env + f_shap)))
            if str(row["terminated"]).lower() == "true":
                terminated_count += 1
            if str(row["truncated"]).lower() == "true":
                truncated_count += 1
            if str(row["crashed"]).lower() == "true":
                crashed_count += 1

    mean_abs_env = float(np.mean(np.abs(ep_r_env))) if ep_r_env else 0.0
    mean_abs_shap = float(np.mean(np.abs(ep_f_shaping))) if ep_f_shaping else 0.0
    return json_sanitize(
        {
            "n_episodes": len(ep_r_env),
            "terminated_count": terminated_count,
            "truncated_count": truncated_count,
            "crashed_count": crashed_count,
            "max_additive_error": float(max(additive_errors)) if additive_errors else 0.0,
            "ep_r_env": _series_stats(ep_r_env),
            "ep_f_shaping": _series_stats(ep_f_shaping),
            "ep_r_train": _series_stats(ep_r_train),
            "abs_shaping_to_env_ratio": float(mean_abs_shap / max(mean_abs_env, 1e-9)),
        }
    )


def _ground_truth_d_front(env: Any, pbrs_config: PBRSConfig) -> float | None:
    ego = getattr(env.unwrapped, "vehicle", None)
    road = getattr(env.unwrapped, "road", None)
    if ego is None or road is None:
        return None
    half_lane = 0.5 * float(pbrs_config.lane_width_m)
    max_dist = float(pbrs_config.perception_distance_m)
    ego_x = float(ego.position[0])
    ego_y = float(ego.position[1])
    candidates: list[float] = []
    for vehicle in road.vehicles:
        if vehicle is ego:
            continue
        dx = float(vehicle.position[0]) - ego_x
        dy = float(vehicle.position[1]) - ego_y
        if 0.0 < dx <= max_dist and abs(dy) < half_lane:
            candidates.append(dx)
    return float(min(candidates)) if candidates else None


def audit_pbrs_live_rollout(
    env_config: EnvironmentConfig,
    pbrs_config: PBRSConfig,
    eval_seeds: Sequence[int],
    model: Any | None = None,
    policy_seed: int = 0,
) -> dict[str, Any]:
    """Audit live PBRS steps for terminal zeroing, truncation, bounds, and 4-neighbor occlusion."""
    if not eval_seeds:
        raise ValueError("eval_seeds must contain at least one seed")

    from src.environments.factory import make_env

    env = make_env(env_config=env_config, pbrs_config=pbrs_config)
    rng = np.random.default_rng(int(policy_seed))

    step_additive_errors: list[float] = []
    r_env_vals: list[float] = []
    f_shaping_vals: list[float] = []
    r_train_vals: list[float] = []
    phi_prev_vals: list[float] = []
    phi_next_vals: list[float] = []

    terminated_steps_count = 0
    terminated_phi_next_nonzero_count = 0
    truncated_steps_count = 0
    truncated_phi_next_vals: list[float] = []

    gt_present_steps = 0
    occlusion_drop_steps = 0
    both_present_abs_errs: list[float] = []
    phi_discrepancies: list[float] = []

    try:
        lanes_count = int(getattr(env.unwrapped, "config", {}).get("lanes_count", 4))
        for eval_seed in eval_seeds:
            obs, _ = env.reset(seed=int(eval_seed))
            done = False
            while not done:
                if model is not None:
                    action, _ = model.predict(obs, deterministic=True)
                    action_val = (
                        int(action) if np.ndim(action) == 0 else int(np.asarray(action).item())
                    )
                else:
                    action_val = int(rng.integers(0, 5))

                obs_next, r_train, terminated, truncated, info = env.step(action_val)
                pbrs = info["pbrs"]
                r_env = float(pbrs["r_env"])
                f_shap = float(pbrs["f_shaping"])
                r_train_info = float(pbrs["r_train"])
                phi_prev = float(pbrs["phi_prev"])
                phi_next = float(pbrs["phi_next"])

                step_additive_errors.append(
                    max(
                        abs(float(r_train) - (r_env + f_shap)),
                        abs(r_train_info - float(r_train)),
                    )
                )
                r_env_vals.append(r_env)
                f_shaping_vals.append(f_shap)
                r_train_vals.append(float(r_train))
                phi_prev_vals.append(phi_prev)
                phi_next_vals.append(phi_next)

                if terminated:
                    terminated_steps_count += 1
                    if abs(phi_next) > 1e-12:
                        terminated_phi_next_nonzero_count += 1
                elif truncated:
                    truncated_steps_count += 1
                    truncated_phi_next_vals.append(phi_next)

                obs_phi_next, v_ego_next, obs_d_front = compute_speed_headway_exp_potential(
                    obs=obs_next,
                    lanes_count=lanes_count,
                    config=pbrs_config,
                )
                gt_d_front = _ground_truth_d_front(env, pbrs_config)
                if gt_d_front is not None:
                    gt_present_steps += 1
                    if obs_d_front is None:
                        occlusion_drop_steps += 1
                    else:
                        both_present_abs_errs.append(abs(float(obs_d_front) - gt_d_front))

                speed_diff = v_ego_next - pbrs_config.v_target_mps
                phi_speed = math.exp(
                    -(speed_diff * speed_diff)
                    / (2.0 * pbrs_config.sigma_v_mps * pbrs_config.sigma_v_mps)
                )
                gt_phi_headway = (
                    1.0 - math.exp(-max(gt_d_front, 0.0) / pbrs_config.d0_m)
                    if gt_d_front is not None
                    else 1.0
                )
                gt_phi = (
                    pbrs_config.alpha
                    * (pbrs_config.w_speed * phi_speed + pbrs_config.w_headway * gt_phi_headway)
                    + pbrs_config.bias
                )
                phi_discrepancies.append(abs(obs_phi_next - gt_phi))

                obs = obs_next
                done = bool(terminated or truncated)
    finally:
        env.close()

    total_steps = len(r_env_vals)
    return json_sanitize(
        {
            "n_episodes": len(eval_seeds),
            "total_steps": total_steps,
            "max_step_additive_error": float(max(step_additive_errors))
            if step_additive_errors
            else 0.0,
            "r_env": _series_stats(r_env_vals),
            "f_shaping": _series_stats(f_shaping_vals),
            "r_train": _series_stats(r_train_vals),
            "phi_prev": _series_stats(phi_prev_vals),
            "phi_next": _series_stats(phi_next_vals),
            "terminated_steps_count": terminated_steps_count,
            "terminated_phi_next_nonzero_count": terminated_phi_next_nonzero_count,
            "truncated_steps_count": truncated_steps_count,
            "truncated_phi_next_mean": (
                float(np.mean(truncated_phi_next_vals)) if truncated_phi_next_vals else None
            ),
            "gt_front_present_steps": gt_present_steps,
            "occlusion_drop_steps": occlusion_drop_steps,
            "occlusion_drop_rate": float(occlusion_drop_steps / max(gt_present_steps, 1)),
            "both_present_mae_m": (
                float(np.mean(both_present_abs_errs)) if both_present_abs_errs else None
            ),
            "phi_discrepancy_mean": float(np.mean(phi_discrepancies))
            if phi_discrepancies
            else 0.0,
        }
    )


def audit_untrained_dqn_q_init(
    env_config: EnvironmentConfig,
    algo_config: AlgorithmConfig,
    pbrs_config: PBRSConfig,
    eval_seeds: Sequence[int],
    seed: int = 100,
) -> dict[str, Any]:
    """Compare untrained DQN Q_init magnitudes against Phi and step R_env."""
    from src.environments.factory import make_env

    dqn_cfg = AlgorithmConfig(
        algorithm="DQN",
        policy=algo_config.policy,
        device=algo_config.device,
        role=algo_config.role,
        hyperparameters=dict(algo_config.hyperparameters),
    )
    env = make_env(env_config=env_config, pbrs_config=pbrs_config, seed=seed)
    rng = np.random.default_rng(int(seed))
    q_values_all: list[float] = []
    phi_vals: list[float] = []
    r_env_vals: list[float] = []

    try:
        model = build_algorithm(dqn_cfg, env=env, seed=seed)
        lanes_count = int(getattr(env.unwrapped, "config", {}).get("lanes_count", 4))
        for eval_seed in eval_seeds:
            obs, _ = env.reset(seed=int(eval_seed))
            done = False
            while not done:
                phi_cur, _, _ = compute_speed_headway_exp_potential(
                    obs=obs,
                    lanes_count=lanes_count,
                    config=pbrs_config,
                )
                phi_vals.append(float(phi_cur))
                obs_tensor, _ = model.policy.obs_to_tensor(obs)
                with torch.no_grad():
                    q_out = model.policy.q_net(obs_tensor).detach().cpu().numpy().ravel()
                q_values_all.extend(float(v) for v in q_out)

                action_val = int(rng.integers(0, 5))
                obs, _, terminated, truncated, info = env.step(action_val)
                r_env_vals.append(float(info["pbrs"]["r_env"]))
                done = bool(terminated or truncated)
    finally:
        env.close()

    q_arr = np.asarray(q_values_all, dtype=np.float64)
    phi_mean = float(np.mean(phi_vals)) if phi_vals else 0.0
    r_env_step_mean = float(np.mean(r_env_vals)) if r_env_vals else 0.0
    return json_sanitize(
        {
            "seed": int(seed),
            "n_episodes": len(eval_seeds),
            "n_steps": len(r_env_vals),
            "q_init_mean": float(np.mean(q_arr)) if len(q_arr) else 0.0,
            "q_init_std": float(np.std(q_arr, ddof=1)) if len(q_arr) > 1 else 0.0,
            "q_init_min": float(np.min(q_arr)) if len(q_arr) else 0.0,
            "q_init_max": float(np.max(q_arr)) if len(q_arr) else 0.0,
            "phi_mean": phi_mean,
            "r_env_step_mean": r_env_step_mean,
            "phi_to_r_env_step_ratio": float(phi_mean / max(abs(r_env_step_mean), 1e-9)),
        }
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit Pilot P3 PBRS training and live rollouts.")
    parser.add_argument("--config", type=Path, required=True, help="Experiment YAML path.")
    parser.add_argument("--run-dir", type=Path, required=True, help="Completed seed run directory.")
    parser.add_argument("--checkpoint", type=Path, default=None, help="Optional checkpoint override.")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional output JSON path.")
    args = parser.parse_args(argv)

    cfg = load_experiment_config(args.config)
    train_audit = audit_train_episodes_csv(args.run_dir / TRAIN_EPISODES_FILENAME)

    ckpt_path = args.checkpoint if args.checkpoint is not None else (args.run_dir / "checkpoints" / "final")
    algo_cls = ALGORITHM_REGISTRY[cfg.algorithm.algorithm]
    model, _ = CheckpointManager.load_checkpoint(
        algo_cls=algo_cls,
        checkpoint_dir=ckpt_path,
        env=None,
        load_replay_buffer=False,
        device=cfg.algorithm.device,
    )
    rollout_audit = audit_pbrs_live_rollout(
        env_config=cfg.environment,
        pbrs_config=cfg.reward,
        eval_seeds=cfg.evaluation.eval_seeds,
        model=model,
    )

    q_init_audit: dict[str, Any] | None = None
    if cfg.algorithm.algorithm == "DQN":
        q_init_audit = audit_untrained_dqn_q_init(
            env_config=cfg.environment,
            algo_config=cfg.algorithm,
            pbrs_config=cfg.reward,
            eval_seeds=cfg.evaluation.eval_seeds,
            seed=cfg.training.seeds[0],
        )

    report = json_sanitize(
        {
            "experiment_id": cfg.experiment_id,
            "run_dir": str(args.run_dir),
            "gamma_algo": float(cfg.algorithm.hyperparameters.get("gamma", 0.99)),
            "gamma_shaping": cfg.reward.gamma_shaping,
            "train_csv_audit": train_audit,
            "live_rollout_audit": rollout_audit,
            "untrained_dqn_q_init_audit": q_init_audit,
        }
    )

    if args.out_json is not None:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
