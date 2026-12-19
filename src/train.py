"""Training CLI entry point for pilot and main experiments."""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import torch
from stable_baselines3.common.callbacks import BaseCallback

from src.algorithms.factory import ALGORITHM_REGISTRY, build_algorithm
from src.environments.factory import extract_env_metadata, make_env, make_vec_env
from src.evaluation.evaluator import evaluate_policy_unshaped
from src.utils.checkpoints import CheckpointManager
from src.utils.config import (
    REPO_ROOT,
    ExperimentConfig,
    load_experiment_config,
    save_resolved_config,
)
from src.utils.logging_schema import (
    EVAL_EPISODE_COLUMNS,
    EVAL_EPISODES_FILENAME,
    EVAL_SUMMARY_COLUMNS,
    EVAL_SUMMARY_FILENAME,
    RESOLVED_CONFIG_FILENAME,
    RUN_METADATA_FILENAME,
    TRAIN_EPISODE_COLUMNS,
    TRAIN_EPISODES_FILENAME,
    CSVMetricLogger,
    classify_episode_outcome,
)
from src.utils.metadata import (
    RunManifest,
    collect_system_metadata,
    compute_config_sha256,
    generate_run_id,
    json_sanitize,
    read_run_metadata,
    update_run_metadata,
    write_run_metadata,
)
from src.utils.seeding import set_global_seed


