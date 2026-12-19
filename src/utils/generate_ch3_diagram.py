"""Generate the three Chapter III diagrams and raw highway-fast-v0 capture."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import gymnasium as gym
import highway_env  # noqa: F401
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

from src.utils.config import REPO_ROOT, load_yaml


def _draw_arrow(
    ax: plt.Axes,
    points: list[tuple[float, float]],
    *,
    color: str = "#000000",
    lw: float = 1.5,
    label: str | None = None,
    label_pos: tuple[float, float] | None = None,
    label_size: float = 8.4,
) -> None:
    if len(points) > 2:
        xs = [p[0] for p in points[:-1]]
        ys = [p[1] for p in points[:-1]]
        ax.plot(xs, ys, color=color, linewidth=lw, zorder=2, solid_capstyle="butt")
        start, end = points[-2], points[-1]
    else:
        start, end = points[0], points[1]
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>,head_length=6.5,head_width=4.0",
        linewidth=lw,
        color=color,
        zorder=2,
        mutation_scale=1.0,
    )
    ax.add_patch(arrow)
    if label and label_pos is not None:
        ax.text(
            label_pos[0],
            label_pos[1],
            label,
            ha="center",
            va="center",
            fontsize=label_size,
            color="#000000",
            linespacing=1.25,
            family="DejaVu Sans",
            bbox={"boxstyle": "round,pad=0.20", "facecolor": "#FFFFFF", "edgecolor": "none"},
            zorder=5,
        )


def _draw_box(
    ax: plt.Axes,
    cx: float,
    cy: float,
    w: float,
    h: float,
    title: str,
    subtitle: str | None = None,
    *,
    title_size: float = 9.8,
    sub_size: float = 8.4,
) -> None:
    x0 = cx - w / 2.0
    y0 = cy - h / 2.0
    rect = FancyBboxPatch(
        (x0, y0),
        w,
        h,
        boxstyle="round,pad=0.0,rounding_size=0.10",
        linewidth=1.4,
        edgecolor="#000000",
        facecolor="#FFFFFF",
        zorder=2,
    )
    ax.add_patch(rect)
    if subtitle:
        ax.text(
            cx,
            cy + h * 0.21,
            title,
            ha="center",
            va="center",
            fontsize=title_size,
            fontweight="bold",
            color="#000000",
            family="DejaVu Sans",
            zorder=3,
        )
        ax.text(
            cx,
            cy - h * 0.16,
            subtitle,
            ha="center",
            va="center",
            fontsize=sub_size,
            color="#000000",
            linespacing=1.28,
            family="DejaVu Sans",
            zorder=3,
        )
    else:
        ax.text(
            cx,
            cy,
            title,
            ha="center",
            va="center",
            fontsize=title_size,
            fontweight="bold",
            color="#000000",
            family="DejaVu Sans",
            zorder=3,
        )


def generate_workflow_diagram(out_path: Path) -> Path:
    """Gambar 1: Chronological Chapter III experimental workflow diagram (P1-P6 + Main)."""
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    puml_path = out_path.with_suffix(".puml")
    if puml_path.exists():
        puml_path.unlink()

    fig, ax = plt.subplots(figsize=(10.5, 13.2), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0.0, 10.5)
    ax.set_ylim(0.0, 13.2)
    ax.axis("off")

    cx = 5.25

    def _draw_pill(y_center: float, text: str) -> None:
        w, h = 2.4, 0.44
        rect = FancyBboxPatch(
            (cx - w / 2.0, y_center - h / 2.0),
            w,
            h,
            boxstyle="round,pad=0.0,rounding_size=0.22",
            linewidth=1.5,
            edgecolor="#000000",
            facecolor="#FFFFFF",
            zorder=2,
        )
        ax.add_patch(rect)
        ax.text(
            cx,
            y_center,
            text,
            ha="center",
            va="center",
            fontsize=9.6,
            fontweight="bold",
            color="#000000",
            family="DejaVu Sans",
            zorder=3,
        )

    # Start pill
    _draw_pill(12.82, "Mulai")

    # Stage boxes (top to bottom)
    stages = [
        (
            11.92,
            0.76,
            "1. Persiapan dan Rancangan Faktorial 2 X 2 X 2",
            "Identifikasi masalah, studi literatur, analisis kesenjangan, dan matriks kondisi E01-E08",
        ),
        (
            10.74,
            0.82,
            "2. Pilot P1: Uji Baseline Awal",
            "Uji DQN & PPO bawaan SB3 vs kebijakan acak\nKeputusan: Setelan bawaan gagal belajar seimbang; lanjut ke kalibrasi manual (P2)",
        ),
        (
            9.54,
            0.82,
            "3. Pilot P2: Kalibrasi Hyperparameter Fixed",
            "Uji kandidat manual DQN (T1-T3) dan PPO (T1-T3)\nKeputusan: Pilih DQN T3 dan PPO T2 sebagai baseline tetap",
        ),
        (
            8.34,
            0.82,
            "4. Pilot P3: Implementasi dan Uji Wrapper PBRS",
            "Uji wrapper speed_headway_exp pada DQN & PPO tetap\nKeputusan: Sinyal shaping valid (2,93%-4,44% dari reward asli); kunci PBRS",
        ),
        (
            7.14,
            0.82,
            "5. Pilot P4: Validasi Pipeline Optuna (HPO)",
            "Uji 4 studi mini Optuna (5 trial x 12.000 langkah, seed 200)\nKeputusan: TPE, MedianPruner, dan objektif tanpa shaping valid; kunci aturan HPO",
        ),
        (
            5.94,
            0.82,
            "6. Pilot P5: Seleksi Lingkungan Simulasi",
            "Bandingkan highway-v0 vs highway-fast-v0 (kecepatan & lalu lintas)\nKeputusan: Pilih highway-fast-v0 (10,35x-11,16x lebih cepat)",
        ),
        (
            4.74,
            0.82,
            "7. Pilot P6: Validasi Konfigurasi dan Pipeline",
            "Uji integrasi mini 8 kondisi E01-E08 (4.000 langkah, seed 103)\nKeputusan: Alur terintegrasi dan konfigurasi utama dikunci",
        ),
    ]

    # Arrow from Mulai to Stage 1
    _draw_arrow(ax, [(cx, 12.60), (cx, 12.32)])

    for idx, (y_c, h_b, title, sub) in enumerate(stages):
        _draw_box(ax, cx, y_c, 9.5, h_b, title, sub, title_size=9.5, sub_size=8.1)
        if idx < len(stages) - 1:
            next_y, next_h = stages[idx + 1][0], stages[idx + 1][1]
            _draw_arrow(ax, [(cx, y_c - h_b / 2.0), (cx, next_y + next_h / 2.0 + 0.02)])

    # Split from Pilot P6 to 8a Fixed & 8b Optuna
    _draw_box(
        ax,
        2.70,
        3.44,
        4.40,
        0.88,
        "8a. Jalur Fixed (E01, E02, E05, E06)",
        "Muat setelan tetap DQN T3 & PPO T2\nhasil kalibrasi Pilot P2",
        title_size=9.2,
        sub_size=8.0,
    )
    _draw_box(
        ax,
        7.80,
        3.44,
        4.40,
        0.88,
        "8b. Jalur Optuna (E03, E04, E07, E08)",
        "4 studi independen (40 trial x 25.000 langkah)\npada seed 200; pilih setelan terbaik",
        title_size=9.2,
        sub_size=8.0,
    )
    _draw_arrow(ax, [(cx, 4.33), (cx, 4.10), (2.70, 4.10), (2.70, 3.90)])
    _draw_arrow(ax, [(cx, 4.33), (cx, 4.10), (7.80, 4.10), (7.80, 3.90)])

    # Stage 9: Main Experiment
    _draw_box(
        ax,
        cx,
        2.22,
        9.5,
        0.74,
        "9. Eksperimen Utama 8 Kondisi (E01-E08)",
        "Latih 20 random seed terpisah (1000-1019) x 100.000 langkah per kondisi (160 model)",
        title_size=9.5,
        sub_size=8.1,
    )
    _draw_arrow(ax, [(2.70, 3.00), (2.70, 2.80), (cx, 2.80), (cx, 2.61)])
    _draw_arrow(ax, [(7.80, 3.00), (7.80, 2.80), (cx, 2.80), (cx, 2.61)])

    # Stage 10: Final Evaluation & Analysis
    _draw_box(
        ax,
        cx,
        1.14,
        9.5,
        0.74,
        "10. Evaluasi Akhir Tanpa Shaping dan Analisis Perbandingan",
        "Evaluasi deterministik 30 episode (5000-5029), agregasi per seed, dan bootstrap CI 95%",
        title_size=9.5,
        sub_size=8.1,
    )
    _draw_arrow(ax, [(cx, 1.85), (cx, 1.53)])

    # End pill
    _draw_pill(0.26, "Selesai (Kesimpulan)")
    _draw_arrow(ax, [(cx, 0.77), (cx, 0.50)])

    fig.savefig(out_path, dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return out_path


def _capture_live_highway_frame() -> Any:
    """Run real highway-fast-v0 episode and capture an unannotated road frame."""
    cfg = load_yaml("configs/environments/highway_fast_v0.yaml")
    env_cfg = dict(cfg.get("config_overrides", {}))
    env_cfg.update(
        {
            "screen_width": 1200,
            "screen_height": 260,
            "scaling": 9.5,
            "centering_position": [0.32, 0.5],
            "offscreen_rendering": True,
        }
    )
    env = gym.make(cfg["env_id"], config=env_cfg, render_mode="rgb_array")

    pilot_model_path = (
        REPO_ROOT
        / "experiments"
        / "pilot"
        / "P3_DQN_PBRS_Candidate"
        / "seed_101"
        / "checkpoints"
        / "final"
        / "model.zip"
    )
    model = None
    if pilot_model_path.exists():
        from stable_baselines3 import DQN

        model = DQN.load(pilot_model_path, device="cpu")

    target_seed = 5013
    target_step = 13

    obs, _ = env.reset(seed=target_seed)
    frame = None
    for step in range(1, target_step + 1):
        if model is not None:
            action, _ = model.predict(obs, deterministic=True)
            act_int = int(action)
        else:
            act_int = 1
        obs, _, term, _, _ = env.step(act_int)
        if step == target_step and not term and not env.unwrapped.vehicle.crashed:
            if env.unwrapped.viewer is None:
                env.render()
            if env.unwrapped.viewer is not None:
                env.unwrapped.viewer.enabled = True
            frame = env.render()
            break
    env.close()
    if frame is None:
        raise RuntimeError("Failed to capture live highway-fast-v0 frame")
    return frame


def generate_highway_screenshot(out_path: Path) -> Path:
    """Gambar 3.2: Raw live highway-fast-v0 road screenshot with zero overlays."""
    frame = _capture_live_highway_frame()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(frame).save(out_path, dpi=(300, 300))
    return out_path


def generate_pbrs_architecture_diagram(out_path: Path) -> Path:
    """Gambar 3.3: Clean monochrome interaction diagram Agent <-> PBRS Wrapper <-> HighwayEnv."""
    fig, ax = plt.subplots(figsize=(13.6, 4.2), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0.0, 13.6)
    ax.set_ylim(0.2, 4.2)
    ax.axis("off")

    box_specs = [
        (0.30, 0.50, 2.35, 2.15, "Agen RL\n(DQN / PPO)"),
        (5.15, 0.50, 3.25, 2.15, "PBRS Wrapper\n(Aktif saat PBRS;\nbypass saat Original & Evaluasi)"),
        (10.95, 0.50, 2.35, 2.15, "HighwayEnv\n(highway-fast-v0)"),
    ]
    for x0, y0, w, h, label in box_specs:
        rect = FancyBboxPatch(
            (x0, y0),
            w,
            h,
            boxstyle="round,pad=0.0,rounding_size=0.08",
            linewidth=1.5,
            edgecolor="#000000",
            facecolor="#FFFFFF",
            zorder=2,
        )
        ax.add_patch(rect)
        lines = label.split("\n")
        if len(lines) == 2:
            ax.text(
                x0 + w / 2.0,
                y0 + h / 2.0 + 0.16,
                lines[0],
                ha="center",
                va="center",
                fontsize=10.0,
                fontweight="bold",
                color="#000000",
                family="DejaVu Sans",
                zorder=3,
            )
            ax.text(
                x0 + w / 2.0,
                y0 + h / 2.0 - 0.24,
                lines[1],
                ha="center",
                va="center",
                fontsize=9.0,
                color="#000000",
                family="DejaVu Sans",
                zorder=3,
            )
        else:
            ax.text(
                x0 + w / 2.0,
                y0 + h / 2.0 + 0.42,
                lines[0],
                ha="center",
                va="center",
                fontsize=10.0,
                fontweight="bold",
                color="#000000",
                family="DejaVu Sans",
                zorder=3,
            )
            ax.text(
                x0 + w / 2.0,
                y0 + h / 2.0 - 0.24,
                "\n".join(lines[1:]),
                ha="center",
                va="center",
                fontsize=8.3,
                color="#000000",
                linespacing=1.35,
                family="DejaVu Sans",
                zorder=3,
            )

    # Top loop: Agen RL -> HighwayEnv
    _draw_arrow(
        ax,
        [(1.475, 2.65), (1.475, 3.60), (12.125, 3.60), (12.125, 2.67)],
        label="Aksi (action)",
        label_pos=(6.80, 3.60),
        label_size=9.1,
    )

    # Right -> Center: HighwayEnv -> PBRS Wrapper
    _draw_arrow(
        ax,
        [(10.95, 1.55), (8.42, 1.55)],
        label="Observasi &\nreward asli (r_env)",
        label_pos=(9.675, 2.10),
        label_size=8.1,
    )

    # Center -> Left: PBRS Wrapper -> Agen RL
    _draw_arrow(
        ax,
        [(5.15, 1.55), (2.67, 1.55)],
        label="Observasi & reward latih\n(r_train = r_env + F,\natau r_env saat bypass)",
        label_pos=(3.90, 2.16),
        label_size=7.6,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return out_path


def generate_all_chapter3_figures(figures_dir: Path | None = None) -> list[Path]:
    """Generate the three Chapter III figures and return their file paths."""
    target_dir = figures_dir or (REPO_ROOT / "docs" / "figures")
    return [
        generate_workflow_diagram(target_dir / "ch3_experiment_workflow.png"),
        generate_highway_screenshot(target_dir / "ch3_highway_fast_env.png"),
        generate_pbrs_architecture_diagram(target_dir / "ch3_pbrs_architecture.png"),
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate Chapter III figures and screenshot PNGs.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=REPO_ROOT / "docs" / "figures",
        help="Output directory for generated Chapter III figures.",
    )
    args = parser.parse_args(argv)
    written = generate_all_chapter3_figures(args.out_dir)
    for path in written:
        print(f"Generated figure: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
