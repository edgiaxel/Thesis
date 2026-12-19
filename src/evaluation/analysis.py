"""Distribution-free aggregation, bootstrap CIs, effect sizes, and run summaries."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Callable, Sequence

import numpy as np
import pandas as pd

from src.utils.logging_schema import EVAL_SUMMARY_FILENAME, RUN_METADATA_FILENAME


def compute_iqm(values: Sequence[float]) -> float:
    """Compute exact interquartile mean across sorted observations."""
    arr = np.sort(np.asarray(values, dtype=np.float64))
    n = len(arr)
    if n == 0:
        raise ValueError("Cannot compute IQM of an empty sequence")
    if n <= 2:
        return float(np.mean(arr))

    lo = 0.25 * n
    hi = 0.75 * n
    weighted_sum = 0.0
    total_weight = 0.0
    for idx, val in enumerate(arr):
        overlap = max(0.0, min(float(idx + 1), hi) - max(float(idx), lo))
        if overlap > 0.0:
            weighted_sum += overlap * float(val)
            total_weight += overlap
    return float(weighted_sum / total_weight)


def bootstrap_ci(
    values: Sequence[float],
    stat_fn: Callable[[Sequence[float]], float] = compute_iqm,
    n_boot: int = 10000,
    alpha: float = 0.05,
    seed: int = 42,
) -> tuple[float, float]:
    """Compute non-parametric percentile bootstrap confidence interval."""
    arr = np.asarray(values, dtype=np.float64)
    n = len(arr)
    if n == 0:
        raise ValueError("Cannot bootstrap an empty sequence")
    if n == 1:
        val = float(arr[0])
        return val, val

    rng = np.random.default_rng(seed)
    boot_stats = np.empty(n_boot, dtype=np.float64)
    for b_idx in range(n_boot):
        sample = arr[rng.integers(0, n, size=n)]
        boot_stats[b_idx] = stat_fn(sample)
    lower = float(np.percentile(boot_stats, 100.0 * (alpha / 2.0)))
    upper = float(np.percentile(boot_stats, 100.0 * (1.0 - alpha / 2.0)))
    return lower, upper


def bootstrap_contrast_ci(
    group_a: Sequence[float],
    group_b: Sequence[float],
    stat_fn: Callable[[Sequence[float]], float] = compute_iqm,
    n_boot: int = 10000,
    alpha: float = 0.05,
    seed: int = 42,
) -> dict[str, float]:
    """Compute estimate and percentile bootstrap CI for stat(group_a) - stat(group_b)."""
    arr_a = np.asarray(group_a, dtype=np.float64)
    arr_b = np.asarray(group_b, dtype=np.float64)
    if len(arr_a) == 0 or len(arr_b) == 0:
        raise ValueError("Cannot bootstrap contrast with an empty group")
    estimate = float(stat_fn(arr_a) - stat_fn(arr_b))
    if len(arr_a) == 1 and len(arr_b) == 1:
        return {"estimate": estimate, "ci_low": estimate, "ci_high": estimate}

    rng = np.random.default_rng(seed)
    boot_diffs = np.empty(n_boot, dtype=np.float64)
    na, nb = len(arr_a), len(arr_b)
    for b_idx in range(n_boot):
        sample_a = arr_a[rng.integers(0, na, size=na)]
        sample_b = arr_b[rng.integers(0, nb, size=nb)]
        boot_diffs[b_idx] = stat_fn(sample_a) - stat_fn(sample_b)
    lower = float(np.percentile(boot_diffs, 100.0 * (alpha / 2.0)))
    upper = float(np.percentile(boot_diffs, 100.0 * (1.0 - alpha / 2.0)))
    return {"estimate": estimate, "ci_low": lower, "ci_high": upper}


def bootstrap_did_ci(
    a_high: Sequence[float],
    b_high: Sequence[float],
    a_low: Sequence[float],
    b_low: Sequence[float],
    stat_fn: Callable[[Sequence[float]], float] = compute_iqm,
    n_boot: int = 10000,
    alpha: float = 0.05,
    seed: int = 42,
) -> dict[str, float]:
    """Compute estimate and bootstrap CI for (stat(a_high)-stat(b_high)) - (stat(a_low)-stat(b_low))."""
    groups = [np.asarray(g, dtype=np.float64) for g in (a_high, b_high, a_low, b_low)]
    if any(len(g) == 0 for g in groups):
        raise ValueError("Cannot bootstrap difference-in-differences with an empty group")
    arr_ah, arr_bh, arr_al, arr_bl = groups
    delta_high = float(stat_fn(arr_ah) - stat_fn(arr_bh))
    delta_low = float(stat_fn(arr_al) - stat_fn(arr_bl))
    did_estimate = delta_high - delta_low
    if all(len(g) == 1 for g in groups):
        return {
            "delta_high": delta_high,
            "delta_low": delta_low,
            "estimate": did_estimate,
            "ci_low": did_estimate,
            "ci_high": did_estimate,
        }

    rng = np.random.default_rng(seed)
    boot_dids = np.empty(n_boot, dtype=np.float64)
    nah, nbh, nal, nbl = len(arr_ah), len(arr_bh), len(arr_al), len(arr_bl)
    for b_idx in range(n_boot):
        s_ah = arr_ah[rng.integers(0, nah, size=nah)]
        s_bh = arr_bh[rng.integers(0, nbh, size=nbh)]
        s_al = arr_al[rng.integers(0, nal, size=nal)]
        s_bl = arr_bl[rng.integers(0, nbl, size=nbl)]
        boot_dids[b_idx] = (stat_fn(s_ah) - stat_fn(s_bh)) - (stat_fn(s_al) - stat_fn(s_bl))
    lower = float(np.percentile(boot_dids, 100.0 * (alpha / 2.0)))
    upper = float(np.percentile(boot_dids, 100.0 * (1.0 - alpha / 2.0)))
    return {
        "delta_high": delta_high,
        "delta_low": delta_low,
        "estimate": did_estimate,
        "ci_low": lower,
        "ci_high": upper,
    }


def summarize_condition_seeds(
    values: Sequence[float],
    seed: int = 42,
    n_boot: int = 10000,
) -> dict[str, float]:
    """Summarize seed-level condition metrics with parametric and robust statistics."""
    arr = np.asarray(values, dtype=np.float64)
    n = len(arr)
    if n == 0:
        return {
            "n": 0,
            "mean": math.nan,
            "sd": math.nan,
            "median": math.nan,
            "iqr": math.nan,
            "iqm": math.nan,
            "ci_low": math.nan,
            "ci_high": math.nan,
        }
    q25, q75 = np.percentile(arr, [25.0, 75.0])
    iqm_val = compute_iqm(arr)
    ci_low, ci_high = bootstrap_ci(arr, stat_fn=compute_iqm, n_boot=n_boot, seed=seed)
    return {
        "n": int(n),
        "mean": float(np.mean(arr)),
        "sd": float(np.std(arr, ddof=1)) if n > 1 else 0.0,
        "median": float(np.median(arr)),
        "iqr": float(q75 - q25),
        "iqm": iqm_val,
        "ci_low": ci_low,
        "ci_high": ci_high,
    }


def hedges_g(group_a: Sequence[float], group_b: Sequence[float]) -> float:
    """Compute small-sample bias-corrected Hedges' g (mean_a - mean_b)."""
    a = np.asarray(group_a, dtype=np.float64)
    b = np.asarray(group_b, dtype=np.float64)
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return math.nan
    va = float(np.var(a, ddof=1))
    vb = float(np.var(b, ddof=1))
    pooled_var = ((na - 1) * va + (nb - 1) * vb) / (na + nb - 2)
    if pooled_var <= 0.0:
        return 0.0
    d = (float(np.mean(a)) - float(np.mean(b))) / math.sqrt(pooled_var)
    correction = 1.0 - (3.0 / (4.0 * (na + nb) - 9.0))
    return float(d * correction)


