"""Batch aggregation and statistical summary CLI entry point."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.evaluation.analysis import aggregate_experiment_runs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Aggregate run logs into seed and condition CSVs.")
    parser.add_argument("--experiments-dir", type=Path, required=True, help="Root run folder.")
    parser.add_argument("--out-dir", type=Path, required=True, help="Directory for CSV summaries.")
    args = parser.parse_args(argv)

    per_seed_df, per_condition_df = aggregate_experiment_runs(
        experiments_dir=args.experiments_dir,
        out_dir=args.out_dir,
    )
    print(
        f"Aggregated {len(per_seed_df)} seed runs across "
        f"{len(per_condition_df)} conditions into {args.out_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
