"""Structured CSV schemas and episode outcome classification."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any, Sequence

RESOLVED_CONFIG_FILENAME = "resolved_config.yaml"
RUN_METADATA_FILENAME = "run_metadata.json"
TRAIN_EPISODES_FILENAME = "train_episodes.csv"
EVAL_EPISODES_FILENAME = "eval_episodes.csv"
EVAL_SUMMARY_FILENAME = "eval_summary.csv"
RAW_RUN_ARTIFACTS: tuple[str, ...] = (
    RESOLVED_CONFIG_FILENAME,
    RUN_METADATA_FILENAME,
    TRAIN_EPISODES_FILENAME,
    EVAL_EPISODES_FILENAME,
    EVAL_SUMMARY_FILENAME,
    "checkpoints",
    "monitor",
    "tb",
)

TRAIN_EPISODE_COLUMNS: tuple[str, ...] = (
    "step",
    "episode",
    "seed",
    "ep_r_env",
    "ep_f_shaping",
    "ep_r_train",
    "ep_length",
    "ep_mean_speed_mps",
    "terminated",
    "truncated",
    "crashed",
    "on_road_final",
    "outcome_label",
    "wall_clock_sec",
)

EVAL_EPISODE_COLUMNS: tuple[str, ...] = (
    "eval_step",
    "episode_idx",
    "eval_seed",
    "ep_return_raw",
    "ep_length",
    "ep_mean_speed_mps",
    "terminated",
    "truncated",
    "crashed",
    "on_road_final",
    "outcome_label",
)

EVAL_SUMMARY_COLUMNS: tuple[str, ...] = (
    "experiment_id",
    "seed",
    "eval_step",
    "n_episodes",
    "mean_return_raw",
    "std_return_raw",
    "collision_rate",
    "offroad_rate",
    "success_rate",
    "step_weighted_mean_speed_mps",
    "episode_mean_speed_mps",
    "mean_episode_length",
)


def classify_episode_outcome(terminated: bool, truncated: bool, crashed: bool) -> str:
    """Classify an episode into mutually exclusive safety outcomes."""
    if bool(crashed):
        return "collision"
    if bool(terminated):
        return "offroad"
    if bool(truncated):
        return "success"
    return "incomplete"


class CSVMetricLogger:
    """Append-safe CSV logger enforcing a fixed column schema."""

    def __init__(self, path: str | Path, fieldnames: Sequence[str]) -> None:
        self.path = Path(path)
        self.fieldnames = tuple(fieldnames)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            with self.path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=self.fieldnames)
                writer.writeheader()

    def log_row(self, row: dict[str, Any]) -> None:
        """Write a single validated row and flush immediately."""
        missing = [col for col in self.fieldnames if col not in row]
        if missing:
            raise KeyError(f"Missing columns for {self.path.name}: {missing}")
        with self.path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=self.fieldnames)
            writer.writerow({col: row[col] for col in self.fieldnames})
            handle.flush()

    def log_rows(self, rows: Sequence[dict[str, Any]]) -> None:
        """Write multiple validated rows in one open handle."""
        if not rows:
            return
        with self.path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=self.fieldnames)
            for row in rows:
                missing = [col for col in self.fieldnames if col not in row]
                if missing:
                    raise KeyError(f"Missing columns for {self.path.name}: {missing}")
                writer.writerow({col: row[col] for col in self.fieldnames})
            handle.flush()