def cliffs_delta(group_a: Sequence[float], group_b: Sequence[float]) -> float:
    """Compute non-parametric Cliff's delta dominance in [-1, 1]."""
    a = np.asarray(group_a, dtype=np.float64)
    b = np.asarray(group_b, dtype=np.float64)
    if len(a) == 0 or len(b) == 0:
        return math.nan
    diff = a[:, None] - b[None, :]
    gt = int(np.sum(diff > 0.0))
    lt = int(np.sum(diff < 0.0))
    return float((gt - lt) / (len(a) * len(b)))


def permutation_test_two_sided(
    group_a: Sequence[float],
    group_b: Sequence[float],
    n_perm: int = 10000,
    seed: int = 42,
) -> float:
    """Two-sided Monte Carlo permutation p-value on difference of means."""
    a = np.asarray(group_a, dtype=np.float64)
    b = np.asarray(group_b, dtype=np.float64)
    if len(a) == 0 or len(b) == 0:
        return math.nan
    obs_diff = abs(float(np.mean(a)) - float(np.mean(b)))
    combined = np.concatenate([a, b])
    na = len(a)
    rng = np.random.default_rng(seed)
    exceed = 0
    for _ in range(n_perm):
        perm = rng.permutation(combined)
        diff = abs(float(np.mean(perm[:na])) - float(np.mean(perm[na:])))
        if diff >= obs_diff - 1e-12:
            exceed += 1
    return float((exceed + 1) / (n_perm + 1))


