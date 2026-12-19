"""Batch aggregation and statistical summary CLI entry point."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.evaluation.analysis import aggregate_experiment_runs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Aggregate run logs into seed and condition CSVs.")
    parser.add_argument("--experiments-dir", type=Path, required=True, help="Root run folder.")
    parser.add_argument("--out-dir", type=Path, required=True, help="Directory for CSV summaries.")
    parser.add_argument("--tau-r", type=float, default=23.0, help="Unshaped return threshold.")
    parser.add_argument("--tau-c", type=float, default=0.10, help="Max collision threshold.")
    parser.add_argument("--consecutive", type=int, default=2, help="Consecutive threshold hits.")
    parser.add_argument("--bootstrap-seed", type=int, default=42, help="Bootstrap RNG seed.")
    args = parser.parse_args(argv)

    per_seed_df, per_condition_df = aggregate_experiment_runs(
        experiments_dir=args.experiments_dir,
        out_dir=args.out_dir,
        tau_r=args.tau_r,
        tau_c=args.tau_c,
        consecutive=args.consecutive,
        bootstrap_seed=args.bootstrap_seed,
    )
    print(
        f"Aggregated {len(per_seed_df)} seed runs across "
        f"{len(per_condition_df)} conditions into {args.out_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
