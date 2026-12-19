"""Standalone deterministic unshaped evaluation CLI entry point."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.algorithms.factory import ALGORITHM_REGISTRY
from src.evaluation.evaluator import evaluate_policy_unshaped
from src.utils.checkpoints import CheckpointManager
from src.utils.config import load_experiment_config
from src.utils.logging_schema import (
    EVAL_EPISODE_COLUMNS,
    EVAL_EPISODES_FILENAME,
    EVAL_SUMMARY_COLUMNS,
    EVAL_SUMMARY_FILENAME,
    CSVMetricLogger,
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Evaluate a checkpoint under unshaped reward.")
    parser.add_argument("--config", type=Path, required=True, help="Experiment YAML path.")
    parser.add_argument("--checkpoint", type=Path, required=True, help="Checkpoint dir or model.zip.")
    parser.add_argument("--train-seed", type=int, default=0, help="Training seed label for logs.")
    parser.add_argument("--eval-step", type=int, default=0, help="Training step label for logs.")
    parser.add_argument(
        "--seed-set",
        choices=("final", "periodic"),
        default="final",
        help="Evaluation seed partition ('final' uses evaluation.final_eval_seeds when configured).",
    )
    parser.add_argument("--out-dir", type=Path, default=None, help="Directory to write CSV outputs.")
    args = parser.parse_args(argv)

    cfg = load_experiment_config(args.config)
    algo_cls = ALGORITHM_REGISTRY[cfg.algorithm.algorithm]
    model, meta = CheckpointManager.load_checkpoint(
        algo_cls=algo_cls,
        checkpoint_dir=args.checkpoint,
        env=None,
        load_replay_buffer=False,
        device=cfg.algorithm.device,
    )
    eval_step = int(args.eval_step or meta.get("timesteps", 0))
    if args.seed_set == "final" and cfg.evaluation.final_eval_seeds:
        eval_seeds = cfg.evaluation.final_eval_seeds
    else:
        eval_seeds = cfg.evaluation.eval_seeds
    summary, episode_rows = evaluate_policy_unshaped(
        model=model,
        env_config=cfg.environment,
        eval_seeds=eval_seeds,
        eval_step=eval_step,
        experiment_id=cfg.experiment_id,
        train_seed=int(args.train_seed),
        deterministic=cfg.evaluation.deterministic,
    )

    if args.out_dir is not None:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        CSVMetricLogger(args.out_dir / EVAL_EPISODES_FILENAME, EVAL_EPISODE_COLUMNS).log_rows(
            episode_rows
        )
        CSVMetricLogger(args.out_dir / EVAL_SUMMARY_FILENAME, EVAL_SUMMARY_COLUMNS).log_row(summary)

    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