def holm_bonferroni(p_values: Sequence[float]) -> list[float]:
    """Adjust family-wise p-values using Holm-Bonferroni step-down correction."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda pair: pair[1])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p_val) in enumerate(indexed):
        scaled = min(1.0, float(p_val) * (m - rank))
        running_max = max(running_max, scaled)
        adjusted[orig_idx] = running_max
    return adjusted


def compute_auc_return(eval_steps: Sequence[int], mean_returns: Sequence[float]) -> float:
    """Compute horizon-normalized trapezoidal area under the learning curve."""
    steps = np.asarray(eval_steps, dtype=np.float64)
    returns = np.asarray(mean_returns, dtype=np.float64)
    if len(steps) < 2 or steps[-1] <= steps[0]:
        return float(np.mean(returns)) if len(returns) > 0 else math.nan
    order = np.argsort(steps)
    steps = steps[order]
    returns = returns[order]
    area = float(np.trapezoid(returns, steps))
    return float(area / (steps[-1] - steps[0]))


def compute_timesteps_to_threshold(
    eval_steps: Sequence[int],
    mean_returns: Sequence[float],
    collision_rates: Sequence[float],
    tau_r: float,
    tau_c: float,
    consecutive: int = 2,
) -> int | None:
    """Return first checkpoint meeting dual return/safety thresholds consecutively."""
    if consecutive < 1:
        raise ValueError("consecutive must be at least 1")
    streak = 0
    first_candidate: int | None = None
    for step, ret, col in zip(eval_steps, mean_returns, collision_rates):
        if float(ret) >= tau_r and float(col) <= tau_c:
            if streak == 0:
                first_candidate = int(step)
            streak += 1
            if streak >= consecutive:
                return first_candidate
        else:
            streak = 0
            first_candidate = None
    return None


def aggregate_experiment_runs(
    experiments_dir: str | Path,
    out_dir: str | Path | None = None,
    tau_r: float = 23.0,
    tau_c: float = 0.10,
    consecutive: int = 2,
    bootstrap_seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Aggregate per-seed and per-condition metrics from saved run directories."""
    exp_root = Path(experiments_dir)
    seed_rows: list[dict[str, object]] = []

    for meta_path in sorted(exp_root.rglob(RUN_METADATA_FILENAME)):
        run_dir = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        row: dict[str, object] = {
            "experiment_id": meta.get("experiment_id", run_dir.parent.name),
            "seed": meta.get("seed"),
            "run_id": meta.get("run_id", ""),
            "attempt_index": meta.get("attempt_index", 1),
            "run_status": meta.get("run_status", "unknown"),
            "resumed_from": meta.get("resumed_from"),
            "restarted_from": meta.get("restarted_from"),
            "run_dir": str(run_dir),
            "wall_clock_sec": meta.get("wall_clock_sec"),
            "gamma_algo": meta.get("gamma_algo"),
            "gamma_shaping": meta.get("gamma_shaping"),
            "mean_return_raw": math.nan,
            "collision_rate": math.nan,
            "offroad_rate": math.nan,
            "success_rate": math.nan,
            "step_weighted_mean_speed_mps": math.nan,
            "mean_episode_length": math.nan,
            "auc_return": math.nan,
            "timesteps_to_threshold": math.nan,
            "final_eval_source": "none",
        }
        eval_summary_path = run_dir / EVAL_SUMMARY_FILENAME
        if eval_summary_path.exists():
            df_eval = pd.read_csv(eval_summary_path)
            if not df_eval.empty:
                df_eval = df_eval.sort_values("eval_step")
                last = df_eval.iloc[-1]
                row["mean_return_raw"] = float(last["mean_return_raw"])
                row["collision_rate"] = float(last["collision_rate"])
                row["offroad_rate"] = float(last["offroad_rate"])
                row["success_rate"] = float(last["success_rate"])
                row["step_weighted_mean_speed_mps"] = float(last["step_weighted_mean_speed_mps"])
                row["mean_episode_length"] = float(last["mean_episode_length"])
                row["final_eval_source"] = "periodic_eval"
                row["auc_return"] = compute_auc_return(
                    df_eval["eval_step"].to_numpy(),
                    df_eval["mean_return_raw"].to_numpy(),
                )
                t_thresh = compute_timesteps_to_threshold(
                    df_eval["eval_step"].to_numpy(),
                    df_eval["mean_return_raw"].to_numpy(),
                    df_eval["collision_rate"].to_numpy(),
                    tau_r=tau_r,
                    tau_c=tau_c,
                    consecutive=consecutive,
                )
                if t_thresh is not None:
                    row["timesteps_to_threshold"] = float(t_thresh)

        final_eval_path = run_dir / "final_eval" / EVAL_SUMMARY_FILENAME
        if final_eval_path.exists():
            df_final = pd.read_csv(final_eval_path)
            if not df_final.empty:
                df_final = df_final.sort_values("eval_step")
                last_final = df_final.iloc[-1]
                row["mean_return_raw"] = float(last_final["mean_return_raw"])
                row["collision_rate"] = float(last_final["collision_rate"])
                row["offroad_rate"] = float(last_final["offroad_rate"])
                row["success_rate"] = float(last_final["success_rate"])
                row["step_weighted_mean_speed_mps"] = float(
                    last_final["step_weighted_mean_speed_mps"]
                )
                row["mean_episode_length"] = float(last_final["mean_episode_length"])
                row["final_eval_source"] = "final_eval"

        seed_rows.append(row)

    per_seed_df = pd.DataFrame(seed_rows)
    condition_rows: list[dict[str, object]] = []
    if not per_seed_df.empty:
        for exp_id, group in per_seed_df.groupby("experiment_id", sort=True):
            completed = group[group["run_status"] == "completed"]
            valid_returns = completed["mean_return_raw"].dropna().to_numpy()
            valid_collisions = completed["collision_rate"].dropna().to_numpy()
            valid_success = completed["success_rate"].dropna().to_numpy()
            ret_stats = summarize_condition_seeds(valid_returns, seed=bootstrap_seed)
            col_stats = summarize_condition_seeds(valid_collisions, seed=bootstrap_seed)
            suc_stats = summarize_condition_seeds(valid_success, seed=bootstrap_seed)
            reached_count = int(completed["timesteps_to_threshold"].notna().sum())
            reached_rate = (
                float(reached_count / len(completed)) if len(completed) > 0 else math.nan
            )
            condition_rows.append(
                {
                    "experiment_id": exp_id,
                    "n_planned": int(len(group)),
                    "n_completed": int(len(completed)),
                    "n_failed_nan": int((group["run_status"] == "failed_nan").sum()),
                    "n_failed_infra": int((group["run_status"] == "failed_infra").sum()),
                    "return_iqm": ret_stats["iqm"],
                    "return_ci_low": ret_stats["ci_low"],
                    "return_ci_high": ret_stats["ci_high"],
                    "return_mean": ret_stats["mean"],
                    "return_sd": ret_stats["sd"],
                    "return_median": ret_stats["median"],
                    "return_iqr": ret_stats["iqr"],
                    "collision_mean": col_stats["mean"],
                    "collision_iqm": col_stats["iqm"],
                    "success_mean": suc_stats["mean"],
                    "success_iqm": suc_stats["iqm"],
                    "reached_threshold_count": reached_count,
                    "reached_threshold_rate": reached_rate,
                }
            )
    per_condition_df = pd.DataFrame(condition_rows)

    if out_dir is not None:
        out_path = Path(out_dir)
        out_path.mkdir(parents=True, exist_ok=True)
        per_seed_df.to_csv(out_path / "per_seed_summary.csv", index=False)
        per_condition_df.to_csv(out_path / "per_condition_summary.csv", index=False)

    return per_seed_df, per_condition_df
