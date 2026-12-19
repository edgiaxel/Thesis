"""Generate presentation-ready evaluation visualizations from synthetic dummy data.

PERINGATAN METODOLOGIS:
Skrip ini memvisualisasikan DATA SINTETIS ILUSTRATIF (DUMMY) untuk keperluan
demonstrasi sidang skripsi. Setiap grafik diberi label eksplisit bahwa data
bersifat ilustratif dan BUKAN hasil eksperimen aktual.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

try:
    from src.evaluation.analysis import (
        bootstrap_ci,
        bootstrap_contrast_ci,
        bootstrap_did_ci,
        compute_iqm,
        summarize_condition_seeds,
    )
except ImportError as exc:
    raise SystemExit(
        "[ERROR] Gagal mengimpor modul analisis proyek (src.evaluation.analysis). "
        f"Pastikan skrip dijalankan dari environment proyek dengan PYTHONPATH root repo. Detail: {exc}"
    )

DUMMY_BANNER = "DATA SINTETIS ILUSTRATIF (DUMMY) - BUKAN HASIL EKSPERIMEN AKTUAL"

SHORT_ORDER = ["E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08"]
CONDITION_LABELS = {
    "E01": "E01\nDQN\nOrig | Fixed",
    "E02": "E02\nDQN\nPBRS | Fixed",
    "E03": "E03\nDQN\nOrig | Optuna",
    "E04": "E04\nDQN\nPBRS | Optuna",
    "E05": "E05\nPPO\nOrig | Fixed",
    "E06": "E06\nPPO\nPBRS | Fixed",
    "E07": "E07\nPPO\nOrig | Optuna",
    "E08": "E08\nPPO\nPBRS | Optuna",
}

CONDITION_COLORS = {
    "E01": "#4E79A7",  # DQN Original Fixed
    "E02": "#1F4E78",  # DQN PBRS Fixed
    "E03": "#76B7B2",  # DQN Original Optuna
    "E04": "#2E8B57",  # DQN PBRS Optuna
    "E05": "#F28E2B",  # PPO Original Fixed
    "E06": "#C0392B",  # PPO PBRS Fixed
    "E07": "#EDC948",  # PPO Original Optuna
    "E08": "#9C27B0",  # PPO PBRS Optuna
}


def _configure_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "#FAFAFA",
            "axes.edgecolor": "#CCCCCC",
            "axes.grid": True,
            "grid.color": "#E2E2E2",
            "grid.linestyle": "--",
            "grid.linewidth": 0.7,
            "font.size": 10,
            "axes.titlesize": 11.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 10,
            "xtick.labelsize": 8.8,
            "ytick.labelsize": 9,
            "legend.fontsize": 8.8,
            "figure.titlesize": 13,
        }
    )


def _add_dummy_stamp(fig: plt.Figure, subtitle: str | None = None) -> None:
    """Stamp every figure clearly as synthetic illustrative dummy data."""
    fig.text(
        0.5,
        0.975,
        DUMMY_BANNER,
        ha="center",
        va="top",
        fontsize=9.5,
        fontweight="bold",
        color="#8B0000",
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "#FFF0F0", "edgecolor": "#CC4444"},
    )
    if subtitle:
        fig.text(
            0.5,
            0.012,
            subtitle,
            ha="center",
            va="bottom",
            fontsize=8.3,
            color="#444444",
            style="italic",
        )


def _compute_metric_summary(
    eval_df: pd.DataFrame, metric_col: str, stat_mode: str = "mean", seed: int = 42
) -> pd.DataFrame:
    """Compute per-condition summary and 95% percentile bootstrap CI."""
    rows: list[dict[str, object]] = []
    stat_fn = np.mean if stat_mode == "mean" else compute_iqm
    for sid in SHORT_ORDER:
        sub = eval_df[eval_df["short_id"] == sid]
        vals = sub[metric_col].dropna().to_numpy(dtype=np.float64)
        stats = summarize_condition_seeds(vals, seed=seed, n_boot=5000)
        ci_low, ci_high = bootstrap_ci(vals, stat_fn=stat_fn, n_boot=5000, seed=seed)
        center = float(stat_fn(vals))
        rows.append(
            {
                "short_id": sid,
                "label": CONDITION_LABELS[sid],
                "algorithm": sub["algorithm"].iloc[0],
                "reward_condition": sub["reward_condition"].iloc[0],
                "hpo_strategy": sub["hpo_strategy"].iloc[0],
                "n": stats["n"],
                "center": center,
                "mean": stats["mean"],
                "sd": stats["sd"],
                "median": stats["median"],
                "iqr": stats["iqr"],
                "iqm": stats["iqm"],
                "ci_low": ci_low,
                "ci_high": ci_high,
                "err_low": max(0.0, center - ci_low),
                "err_high": max(0.0, ci_high - center),
            }
        )
    return pd.DataFrame(rows)


def _save_fig(fig: plt.Figure, path: Path) -> None:
    fig.savefig(path, dpi=180, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def plot_mean_return(eval_df: pd.DataFrame, out_path: Path) -> pd.DataFrame:
    summary = _compute_metric_summary(eval_df, "mean_return_raw", stat_mode="mean")
    fig, ax = plt.subplots(figsize=(11, 5.6))
    x = np.arange(len(summary))
    colors = [CONDITION_COLORS[s] for s in summary["short_id"]]

    bars = ax.bar(
        x,
        summary["mean"],
        yerr=[summary["err_low"], summary["err_high"]],
        capsize=5,
        color=colors,
        alpha=0.88,
        edgecolor="#222222",
        linewidth=0.8,
        error_kw={"elinewidth": 1.4, "ecolor": "#222222"},
        label="Mean Raw Return ± 95% Bootstrap CI",
    )
    ax.scatter(
        x,
        summary["iqm"],
        color="#FFD700",
        edgecolor="#111111",
        marker="D",
        s=55,
        zorder=5,
        label="IQM (Interquartile Mean)",
    )
    ax.axhline(23.0, color="#666666", linestyle=":", linewidth=1.1, label="Ambang Referensi τ_R = 23.0")

    for bar, mean_val, err_hi in zip(bars, summary["mean"], summary["err_high"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            bar.get_height() + err_hi + 0.55,
            f"{mean_val:.2f}",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
        )

    ax.set_xticks(x)
    ax.set_xticklabels(summary["label"])
    ax.set_ylim(0, 31.5)
    ax.set_ylabel("Mean Raw Return (Reward Asli HighwayEnv)")
    ax.set_title("1. Perbandingan Mean Raw Return (N = 20 Seed Sintetis, 30 Episode Evaluasi/Seed)", pad=12)
    ax.legend(loc="lower right", framealpha=0.92)

    fig.subplots_adjust(top=0.84, bottom=0.16)
    _add_dummy_stamp(
        fig,
        "Evaluasi menggunakan reward asli HighwayEnv (PBRS nonaktif). Error bar = 95% bootstrap CI ilustratif.",
    )
    _save_fig(fig, out_path)
    return summary


def plot_collision_rate(eval_df: pd.DataFrame, out_path: Path) -> pd.DataFrame:
    summary = _compute_metric_summary(eval_df, "collision_rate", stat_mode="mean")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    x = np.arange(len(summary))
    colors = [CONDITION_COLORS[s] for s in summary["short_id"]]

    bars = ax.bar(
        x,
        summary["mean"] * 100.0,
        yerr=[summary["err_low"] * 100.0, summary["err_high"] * 100.0],
        capsize=5,
        color=colors,
        alpha=0.88,
        edgecolor="#222222",
        linewidth=0.8,
        error_kw={"elinewidth": 1.4, "ecolor": "#222222"},
    )
    ax.axhline(10.0, color="#B22222", linestyle=":", linewidth=1.2, label="Ambang Referensi Keselamatan τ_c = 10%")

    for bar, col_val, err_hi in zip(bars, summary["mean"], summary["err_high"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            bar.get_height() + err_hi * 100.0 + 0.6,
            f"{col_val * 100:.1f}%",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
        )

    ax.set_xticks(x)
    ax.set_xticklabels(summary["label"])
    ax.set_ylim(0, 35.0)
    ax.set_ylabel("Collision Rate (%) [Lebih Rendah = Lebih Aman]")
    ax.set_title("2. Perbandingan Collision Rate E01-E08 (Lebih Rendah = Lebih Sedikit Tabrakan)", pad=12)
    ax.legend(loc="upper right", framealpha=0.92)

    fig.subplots_adjust(top=0.84, bottom=0.16)
    _add_dummy_stamp(
        fig,
        "Catatan: Pada highway-fast-v0 (offroad_terminal=False), off-road terminal rate bernilai 0.0% pada seluruh kondisi.",
    )
    _save_fig(fig, out_path)
    return summary


def plot_mean_speed(eval_df: pd.DataFrame, out_path: Path) -> pd.DataFrame:
    summary = _compute_metric_summary(eval_df, "mean_speed_mps", stat_mode="mean")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    x = np.arange(len(summary))
    colors = [CONDITION_COLORS[s] for s in summary["short_id"]]

    bars = ax.bar(
        x,
        summary["mean"],
        yerr=[summary["err_low"], summary["err_high"]],
        capsize=5,
        color=colors,
        alpha=0.88,
        edgecolor="#222222",
        linewidth=0.8,
        error_kw={"elinewidth": 1.4, "ecolor": "#222222"},
    )
    ax.axhline(20.0, color="#666666", linestyle="--", linewidth=1.0, label="Batas Bawah Reward Kecepatan (20 m/s)")
    ax.axhline(30.0, color="#2E7D32", linestyle=":", linewidth=1.2, label="Target Kecepatan PBRS v* (30 m/s)")

    for bar, spd_val, err_hi in zip(bars, summary["mean"], summary["err_high"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            bar.get_height() + err_hi + 0.35,
            f"{spd_val:.2f}",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
        )

    ax.set_xticks(x)
    ax.set_xticklabels(summary["label"])
    ax.set_ylim(15.0, 32.5)
    ax.set_ylabel("Kecepatan Rata-rata (m/s)")
    ax.set_title("3. Perbandingan Kecepatan Rata-rata Mengemudi E01-E08 (m/s)", pad=12)
    ax.legend(loc="lower right", framealpha=0.92)

    fig.subplots_adjust(top=0.84, bottom=0.16)
    _add_dummy_stamp(
        fig,
        "Kecepatan tinggi meningkatkan return hanya jika tidak mengorbankan keselamatan (trade-off kecepatan vs tabrakan).",
    )
    _save_fig(fig, out_path)
    return summary


def plot_learning_curves(curve_df: pd.DataFrame, out_path: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 5.2), sharey=True)

    panels = [
        (
            axes[0],
            "DQN: Kurva Belajar Sintetis (10k-100k Timesteps)",
            [
                ("E01", "E01 DQN Orig | Fixed", "#4E79A7", "--"),
                ("E02", "E02 DQN PBRS | Fixed", "#1F4E78", "-"),
                ("E03", "E03 DQN Orig | Optuna", "#76B7B2", "--"),
                ("E04", "E04 DQN PBRS | Optuna", "#2E8B57", "-"),
            ],
        ),
        (
            axes[1],
            "PPO: Kurva Belajar Sintetis (10k-100k Timesteps)",
            [
                ("E05", "E05 PPO Orig | Fixed", "#F28E2B", "--"),
                ("E06", "E06 PPO PBRS | Fixed", "#C0392B", "-"),
                ("E07", "E07 PPO Orig | Optuna", "#B58900", "--"),
                ("E08", "E08 PPO PBRS | Optuna", "#9C27B0", "-"),
            ],
        ),
    ]

    for ax, title, series_specs in panels:
        for sid, label, color, linestyle in series_specs:
            sub = curve_df[curve_df["short_id"] == sid]
            grouped = sub.groupby("eval_step")["mean_return_raw"]
            steps = grouped.mean().index.to_numpy() / 1000.0
            mean_vals = grouped.mean().to_numpy()
            sd_vals = grouped.std(ddof=1).to_numpy()
            ax.plot(steps, mean_vals, label=label, color=color, linestyle=linestyle, linewidth=2.0, marker="o", markersize=4)
            ax.fill_between(steps, mean_vals - sd_vals, mean_vals + sd_vals, color=color, alpha=0.13)

        ax.axhline(23.0, color="#555555", linestyle=":", linewidth=1.0, label="τ_R = 23.0")
        ax.set_title(title)
        ax.set_xlabel("Training Timesteps (Ribu / k)")
        ax.set_xticks(np.arange(10, 101, 10))
        ax.set_ylim(6, 29)
        ax.legend(loc="lower right", framealpha=0.92, fontsize=8.3)

    axes[0].set_ylabel("Mean Raw Return Evaluasi Periodik (± 1 SD)")
    fig.suptitle("4. Kurva Belajar Sintetis per Kondisi Representatif (Mean ± SD Lintas 20 Seed)", y=0.91, fontweight="bold")
    fig.subplots_adjust(top=0.80, bottom=0.16, wspace=0.08)
    _add_dummy_stamp(
        fig,
        "KURVA SINTETIS (DUMMY): Pita arsiran = ±1 SD lintas 20 seed sintetis. Titik evaluasi periodik setiap 10k langkah.",
    )
    _save_fig(fig, out_path)


def plot_factorial_comparison(eval_df: pd.DataFrame, out_path: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12.0, 5.2), sharey=True)

    for ax, hpo in zip(axes, ["Fixed", "Optuna"]):
        for algo, color, marker in [("DQN", "#1F4E78", "o"), ("PPO", "#C0392B", "s")]:
            means = []
            err_lows = []
            err_highs = []
            for reward in ["Original", "PBRS"]:
                vals = eval_df[
                    (eval_df["algorithm"] == algo)
                    & (eval_df["reward_condition"] == reward)
                    & (eval_df["hpo_strategy"] == hpo)
                ]["mean_return_raw"].to_numpy(dtype=np.float64)
                m = float(np.mean(vals))
                lo, hi = bootstrap_ci(vals, stat_fn=np.mean, n_boot=5000, seed=42)
                means.append(m)
                err_lows.append(m - lo)
                err_highs.append(hi - m)

            x = np.array([0, 1])
            ax.errorbar(
                x + (-0.04 if algo == "DQN" else 0.04),
                means,
                yerr=[err_lows, err_highs],
                color=color,
                marker=marker,
                markersize=7,
                linewidth=2.2,
                capsize=5,
                label=f"{algo} (Mean ± 95% CI)",
            )
            delta = means[1] - means[0]
            mid_y = 0.5 * (means[0] + means[1]) + (0.65 if algo == "DQN" else -0.85)
            ax.annotate(
                f"Δ {algo} = {delta:+.2f}",
                xy=(0.5, mid_y),
                ha="center",
                fontsize=8.8,
                fontweight="bold",
                color=color,
            )

        ax.set_xticks([0, 1])
        ax.set_xticklabels(["Original Reward", "PBRS Reward"])
        ax.set_xlim(-0.35, 1.35)
        ax.set_ylim(18.0, 26.5)
        ax.set_title(f"Strategi Hyperparameter: {hpo}")
        ax.legend(loc="upper left", framealpha=0.92)

    axes[0].set_ylabel("Mean Raw Return (Reward Asli)")
    fig.suptitle("5. Ilustrasi Desain Faktorial 2 × 2 × 2 (Algoritma × Reward × Strategi HPO)", y=0.91, fontweight="bold")
    fig.subplots_adjust(top=0.80, bottom=0.16, wspace=0.08)
    _add_dummy_stamp(
        fig,
        "Menunjukkan efek utama & interaksi: selisih PBRS-Original dapat berubah bergantung pada algoritma maupun strategi HPO.",
    )
    _save_fig(fig, out_path)


def plot_cross_seed_variability(eval_df: pd.DataFrame, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(11.5, 5.8))
    rng = np.random.default_rng(123)

    data_groups = []
    positions = np.arange(1, len(SHORT_ORDER) + 1)
    for sid in SHORT_ORDER:
        vals = eval_df[eval_df["short_id"] == sid]["mean_return_raw"].to_numpy(dtype=np.float64)
        data_groups.append(vals)

    bp = ax.boxplot(
        data_groups,
        positions=positions,
        widths=0.46,
        patch_artist=True,
        showfliers=False,
        medianprops={"color": "#111111", "linewidth": 2.0},
        whiskerprops={"color": "#555555", "linewidth": 1.1},
        capprops={"color": "#555555", "linewidth": 1.1},
    )

    for patch, sid in zip(bp["boxes"], SHORT_ORDER):
        patch.set_facecolor(CONDITION_COLORS[sid])
        patch.set_alpha(0.38)
        patch.set_edgecolor("#222222")

    for pos, vals, sid in zip(positions, data_groups, SHORT_ORDER):
        jitter = rng.uniform(-0.14, 0.14, size=len(vals))
        ax.scatter(
            pos + jitter,
            vals,
            color=CONDITION_COLORS[sid],
            alpha=0.82,
            s=26,
            edgecolor="white",
            linewidth=0.4,
            zorder=3,
        )
        mean_val = float(np.mean(vals))
        iqm_val = compute_iqm(vals)
        q25, q75 = np.percentile(vals, [25.0, 75.0])
        sd_val = float(np.std(vals, ddof=1))
        ax.scatter(pos, mean_val, color="black", marker="o", s=45, zorder=5, label="Mean" if pos == 1 else "")
        ax.scatter(
            pos,
            iqm_val,
            color="#FFD700",
            edgecolor="black",
            marker="D",
            s=52,
            zorder=6,
            label="IQM (Interquartile Mean)" if pos == 1 else "",
        )
        ax.text(
            pos,
            13.3,
            f"SD={sd_val:.2f}\nIQR={q75 - q25:.2f}",
            ha="center",
            va="top",
            fontsize=7.8,
            color="#333333",
        )

    ax.set_xticks(positions)
    ax.set_xticklabels([CONDITION_LABELS[s] for s in SHORT_ORDER])
    ax.set_ylim(11.0, 30.0)
    ax.set_ylabel("Mean Raw Return per Seed (20 Seed per Kondisi)")
    ax.set_title("6. Variabilitas Lintas Seed: Box (Median & IQR), Titik Seed, Mean, SD, dan IQM", pad=12)
    ax.legend(loc="upper left", framealpha=0.92)

    fig.subplots_adjust(top=0.84, bottom=0.17)
    _add_dummy_stamp(
        fig,
        "Sebaran 20 seed menunjukkan tumpang tindih antar kondisi: satu seed saja tidak cukup untuk menyimpulkan keunggulan algoritma RL.",
    )
    _save_fig(fig, out_path)


def plot_bootstrap_ci_demo(eval_df: pd.DataFrame, out_path: Path) -> None:
    """Plot illustrative 95% percentile bootstrap CIs for IQM and factorial contrasts."""
    fig, axes = plt.subplots(1, 2, figsize=(14.2, 5.6))

    # Left panel: Per-condition IQM with 95% percentile bootstrap CI
    ax_left = axes[0]
    iqm_rows = _compute_metric_summary(eval_df, "mean_return_raw", stat_mode="iqm")
    y_pos = np.arange(len(iqm_rows))
    for idx, row in iqm_rows.iterrows():
        color = CONDITION_COLORS[row["short_id"]]
        ax_left.errorbar(
            row["center"],
            idx,
            xerr=[[row["err_low"]], [row["err_high"]]],
            fmt="D",
            color=color,
            ecolor=color,
            elinewidth=2.2,
            capsize=4,
            markersize=6.5,
        )
        ax_left.text(
            row["ci_high"] + 0.18,
            idx,
            f"{row['center']:.2f} [{row['ci_low']:.2f}, {row['ci_high']:.2f}]",
            va="center",
            fontsize=8.0,
        )

    ax_left.set_yticks(y_pos)
    ax_left.set_yticklabels([f"{s} ({CONDITION_LABELS[s].splitlines()[1]} {CONDITION_LABELS[s].splitlines()[2]})" for s in iqm_rows["short_id"]])
    ax_left.invert_yaxis()
    ax_left.set_xlim(18.0, 29.8)
    ax_left.set_xlabel("IQM Raw Return & 95% Bootstrap CI")
    ax_left.set_title("A. Bootstrap 95% CI untuk IQM per Kondisi")

    # Right panel: Factorial contrasts (PBRS - Original) and DiD
    ax_right = axes[1]
    contrasts = []
    pairs = [
        ("PBRS - Orig (DQN Fixed)", "E02", "E01"),
        ("PBRS - Orig (DQN Optuna)", "E04", "E03"),
        ("PBRS - Orig (PPO Fixed)", "E06", "E05"),
        ("PBRS - Orig (PPO Optuna)", "E08", "E07"),
    ]
    for label, sid_a, sid_b in pairs:
        ga = eval_df[eval_df["short_id"] == sid_a]["mean_return_raw"].to_numpy(dtype=np.float64)
        gb = eval_df[eval_df["short_id"] == sid_b]["mean_return_raw"].to_numpy(dtype=np.float64)
        res = bootstrap_contrast_ci(ga, gb, stat_fn=compute_iqm, n_boot=5000, seed=42)
        contrasts.append((label, res["estimate"], res["ci_low"], res["ci_high"], "#2B5B84"))

    # Add Difference-in-Differences example: (E04 - E03) - (E02 - E01)
    did_dqn = bootstrap_did_ci(
        eval_df[eval_df["short_id"] == "E04"]["mean_return_raw"].to_numpy(dtype=np.float64),
        eval_df[eval_df["short_id"] == "E03"]["mean_return_raw"].to_numpy(dtype=np.float64),
        eval_df[eval_df["short_id"] == "E02"]["mean_return_raw"].to_numpy(dtype=np.float64),
        eval_df[eval_df["short_id"] == "E01"]["mean_return_raw"].to_numpy(dtype=np.float64),
        stat_fn=compute_iqm,
        n_boot=5000,
        seed=42,
    )
    contrasts.append(
        ("DiD DQN: (Optuna Δ) - (Fixed Δ)", did_dqn["estimate"], did_dqn["ci_low"], did_dqn["ci_high"], "#8B3A62")
    )

    y_c = np.arange(len(contrasts))
    ax_right.axvline(0.0, color="#B22222", linestyle="--", linewidth=1.2, label="Garis Nol (Tidak Ada Selisih)")
    for idx, (label, est, lo, hi, color) in enumerate(contrasts):
        ax_right.errorbar(
            est,
            idx,
            xerr=[[max(0.0, est - lo)], [max(0.0, hi - est)]],
            fmt="o",
            color=color,
            ecolor=color,
            elinewidth=2.2,
            capsize=4,
            markersize=6.5,
        )
        ax_right.text(
            hi + 0.16,
            idx,
            f"{est:+.2f} [{lo:+.2f}, {hi:+.2f}]",
            va="center",
            fontsize=8.0,
        )

    ax_right.set_yticks(y_c)
    ax_right.set_yticklabels([c[0] for c in contrasts])
    ax_right.invert_yaxis()
    ax_right.set_xlim(-3.2, 6.4)
    ax_right.set_ylim(len(contrasts) - 0.3, -0.75)
    ax_right.set_xlabel("Selisih IQM Raw Return (Estimasi ± 95% Bootstrap CI)")
    ax_right.set_title("B. Bootstrap 95% CI Kontras & Interaksi (DiD)")
    ax_right.legend(loc="upper right", framealpha=0.94, fontsize=8.3)

    fig.suptitle("7. Demonstrasi Bootstrap 95% Confidence Interval (Ilustratif / Non-Konfirmatori)", y=0.91, fontweight="bold")
    fig.subplots_adjust(top=0.80, bottom=0.16, wspace=0.58)
    _add_dummy_stamp(
        fig,
        "CATATAN METODOLOGIS: CI ilustratif ini TIDAK menyiratkan signifikansi statistik nyata tanpa hasil uji eksperimen utama.",
    )
    _save_fig(fig, out_path)


def plot_overview_dashboard(eval_df: pd.DataFrame, curve_df: pd.DataFrame, out_path: Path) -> None:
    """Create a compact 2x2 overview dashboard suitable for one presentation slide."""
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 8.6))
    x = np.arange(len(SHORT_ORDER))
    colors = [CONDITION_COLORS[s] for s in SHORT_ORDER]

    # Top-left: Mean Return
    ret_sum = _compute_metric_summary(eval_df, "mean_return_raw", stat_mode="mean")
    ax = axes[0, 0]
    ax.bar(
        x,
        ret_sum["mean"],
        yerr=[ret_sum["err_low"], ret_sum["err_high"]],
        color=colors,
        capsize=4,
        edgecolor="#222222",
        alpha=0.88,
    )
    ax.scatter(x, ret_sum["iqm"], color="#FFD700", edgecolor="#111111", marker="D", s=38, zorder=5, label="IQM")
    ax.set_xticks(x)
    ax.set_xticklabels(SHORT_ORDER)
    ax.set_ylim(0, 30.0)
    ax.set_ylabel("Mean Raw Return")
    ax.set_title("Mean Raw Return ± 95% Bootstrap CI")
    ax.legend(loc="lower right", fontsize=8.2)

    # Top-right: Collision Rate
    col_sum = _compute_metric_summary(eval_df, "collision_rate", stat_mode="mean")
    ax = axes[0, 1]
    ax.bar(
        x,
        col_sum["mean"] * 100.0,
        yerr=[col_sum["err_low"] * 100.0, col_sum["err_high"] * 100.0],
        color=colors,
        capsize=4,
        edgecolor="#222222",
        alpha=0.88,
    )
    ax.axhline(10.0, color="#B22222", linestyle=":", linewidth=1.1, label="τ_c = 10%")
    ax.set_xticks(x)
    ax.set_xticklabels(SHORT_ORDER)
    ax.set_ylim(0, 34.0)
    ax.set_ylabel("Collision Rate (%)")
    ax.set_title("Collision Rate (Lebih Rendah = Lebih Aman)")
    ax.legend(loc="upper right", fontsize=8.2)

    # Bottom-left: Mean Speed
    spd_sum = _compute_metric_summary(eval_df, "mean_speed_mps", stat_mode="mean")
    ax = axes[1, 0]
    ax.bar(
        x,
        spd_sum["mean"],
        yerr=[spd_sum["err_low"], spd_sum["err_high"]],
        color=colors,
        capsize=4,
        edgecolor="#222222",
        alpha=0.88,
    )
    ax.axhline(30.0, color="#2E7D32", linestyle=":", linewidth=1.1, label="v* = 30 m/s")
    ax.set_xticks(x)
    ax.set_xticklabels(SHORT_ORDER)
    ax.set_ylim(18.0, 32.0)
    ax.set_ylabel("Kecepatan Rata-rata (m/s)")
    ax.set_title("Kecepatan Mengemudi Rata-rata (m/s)")
    ax.legend(loc="lower right", fontsize=8.2)

    # Bottom-right: Representative Learning Curves
    ax = axes[1, 1]
    for sid, lbl, ls in [
        ("E01", "E01 DQN Orig-Fixed", "--"),
        ("E02", "E02 DQN PBRS-Fixed", "-"),
        ("E05", "E05 PPO Orig-Fixed", "--"),
        ("E08", "E08 PPO PBRS-Optuna", "-"),
    ]:
        sub = curve_df[curve_df["short_id"] == sid]
        grp = sub.groupby("eval_step")["mean_return_raw"]
        steps = grp.mean().index.to_numpy() / 1000.0
        m = grp.mean().to_numpy()
        sd = grp.std(ddof=1).to_numpy()
        c = CONDITION_COLORS[sid]
        ax.plot(steps, m, color=c, linestyle=ls, linewidth=1.9, label=lbl)
        ax.fill_between(steps, m - sd, m + sd, color=c, alpha=0.12)
    ax.set_xlabel("Timesteps (k)")
    ax.set_ylabel("Raw Return (±1 SD)")
    ax.set_title("Kurva Belajar Sintetis (Kondisi Representatif)")
    ax.set_ylim(8, 28)
    ax.legend(loc="lower right", fontsize=8.0)

    fig.suptitle("Dashboard Ringkas Demonstrasi Evaluasi Skripsi (8 Kondisi E01-E08)", y=0.925, fontweight="bold")
    fig.subplots_adjust(top=0.86, bottom=0.09, hspace=0.30, wspace=0.20)
    _add_dummy_stamp(
        fig,
        "ILUSTRASI DUMMY: Protokol 20 seed sintetis x 30 episode evaluasi (reward asli HighwayEnv, PBRS nonaktif saat evaluasi).",
    )
    _save_fig(fig, out_path)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate evaluation visualization plots from synthetic dummy CSVs."
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Directory containing synthetic_eval_results.csv and synthetic_learning_curves.csv.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "plots",
        help="Output directory for generated PNG plots.",
    )
    args = parser.parse_args()

    data_dir: Path = args.data_dir.resolve()
    out_dir: Path = args.out_dir.resolve()
    eval_csv = data_dir / "synthetic_eval_results.csv"
    curve_csv = data_dir / "synthetic_learning_curves.csv"

    if not eval_csv.exists() or not curve_csv.exists():
        print(
            "[ERROR] File data sintetis tidak ditemukan.\n"
            f"  Dicari: {eval_csv} dan {curve_csv}\n"
            "  Jalankan terlebih dahulu:\n"
            "    .venv/bin/python demo/evaluation_visualization/generate_dummy_data.py"
        )
        return 1

    try:
        eval_df = pd.read_csv(eval_csv)
        curve_df = pd.read_csv(curve_csv)
        required_eval_cols = {
            "short_id",
            "algorithm",
            "reward_condition",
            "hpo_strategy",
            "seed",
            "mean_return_raw",
            "mean_speed_mps",
            "collision_rate",
            "offroad_rate",
            "success_rate",
            "survival_steps",
        }
        missing_cols = sorted(required_eval_cols - set(eval_df.columns))
        if missing_cols:
            raise ValueError(f"Kolom wajib hilang di {eval_csv.name}: {missing_cols}")

        _configure_style()
        out_dir.mkdir(parents=True, exist_ok=True)

        ret_sum = plot_mean_return(eval_df, out_dir / "01_mean_return_comparison.png")
        plot_collision_rate(eval_df, out_dir / "02_collision_rate_comparison.png")
        plot_mean_speed(eval_df, out_dir / "03_mean_speed_comparison.png")
        plot_learning_curves(curve_df, out_dir / "04_learning_curves.png")
        plot_factorial_comparison(eval_df, out_dir / "05_factorial_comparison.png")
        plot_cross_seed_variability(eval_df, out_dir / "06_cross_seed_variability.png")
        plot_bootstrap_ci_demo(eval_df, out_dir / "07_bootstrap_ci_demo.png")
        plot_overview_dashboard(eval_df, curve_df, out_dir / "00_overview_dashboard.png")

        # Save condition summary table (synthetic) for quick presenter reference
        summary_rows = []
        for sid in SHORT_ORDER:
            sub = eval_df[eval_df["short_id"] == sid]
            r_stats = summarize_condition_seeds(sub["mean_return_raw"].to_numpy(), seed=42, n_boot=5000)
            c_stats = summarize_condition_seeds(sub["collision_rate"].to_numpy(), seed=42, n_boot=5000)
            s_stats = summarize_condition_seeds(sub["mean_speed_mps"].to_numpy(), seed=42, n_boot=5000)
            l_stats = summarize_condition_seeds(sub["survival_steps"].to_numpy(), seed=42, n_boot=5000)
            summary_rows.append(
                {
                    "short_id": sid,
                    "experiment_id": sub["experiment_id"].iloc[0],
                    "n_seeds": int(r_stats["n"]),
                    "return_mean": round(r_stats["mean"], 3),
                    "return_sd": round(r_stats["sd"], 3),
                    "return_median": round(r_stats["median"], 3),
                    "return_iqr": round(r_stats["iqr"], 3),
                    "return_iqm": round(r_stats["iqm"], 3),
                    "return_iqm_ci95": f"[{r_stats['ci_low']:.2f}, {r_stats['ci_high']:.2f}]",
                    "collision_mean": round(c_stats["mean"], 3),
                    "offroad_mean": round(float(sub["offroad_rate"].mean()), 3),
                    "success_mean": round(float(sub["success_rate"].mean()), 3),
                    "speed_mean_mps": round(s_stats["mean"], 3),
                    "survival_steps_mean": round(l_stats["mean"], 3),
                    "data_label": DUMMY_BANNER,
                }
            )
        summary_path = data_dir / "synthetic_condition_summary.csv"
        pd.DataFrame(summary_rows).to_csv(summary_path, index=False)
        _ = ret_sum
    except Exception as exc:
        print(f"[ERROR] Gagal membuat visualisasi: {exc}")
        return 1

    print("=" * 72)
    print("VISUALISASI EVALUASI SINTETIS (DUMMY) SELESAI DIBUAT")
    print("=" * 72)
    print(f"Folder output grafik : {out_dir}")
    for png in sorted(out_dir.glob("*.png")):
        print(f"  - {png.name}")
    print(f"Ringkasan CSV dummy  : {data_dir / 'synthetic_condition_summary.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
