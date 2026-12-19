"""Deterministic unshaped evaluation and statistical analysis utilities."""

from src.evaluation.analysis import (
    aggregate_experiment_runs,
    bootstrap_ci,
    bootstrap_contrast_ci,
    bootstrap_did_ci,
    cliffs_delta,
    compute_auc_return,
    compute_iqm,
    compute_timesteps_to_threshold,
    hedges_g,
    holm_bonferroni,
    permutation_test_two_sided,
    summarize_condition_seeds,
)
from src.evaluation.behavior import evaluate_driving_behavior
from src.evaluation.evaluator import evaluate_policy_unshaped

__all__ = [
    "aggregate_experiment_runs",
    "bootstrap_ci",
    "bootstrap_contrast_ci",
    "bootstrap_did_ci",
    "cliffs_delta",
    "compute_auc_return",
    "compute_iqm",
    "compute_timesteps_to_threshold",
    "evaluate_driving_behavior",
    "evaluate_policy_unshaped",
    "hedges_g",
    "holm_bonferroni",
    "permutation_test_two_sided",
    "summarize_condition_seeds",
]
