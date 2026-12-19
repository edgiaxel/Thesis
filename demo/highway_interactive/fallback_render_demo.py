"""Fallback non-interactive visual comparison for highway-v0 vs highway-fast-v0.

Digunakan apabila jendela grafis pygame (render_mode='human') tidak dapat dibuka
saat presentasi (misalnya koneksi SSH atau kendala driver layar). Merender frame
rgb_array offscreen dari kedua varian lingkungan dan membandingkan langkahnya.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import time

import gymnasium as gym
import highway_env  # noqa: F401
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def _capture_variant(env_id: str, seed: int, steps: int) -> tuple[np.ndarray, dict[str, object]]:
    env = gym.make(
        env_id,
        render_mode="rgb_array",
        config={"offscreen_rendering": True},
    )
    actions = [1, 3, 1, 0, 1]  # IDLE, FASTER, IDLE, LANE_LEFT, IDLE
    try:
        env.reset(seed=seed)
        frame = env.render()
        t0 = time.perf_counter()
        total_r = 0.0
        last_speed = 0.0
        for idx in range(steps):
            _, r, term, trunc, info = env.step(actions[idx % len(actions)])
            total_r += float(r)
            last_speed = float(info.get("speed", 0.0))
            frame = env.render()
            if term or trunc:
                break
        elapsed = time.perf_counter() - t0
        cfg = env.unwrapped.config
        meta = {
            "env_id": env_id,
            "lanes_count": cfg.get("lanes_count"),
            "vehicles_count": cfg.get("vehicles_count"),
            "simulation_frequency": cfg.get("simulation_frequency"),
            "duration": cfg.get("duration"),
            "ego_spacing": cfg.get("ego_spacing"),
            "steps_run": idx + 1,
            "elapsed_sec": elapsed,
            "total_reward": total_r,
            "last_speed": last_speed,
        }
        return frame, meta
    finally:
        env.close()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render fallback side-by-side comparison PNG for highway-v0 and highway-fast-v0."
    )
    parser.add_argument("--seed", type=int, default=42, help="Seed reset (default: 42).")
    parser.add_argument("--steps", type=int, default=5, help="Jumlah langkah simulasi (default: 5).")
    parser.add_argument(
        "--out-file",
        type=Path,
        default=Path(__file__).resolve().parent / "fallback_comparison.png",
        help="Path file gambar output.",
    )
    args = parser.parse_args()

    try:
        frame_v0, meta_v0 = _capture_variant("highway-v0", seed=args.seed, steps=args.steps)
        frame_fast, meta_fast = _capture_variant("highway-fast-v0", seed=args.seed, steps=args.steps)

        fig, axes = plt.subplots(2, 1, figsize=(10.5, 6.2))
        for ax, frame, meta in [
            (axes[0], frame_v0, meta_v0),
            (axes[1], frame_fast, meta_fast),
        ]:
            ax.imshow(frame)
            ax.axis("off")
            ax.set_title(
                f"{meta['env_id']} | lanes={meta['lanes_count']}, vehicles={meta['vehicles_count']}, "
                f"sim_freq={meta['simulation_frequency']} Hz, duration={meta['duration']} s | "
                f"speed={meta['last_speed']:.1f} m/s",
                fontsize=10.5,
                fontweight="bold",
            )

        fig.suptitle(
            "Fallback Visualisasi Lingkungan HighwayEnv (Offscreen RGB Capture)",
            fontsize=12.5,
            fontweight="bold",
        )
        fig.text(
            0.5,
            0.01,
            "Catatan: highway-fast-v0 dan highway-v0 bukan lingkungan identik; highway-fast-v0 dipilih karena ~10-11x lebih cepat pada Pilot P5.",
            ha="center",
            fontsize=8.8,
            style="italic",
            color="#444444",
        )
        fig.tight_layout(rect=[0, 0.03, 1, 0.94])
        args.out_file.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(args.out_file, dpi=160)
        plt.close(fig)
    except Exception as exc:
        print(f"[ERROR] Gagal membuat gambar fallback: {exc}")
        return 1

    print("=" * 72)
    print("FALLBACK VISUALISASI HIGHWAYENV SELESAI DIBUAT")
    print("=" * 72)
    print(f"Gambar tersimpan di: {args.out_file}")
    print(f"- highway-v0      : {meta_v0['steps_run']} langkah dalam {meta_v0['elapsed_sec']:.3f} dtk")
    print(f"- highway-fast-v0 : {meta_fast['steps_run']} langkah dalam {meta_fast['elapsed_sec']:.3f} dtk")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