class ThesisTrainingCallback(BaseCallback):
    """Log separated reward terms, save checkpoints, and run periodic unshaped eval."""

    def __init__(
        self,
        cfg: ExperimentConfig,
        seed: int,
        run_dir: Path,
        ckpt_manager: CheckpointManager,
        train_logger: CSVMetricLogger,
        eval_episode_logger: CSVMetricLogger,
        eval_summary_logger: CSVMetricLogger,
        start_time: float,
        initial_episode_counter: int = 0,
    ) -> None:
        super().__init__(verbose=0)
        self.cfg = cfg
        self.seed = int(seed)
        self.run_dir = run_dir
        self.ckpt_manager = ckpt_manager
        self.train_logger = train_logger
        self.eval_episode_logger = eval_episode_logger
        self.eval_summary_logger = eval_summary_logger
        self.start_time = start_time
        self.episode_counter = int(initial_episode_counter)
        self.next_eval_step = int(cfg.training.eval_freq)
        self.next_ckpt_step = int(cfg.training.checkpoint_freq)
        self.last_eval_step = -1
        self.checkpoint_paths: list[str] = []
        self._worker_r_env: list[float] = []
        self._worker_speed_sum: list[float] = []
        self._worker_steps: list[int] = []

    def _on_training_start(self) -> None:
        n_envs = int(self.training_env.num_envs)
        self._worker_r_env = [0.0] * n_envs
        self._worker_speed_sum = [0.0] * n_envs
        self._worker_steps = [0] * n_envs
        current_steps = int(self.num_timesteps)
        if self.cfg.training.eval_freq > 0:
            eval_freq = int(self.cfg.training.eval_freq)
            self.next_eval_step = ((current_steps // eval_freq) + 1) * eval_freq
        if self.cfg.training.checkpoint_freq > 0:
            ckpt_freq = int(self.cfg.training.checkpoint_freq)
            self.next_ckpt_step = ((current_steps // ckpt_freq) + 1) * ckpt_freq

    def _assert_finite_parameters(self) -> None:
        for param in self.model.policy.parameters():
            if not torch.isfinite(param).all():
                raise FloatingPointError("Non-finite policy weight detected during training")

    def _on_step(self) -> bool:
        infos = self.locals.get("infos", [])
        rewards = self.locals.get("rewards", [])
        dones = self.locals.get("dones", [])

        for idx, info in enumerate(infos):
            pbrs_step = info.get("pbrs")
            r_env_step = float(pbrs_step["r_env"]) if pbrs_step else float(rewards[idx])
            if not math.isfinite(r_env_step) or not math.isfinite(float(rewards[idx])):
                raise FloatingPointError(f"Non-finite reward encountered at step {self.num_timesteps}")

            self._worker_r_env[idx] += r_env_step
            self._worker_speed_sum[idx] += float(info.get("speed", 0.0))
            self._worker_steps[idx] += 1

            if dones[idx]:
                self.episode_counter += 1
                pbrs_ep = info.get("pbrs_episode")
                if pbrs_ep is not None:
                    ep_r_env = float(pbrs_ep["ep_r_env"])
                    ep_f_shaping = float(pbrs_ep["ep_f_shaping"])
                    ep_r_train = float(pbrs_ep["ep_r_train"])
                    ep_len = int(pbrs_ep["ep_steps"])
                else:
                    ep_r_env = self._worker_r_env[idx]
                    ep_f_shaping = 0.0
                    ep_r_train = ep_r_env
                    ep_len = self._worker_steps[idx]

                truncated = bool(info.get("TimeLimit.truncated", False))
                crashed = bool(info.get("crashed", False))
                terminated = not truncated
                if pbrs_step is not None:
                    terminated = bool(pbrs_step.get("terminated", terminated))
                    truncated = bool(pbrs_step.get("truncated", truncated))

                rewards_dict = info.get("rewards")
                if isinstance(rewards_dict, dict) and "on_road_reward" in rewards_dict:
                    on_road_final = bool(rewards_dict["on_road_reward"])
                else:
                    on_road_final = not (terminated and not crashed)

                self.train_logger.log_row(
                    {
                        "step": int(self.num_timesteps),
                        "episode": int(self.episode_counter),
                        "seed": self.seed,
                        "ep_r_env": ep_r_env,
                        "ep_f_shaping": ep_f_shaping,
                        "ep_r_train": ep_r_train,
                        "ep_length": ep_len,
                        "ep_mean_speed_mps": float(self._worker_speed_sum[idx] / max(ep_len, 1)),
                        "terminated": terminated,
                        "truncated": truncated,
                        "crashed": crashed,
                        "on_road_final": on_road_final,
                        "outcome_label": classify_episode_outcome(terminated, truncated, crashed),
                        "wall_clock_sec": round(time.monotonic() - self.start_time, 3),
                    }
                )
                self._worker_r_env[idx] = 0.0
                self._worker_speed_sum[idx] = 0.0
                self._worker_steps[idx] = 0

        is_final_step = int(self.num_timesteps) >= int(self.cfg.training.total_timesteps)
        if (
            self.cfg.training.eval_freq > 0
            and self.num_timesteps >= self.next_eval_step
            and not is_final_step
        ):
            self._assert_finite_parameters()
            summary, ep_rows = evaluate_policy_unshaped(
                model=self.model,
                env_config=self.cfg.environment,
                eval_seeds=self.cfg.evaluation.eval_seeds,
                eval_step=int(self.num_timesteps),
                experiment_id=self.cfg.experiment_id,
                train_seed=self.seed,
                deterministic=self.cfg.evaluation.deterministic,
            )
            self.eval_episode_logger.log_rows(ep_rows)
            self.eval_summary_logger.log_row(summary)
            self.last_eval_step = int(self.num_timesteps)
            while self.next_eval_step <= int(self.num_timesteps):
                self.next_eval_step += int(self.cfg.training.eval_freq)

        if (
            self.cfg.training.checkpoint_freq > 0
            and self.num_timesteps >= self.next_ckpt_step
            and not is_final_step
        ):
            ckpt_meta = self.ckpt_manager.save_checkpoint(
                model=self.model,
                timesteps=int(self.num_timesteps),
            )
            self.checkpoint_paths.append(ckpt_meta["model_path"])
            while self.next_ckpt_step <= int(self.num_timesteps):
                self.next_ckpt_step += int(self.cfg.training.checkpoint_freq)

        return True


def run_dry_run(cfg: ExperimentConfig) -> dict[str, Any]:
    """Validate configuration and extract environment metadata without training."""
    env = make_env(
        env_config=cfg.environment,
        pbrs_config=cfg.reward if cfg.reward.enabled else None,
        seed=cfg.training.seeds[0],
    )
    try:
        env_meta = extract_env_metadata(env)
    finally:
        env.close()

    return json_sanitize(
        {
            "dry_run": True,
            "experiment_id": cfg.experiment_id,
            "stage": cfg.stage,
            "env_id": cfg.environment.env_id,
            "algorithm": cfg.algorithm.algorithm,
            "pbrs_enabled": cfg.reward.enabled,
            "gamma_algo": cfg.algorithm.hyperparameters.get("gamma", 0.99),
            "gamma_shaping": cfg.reward.gamma_shaping,
            "seeds": cfg.training.seeds,
            "eval_seeds": cfg.evaluation.eval_seeds,
            "final_eval_seeds": cfg.evaluation.final_eval_seeds,
            "total_timesteps": cfg.training.total_timesteps,
            "env_metadata": env_meta,
        }
    )


def _read_last_episode_count(train_csv_path: Path) -> int:
    if not train_csv_path.exists():
        return 0
    max_ep = 0
    count = 0
    with train_csv_path.open("r", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            count += 1
            raw_ep = row.get("episode")
            if raw_ep is not None and str(raw_ep).strip():
                max_ep = max(max_ep, int(raw_ep))
    return max(max_ep, count)


def create_planned_manifest(
    cfg: ExperimentConfig,
    seed: int,
    run_dir: Path,
    attempt_index: int = 1,
    restarted_from: str | None = None,
) -> Path:
    """Persist a planned run manifest and resolved config without training."""
    meta_path = run_dir / RUN_METADATA_FILENAME
    if meta_path.exists():
        existing = read_run_metadata(meta_path)
        if existing.get("run_status") != "planned":
            raise FileExistsError(
                f"Cannot create planned manifest at {run_dir}: existing status is '{existing.get('run_status')}'"
            )

    run_dir.mkdir(parents=True, exist_ok=True)
    save_resolved_config(cfg, run_dir / RESOLVED_CONFIG_FILENAME)

    probe_env = make_env(cfg.environment, seed=seed)
    try:
        env_meta = extract_env_metadata(probe_env)
    finally:
        probe_env.close()

    algo_gamma = float(cfg.algorithm.hyperparameters.get("gamma", 0.99))
    manifest = RunManifest(
        experiment_id=cfg.experiment_id,
        stage=cfg.stage,
        seed=int(seed),
        run_status="planned",
        started_at=datetime.now(timezone.utc).isoformat(),
        env_config=env_meta["resolved_config"],
        algo_params={
            "algorithm": cfg.algorithm.algorithm,
            "policy": cfg.algorithm.policy,
            "device": cfg.algorithm.device,
            "hyperparameters": cfg.algorithm.hyperparameters,
        },
        pbrs_config=json_sanitize(cfg.reward),
        gamma_algo=algo_gamma,
        gamma_shaping=cfg.reward.gamma_shaping,
        hpo_study_id=cfg.hpo_study_id,
        best_trial_id=cfg.best_trial_id,
        system=collect_system_metadata(),
        run_id=generate_run_id(cfg.experiment_id, int(seed), int(attempt_index)),
        attempt_index=int(attempt_index),
        config_sha256=compute_config_sha256(cfg),
        restarted_from=restarted_from,
    )
    return write_run_metadata(meta_path, manifest)


def resolve_run_dir(
    output_root: Path,
    experiment_id: str,
    seed: int,
    resume_from: Path | None = None,
    allow_restart: bool = False,
) -> tuple[Path, int, str | None]:
    """Resolve output directory and attempt index while protecting completed raw artifacts."""
    base_dir = output_root / experiment_id / f"seed_{int(seed)}"
    meta_path = base_dir / RUN_METADATA_FILENAME

    if resume_from is not None:
        if meta_path.exists():
            existing = read_run_metadata(meta_path)
            next_attempt = int(existing.get("attempt_index", 1)) + 1
        else:
            next_attempt = 2
        return base_dir, next_attempt, None

    if not meta_path.exists():
        return base_dir, 1, None

    existing = read_run_metadata(meta_path)
    if existing.get("run_status") == "planned":
        return (
            base_dir,
            int(existing.get("attempt_index", 1)),
            existing.get("restarted_from"),
        )

    if not allow_restart:
        raise FileExistsError(
            f"Run directory {base_dir} already exists with status '{existing.get('run_status')}' "
            f"(run_id={existing.get('run_id')}). Pass --resume-from or --allow-restart."
        )

    attempt = 2
    while True:
        candidate = output_root / experiment_id / f"seed_{int(seed)}_attempt_{attempt:02d}"
        if not (candidate / RUN_METADATA_FILENAME).exists():
            return candidate, attempt, str(base_dir)
        attempt += 1


def run_single_seed(
    cfg: ExperimentConfig,
    seed: int,
    run_dir: Path,
    resume_from: Path | None = None,
    attempt_index: int = 1,
    restarted_from: str | None = None,
) -> dict[str, Any]:
    """Execute one independent seed run with full metadata and checkpointing."""
    meta_path = run_dir / RUN_METADATA_FILENAME
    attempt_history: list[dict[str, Any]] = []
    prior_checkpoints: list[str] = []
    initial_episode_counter = 0
    effective_attempt_index = int(attempt_index)
    effective_restarted_from = restarted_from

    if meta_path.exists():
        existing = read_run_metadata(meta_path)
        existing_status = existing.get("run_status")
        if resume_from is None and existing_status != "planned":
            raise FileExistsError(
                f"Refusing to overwrite non-planned run at {run_dir} "
                f"(status={existing_status}, run_id={existing.get('run_id')})"
            )
        attempt_history = list(existing.get("attempt_history") or [])
        if existing_status == "planned":
            effective_attempt_index = int(existing.get("attempt_index", effective_attempt_index))
            if effective_restarted_from is None:
                effective_restarted_from = existing.get("restarted_from")
        else:
            attempt_history.append(
                {
                    key: existing.get(key)
                    for key in (
                        "run_id",
                        "attempt_index",
                        "run_status",
                        "started_at",
                        "finished_at",
                        "wall_clock_sec",
                        "checkpoint_paths",
                        "notes",
                    )
                }
            )
            effective_attempt_index = max(
                effective_attempt_index, int(existing.get("attempt_index", 1)) + 1
            )
            prior_checkpoints = list(existing.get("checkpoint_paths") or [])
            initial_episode_counter = _read_last_episode_count(run_dir / TRAIN_EPISODES_FILENAME)

    set_global_seed(seed)
    run_dir.mkdir(parents=True, exist_ok=True)
    save_resolved_config(cfg, run_dir / RESOLVED_CONFIG_FILENAME)

    probe_env = make_env(cfg.environment, seed=seed)
    try:
        env_meta = extract_env_metadata(probe_env)
    finally:
        probe_env.close()

    started_at = datetime.now(timezone.utc).isoformat()
    start_mono = time.monotonic()
    algo_gamma = float(cfg.algorithm.hyperparameters.get("gamma", 0.99))

    manifest = RunManifest(
        experiment_id=cfg.experiment_id,
        stage=cfg.stage,
        seed=int(seed),
        run_status="running",
        started_at=started_at,
        env_config=env_meta["resolved_config"],
        algo_params={
            "algorithm": cfg.algorithm.algorithm,
            "policy": cfg.algorithm.policy,
            "device": cfg.algorithm.device,
            "hyperparameters": cfg.algorithm.hyperparameters,
        },
        pbrs_config=json_sanitize(cfg.reward),
        gamma_algo=algo_gamma,
        gamma_shaping=cfg.reward.gamma_shaping,
        hpo_study_id=cfg.hpo_study_id,
        best_trial_id=cfg.best_trial_id,
        checkpoint_paths=list(prior_checkpoints),
        system=collect_system_metadata(),
        run_id=generate_run_id(cfg.experiment_id, int(seed), effective_attempt_index),
        attempt_index=effective_attempt_index,
        config_sha256=compute_config_sha256(cfg),
        resumed_from=str(resume_from) if resume_from is not None else None,
        restarted_from=effective_restarted_from,
        attempt_history=attempt_history,
    )
    write_run_metadata(meta_path, manifest)

    vec_env = make_vec_env(
        env_config=cfg.environment,
        pbrs_config=cfg.reward if cfg.reward.enabled else None,
        n_envs=cfg.training.n_envs,
        base_seed=seed,
        use_subproc=cfg.training.use_subproc,
        monitor_dir=run_dir / "monitor",
    )
    ckpt_manager = CheckpointManager(
        run_dir=run_dir,
        save_replay_buffer=cfg.training.save_replay_buffer,
    )
    train_logger = CSVMetricLogger(run_dir / TRAIN_EPISODES_FILENAME, TRAIN_EPISODE_COLUMNS)
    eval_ep_logger = CSVMetricLogger(run_dir / EVAL_EPISODES_FILENAME, EVAL_EPISODE_COLUMNS)
    eval_sum_logger = CSVMetricLogger(run_dir / EVAL_SUMMARY_FILENAME, EVAL_SUMMARY_COLUMNS)

    model: Any = None
    callback: ThesisTrainingCallback | None = None
    try:
        if resume_from is not None:
            algo_cls = ALGORITHM_REGISTRY[cfg.algorithm.algorithm]
            model, _ = ckpt_manager.load_checkpoint(
                algo_cls=algo_cls,
                checkpoint_dir=resume_from,
                env=vec_env,
                load_replay_buffer=cfg.training.save_replay_buffer,
                device=cfg.algorithm.device,
            )
            remaining_timesteps = max(0, int(cfg.training.total_timesteps) - int(model.num_timesteps))
            reset_num_timesteps = False
        else:
            model = build_algorithm(
                algo_config=cfg.algorithm,
                env=vec_env,
                seed=seed,
                tensorboard_log=run_dir / "tb",
            )
            remaining_timesteps = int(cfg.training.total_timesteps)
            reset_num_timesteps = True

        callback = ThesisTrainingCallback(
            cfg=cfg,
            seed=seed,
            run_dir=run_dir,
            ckpt_manager=ckpt_manager,
            train_logger=train_logger,
            eval_episode_logger=eval_ep_logger,
            eval_summary_logger=eval_sum_logger,
            start_time=start_mono,
            initial_episode_counter=initial_episode_counter,
        )
        if remaining_timesteps > 0:
            # SB3 adds total_timesteps to num_timesteps when reset_num_timesteps=False.
            model.learn(
                total_timesteps=remaining_timesteps,
                callback=callback,
                reset_num_timesteps=reset_num_timesteps,
            )
            # Check weights after the final gradient step before saving checkpoints/final.
            callback._assert_finite_parameters()
        final_ckpt = ckpt_manager.save_checkpoint(
            model=model,
            timesteps=int(model.num_timesteps),
            tag="final",
        )
        checkpoint_paths = list(
            dict.fromkeys(prior_checkpoints + callback.checkpoint_paths + [final_ckpt["model_path"]])
        )

        if callback.last_eval_step != int(model.num_timesteps):
            summary, ep_rows = evaluate_policy_unshaped(
                model=model,
                env_config=cfg.environment,
                eval_seeds=cfg.evaluation.eval_seeds,
                eval_step=int(model.num_timesteps),
                experiment_id=cfg.experiment_id,
                train_seed=int(seed),
                deterministic=cfg.evaluation.deterministic,
            )
            eval_ep_logger.log_rows(ep_rows)
            eval_sum_logger.log_row(summary)

        elapsed = round(time.monotonic() - start_mono, 3)
        return update_run_metadata(
            meta_path,
            run_status="completed",
            finished_at=datetime.now(timezone.utc).isoformat(),
            wall_clock_sec=elapsed,
            checkpoint_paths=checkpoint_paths,
        )
    except FloatingPointError as exc:
        elapsed = round(time.monotonic() - start_mono, 3)
        cb_ckpts = callback.checkpoint_paths if callback is not None else []
        update_run_metadata(
            meta_path,
            run_status="failed_nan",
            finished_at=datetime.now(timezone.utc).isoformat(),
            wall_clock_sec=elapsed,
            checkpoint_paths=list(dict.fromkeys(prior_checkpoints + cb_ckpts)),
            notes=str(exc),
        )
        raise
    except KeyboardInterrupt:
        elapsed = round(time.monotonic() - start_mono, 3)
        cb_ckpts = list(prior_checkpoints) + (
            callback.checkpoint_paths if callback is not None else []
        )
        if model is not None:
            interrupted_ckpt = ckpt_manager.save_checkpoint(
                model=model,
                timesteps=int(model.num_timesteps),
                tag="interrupted",
            )
            cb_ckpts.append(interrupted_ckpt["model_path"])
        update_run_metadata(
            meta_path,
            run_status="interrupted",
            finished_at=datetime.now(timezone.utc).isoformat(),
            wall_clock_sec=elapsed,
            checkpoint_paths=list(dict.fromkeys(cb_ckpts)),
            notes="Interrupted by user or signal",
        )
        raise
    except Exception as exc:
        elapsed = round(time.monotonic() - start_mono, 3)
        cb_ckpts = callback.checkpoint_paths if callback is not None else []
        update_run_metadata(
            meta_path,
            run_status="failed_infra",
            finished_at=datetime.now(timezone.utc).isoformat(),
            wall_clock_sec=elapsed,
            checkpoint_paths=list(dict.fromkeys(prior_checkpoints + cb_ckpts)),
            notes=f"{type(exc).__name__}: {exc}",
        )
        raise
    finally:
        vec_env.close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run thesis RL training or dry-run validation.")
    parser.add_argument("--config", type=Path, required=True, help="Experiment YAML path.")
    parser.add_argument("--seed", type=int, default=None, help="Override to run a single seed.")
    parser.add_argument("--total-timesteps", type=int, default=None, help="Override timesteps.")
    parser.add_argument("--out-dir", type=Path, default=None, help="Override run output root.")
    parser.add_argument("--resume-from", type=Path, default=None, help="Checkpoint dir to resume.")
    parser.add_argument(
        "--allow-restart",
        action="store_true",
        help="Allocate a numbered attempt directory if the seed directory already exists.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate configs and environment metadata without training.",
    )
    args = parser.parse_args(argv)

    cfg = load_experiment_config(args.config)
    if args.total_timesteps is not None:
        cfg.training.total_timesteps = int(args.total_timesteps)
    seeds = [int(args.seed)] if args.seed is not None else list(cfg.training.seeds)

    if args.dry_run:
        summary = run_dry_run(cfg)
        print(json.dumps(summary, indent=2))
        return 0

    output_root = args.out_dir if args.out_dir is not None else (REPO_ROOT / cfg.output_root)
    for seed in seeds:
        run_dir, attempt_index, restarted_from = resolve_run_dir(
            output_root=output_root,
            experiment_id=cfg.experiment_id,
            seed=seed,
            resume_from=args.resume_from,
            allow_restart=args.allow_restart,
        )
        result = run_single_seed(
            cfg=cfg,
            seed=seed,
            run_dir=run_dir,
            resume_from=args.resume_from,
            attempt_index=attempt_index,
            restarted_from=restarted_from,
        )
        print(
            f"[DONE] {cfg.experiment_id} seed={seed} attempt={result.get('attempt_index', 1)} "
            f"status={result['run_status']} wall_clock_sec={result['wall_clock_sec']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
