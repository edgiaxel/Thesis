"""Driving behavior inspection for trained policies and random baselines."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Sequence

import numpy as np

from src.algorithms.factory import ALGORITHM_REGISTRY
from src.environments.factory import EXPECTED_ACTIONS, make_eval_env
from src.rewards.pbrs import compute_speed_headway_exp_potential
from src.utils.checkpoints import CheckpointManager
from src.utils.config import (
    EnvironmentConfig,
    PBRSConfig,
    load_environment_config,
    load_experiment_config,
)
from src.utils.logging_schema import classify_episode_outcome
from src.utils.metadata import json_sanitize
from src.utils.seeding import SEED_PARTITIONS


def _extract_lane_id(env: Any) -> int | None:
    vehicle = getattr(env.unwrapped, "vehicle", None)
    lane_index = getattr(vehicle, "lane_index", None)
    if isinstance(lane_index, (tuple, list)) and len(lane_index) >= 3:
        try:
            return int(lane_index[2])
        except (TypeError, ValueError):
            return None
    return None


def evaluate_driving_behavior(
    model: Any | None,
    env_config: EnvironmentConfig,
    eval_seeds: Sequence[int],
    deterministic: bool = True,
    random_policy: bool = False,
    policy_seed: int = 0,
) -> dict[str, Any]:
    """Measure unshaped returns, safety outcomes, speed, lane changes, and headway."""
    if not eval_seeds:
        raise ValueError("eval_seeds must contain at least one evaluation seed")
    if not random_policy and model is None:
        raise ValueError("model must be provided unless random_policy=True")

    env = make_eval_env(env_config=env_config)
    rng = np.random.default_rng(int(policy_seed))
    pbrs_probe_cfg = PBRSConfig()
    action_names = [EXPECTED_ACTIONS[i] for i in range(len(EXPECTED_ACTIONS))]
    action_counts = {name: 0 for name in action_names}
    outcome_counts = {"collision": 0, "offroad": 0, "success": 0, "incomplete": 0}

    returns_raw: list[float] = []
    ep_speeds: list[float] = []
    ep_lengths: list[int] = []
    lane_changes_per_ep: list[int] = []
    all_speeds: list[float] = []
    d_fronts_non_none: list[float] = []
    clear_lane_steps = 0
    total_steps = 0

    try:
        lanes_count = int(getattr(env.unwrapped, "config", {}).get("lanes_count", 4))
        for eval_seed in eval_seeds:
            obs, _ = env.reset(seed=int(eval_seed))
            done = False
            ep_return = 0.0
            ep_len = 0
            ep_speed_sum = 0.0
            ep_lane_changes = 0
            prev_lane = _extract_lane_id(env)
            terminated = False
            truncated = False
            crashed = False

            while not done:
                _, _, d_front = compute_speed_headway_exp_potential(
                    obs=obs,
                    lanes_count=lanes_count,
                    config=pbrs_probe_cfg,
                )
                if d_front is None:
                    clear_lane_steps += 1
                else:
                    d_fronts_non_none.append(float(d_front))

                if random_policy:
                    action_val = int(rng.integers(0, len(EXPECTED_ACTIONS)))
                else:
                    action, _ = model.predict(obs, deterministic=deterministic)
                    action_val = (
                        int(action) if np.ndim(action) == 0 else int(np.asarray(action).item())
                    )

                action_counts[EXPECTED_ACTIONS[action_val]] += 1
                obs, reward, terminated, truncated, info = env.step(action_val)
                ep_return += float(reward)
                ep_len += 1
                total_steps += 1

                step_speed = float(info.get("speed", 0.0))
                all_speeds.append(step_speed)
                ep_speed_sum += step_speed
                crashed = bool(info.get("crashed", False))

                new_lane = _extract_lane_id(env)
                if prev_lane is not None and new_lane is not None and new_lane != prev_lane:
                    ep_lane_changes += 1
                prev_lane = new_lane
                done = bool(terminated or truncated)

            outcome = classify_episode_outcome(terminated, truncated, crashed)
            outcome_counts[outcome] = outcome_counts.get(outcome, 0) + 1
            returns_raw.append(ep_return)
            ep_speeds.append(ep_speed_sum / max(ep_len, 1))
            ep_lengths.append(ep_len)
            lane_changes_per_ep.append(ep_lane_changes)
    finally:
        env.close()

    n_episodes = len(eval_seeds)
    returns_arr = np.asarray(returns_raw, dtype=np.float64)
    speeds_arr = np.asarray(all_speeds, dtype=np.float64)
    denom_steps = max(total_steps, 1)
    action_fractions = {name: float(action_counts[name] / denom_steps) for name in action_names}
    lane_change_actions = action_counts["LANE_LEFT"] + action_counts["LANE_RIGHT"]

    if d_fronts_non_none:
        d_arr = np.asarray(d_fronts_non_none, dtype=np.float64)
        mean_d_front = float(np.mean(d_arr))
        p10_d_front = float(np.percentile(d_arr, 10.0))
        min_d_front = float(np.min(d_arr))
        close_following_fraction = float(np.sum(d_arr < 30.0) / denom_steps)
    else:
        mean_d_front = None
        p10_d_front = None
        min_d_front = None
        close_following_fraction = 0.0

    return json_sanitize(
        {
            "env_id": env_config.env_id,
            "n_episodes": n_episodes,
            "total_steps": total_steps,
            "random_policy": bool(random_policy),
            "mean_return_raw": float(np.mean(returns_arr)),
            "std_return_raw": float(np.std(returns_arr, ddof=1)) if n_episodes > 1 else 0.0,
            "collision_rate": float(outcome_counts["collision"] / n_episodes),
            "offroad_rate": float(outcome_counts["offroad"] / n_episodes),
            "success_rate": float(outcome_counts["success"] / n_episodes),
            "mean_episode_length": float(np.mean(ep_lengths)),
            "step_weighted_mean_speed_mps": float(np.mean(speeds_arr)) if len(speeds_arr) else 0.0,
            "episode_mean_speed_mps": float(np.mean(ep_speeds)),
            "min_speed_mps": float(np.min(speeds_arr)) if len(speeds_arr) else 0.0,
            "max_speed_mps": float(np.max(speeds_arr)) if len(speeds_arr) else 0.0,
            "action_counts": action_counts,
            "action_fractions": action_fractions,
            "lane_change_action_rate": float(lane_change_actions / denom_steps),
            "actual_lane_changes_per_ep": float(np.mean(lane_changes_per_ep)),
            "mean_d_front_m": mean_d_front,
            "p10_d_front_m": p10_d_front,
            "min_d_front_m": min_d_front,
            "close_following_fraction": close_following_fraction,
            "clear_lane_fraction": float(clear_lane_steps / denom_steps),
        }
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect driving behavior on unshaped highway-env.")
    parser.add_argument("--config", type=Path, default=None, help="Experiment YAML path.")
    parser.add_argument("--checkpoint", type=Path, default=None, help="Checkpoint dir or model.zip.")
    parser.add_argument("--random", action="store_true", help="Evaluate a uniform random policy.")
    parser.add_argument("--env-config", type=Path, default=None, help="Environment YAML path.")
    parser.add_argument(
        "--eval-seeds",
        type=int,
        nargs="+",
        default=None,
        help="Optional list of evaluation episode seeds.",
    )
    parser.add_argument("--policy-seed", type=int, default=0, help="RNG seed for random policy.")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional output JSON path.")
    args = parser.parse_args(argv)

    if args.random:
        if args.env_config is not None:
            env_cfg = load_environment_config(args.env_config)
        elif args.config is not None:
            env_cfg = load_experiment_config(args.config).environment
        else:
            raise ValueError("--env-config or --config is required with --random")
        eval_seeds = args.eval_seeds or list(SEED_PARTITIONS["pilot_eval"])
        report = evaluate_driving_behavior(
            model=None,
            env_config=env_cfg,
            eval_seeds=eval_seeds,
            deterministic=True,
            random_policy=True,
            policy_seed=args.policy_seed,
        )
    else:
        if args.config is None or args.checkpoint is None:
            raise ValueError("--config and --checkpoint are required unless --random is passed")
        exp_cfg = load_experiment_config(args.config)
        algo_cls = ALGORITHM_REGISTRY[exp_cfg.algorithm.algorithm]
        model, _ = CheckpointManager.load_checkpoint(
            algo_cls=algo_cls,
            checkpoint_dir=args.checkpoint,
            env=None,
            load_replay_buffer=False,
            device=exp_cfg.algorithm.device,
        )
        eval_seeds = (
            args.eval_seeds
            or exp_cfg.evaluation.final_eval_seeds
            or exp_cfg.evaluation.eval_seeds
        )
        report = evaluate_driving_behavior(
            model=model,
            env_config=exp_cfg.environment,
            eval_seeds=eval_seeds,
            deterministic=exp_cfg.evaluation.deterministic,
            random_policy=False,
        )

    if args.out_json is not None:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
