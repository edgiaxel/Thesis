"""Generate synthetic (dummy) evaluation data for thesis defense demonstration.

PERINGATAN METODOLOGIS:
Seluruh data yang dihasilkan skrip ini adalah DATA SINTETIS ILUSTRATIF (DUMMY)
untuk keperluan demonstrasi visualisasi dan alur analisis sidang. Data ini BUKAN
hasil eksperimen utama yang sebenarnya dan TIDAK disimpan ke direktori results/.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

DATA_LABEL = "DATA SINTETIS ILUSTRATIF (DUMMY) - BUKAN HASIL EKSPERIMEN AKTUAL"
EVAL_TIMESTEPS = (10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000, 100000)
MAX_EPISODE_STEPS = 30  # highway-fast-v0: duration=30 s, policy_frequency=1 Hz
N_EVAL_EPISODES = 30  # Protokol evaluasi akhir: 30 episode per model terlatih


@dataclass(frozen=True)
class ConditionProfile:
    """Illustrative synthetic generator profile for one factorial cell."""

    experiment_id: str
    short_id: str
    algorithm: str
    reward_condition: str
    hpo_strategy: str
    return_mean: float
    return_sd: float
    speed_mean_mps: float
    speed_sd_mps: float
    collision_mean: float
    collision_sd: float
    early_return: float
    curve_rate: float


CONDITION_PROFILES: tuple[ConditionProfile, ...] = (
    ConditionProfile(
        experiment_id="E01_DQN_Original_Fixed",
        short_id="E01",
        algorithm="DQN",
        reward_condition="Original",
        hpo_strategy="Fixed",
        return_mean=20.4,
        return_sd=2.5,
        speed_mean_mps=25.9,
        speed_sd_mps=1.4,
        collision_mean=0.23,
        collision_sd=0.09,
        early_return=10.5,
        curve_rate=3.2e-5,
    ),
    ConditionProfile(
        experiment_id="E02_DQN_PBRS_Fixed",
        short_id="E02",
        algorithm="DQN",
        reward_condition="PBRS",
        hpo_strategy="Fixed",
        return_mean=22.1,
        return_sd=2.2,
        speed_mean_mps=27.2,
        speed_sd_mps=1.2,
        collision_mean=0.17,
        collision_sd=0.08,
        early_return=11.4,
        curve_rate=3.8e-5,
    ),
    ConditionProfile(
        experiment_id="E03_DQN_Original_Optuna",
        short_id="E03",
        algorithm="DQN",
        reward_condition="Original",
        hpo_strategy="Optuna",
        return_mean=23.1,
        return_sd=2.1,
        speed_mean_mps=26.9,
        speed_sd_mps=1.1,
        collision_mean=0.14,
        collision_sd=0.07,
        early_return=11.8,
        curve_rate=4.1e-5,
    ),
    ConditionProfile(
        experiment_id="E04_DQN_PBRS_Optuna",
        short_id="E04",
        algorithm="DQN",
        reward_condition="PBRS",
        hpo_strategy="Optuna",
        return_mean=23.7,
        return_sd=2.3,
        speed_mean_mps=27.8,
        speed_sd_mps=1.1,
        collision_mean=0.13,
        collision_sd=0.07,
        early_return=12.4,
        curve_rate=4.3e-5,
    ),
    ConditionProfile(
        experiment_id="E05_PPO_Original_Fixed",
        short_id="E05",
        algorithm="PPO",
        reward_condition="Original",
        hpo_strategy="Fixed",
        return_mean=21.6,
        return_sd=1.6,
        speed_mean_mps=22.9,
        speed_sd_mps=1.3,
        collision_mean=0.07,
        collision_sd=0.05,
        early_return=17.5,
        curve_rate=4.6e-5,
    ),
    ConditionProfile(
        experiment_id="E06_PPO_PBRS_Fixed",
        short_id="E06",
        algorithm="PPO",
        reward_condition="PBRS",
        hpo_strategy="Fixed",
        return_mean=22.9,
        return_sd=1.8,
        speed_mean_mps=25.4,
        speed_sd_mps=1.2,
        collision_mean=0.10,
        collision_sd=0.06,
        early_return=17.8,
        curve_rate=4.4e-5,
    ),
    ConditionProfile(
        experiment_id="E07_PPO_Original_Optuna",
        short_id="E07",
        algorithm="PPO",
        reward_condition="Original",
        hpo_strategy="Optuna",
        return_mean=23.5,
        return_sd=1.7,
        speed_mean_mps=25.9,
        speed_sd_mps=1.1,
        collision_mean=0.08,
        collision_sd=0.05,
        early_return=18.2,
        curve_rate=4.9e-5,
    ),
    ConditionProfile(
        experiment_id="E08_PPO_PBRS_Optuna",
        short_id="E08",
        algorithm="PPO",
        reward_condition="PBRS",
        hpo_strategy="Optuna",
        return_mean=24.0,
        return_sd=1.9,
        speed_mean_mps=26.8,
        speed_sd_mps=1.1,
        collision_mean=0.09,
        collision_sd=0.06,
        early_return=18.4,
        curve_rate=5.0e-5,
    ),
)


def _get_main_seeds(n_seeds: int) -> list[int]:
    try:
        from src.utils.seeding import SEED_PARTITIONS

        base_seeds = list(SEED_PARTITIONS["main_test_target_n20"])
        if n_seeds <= len(base_seeds):
            return base_seeds[:n_seeds]
    except Exception:
        pass
    return [1000 + i for i in range(n_seeds)]


def generate_synthetic_datasets(
    n_seeds: int = 20,
    rng_seed: int = 20261210,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate coherent synthetic per-seed final eval and learning-curve DataFrames."""
    if n_seeds < 5:
        raise ValueError(f"n_seeds minimal 5 untuk demonstrasi variabilitas, didapat {n_seeds}")

    rng = np.random.default_rng(rng_seed)
    train_seeds = _get_main_seeds(n_seeds)

    eval_rows: list[dict[str, object]] = []
    curve_rows: list[dict[str, object]] = []

    for profile in CONDITION_PROFILES:
        for train_seed in train_seeds:
            # Sample correlated latent seed performance factor so high-collision seeds
            # naturally have shorter survival steps and lower raw return.
            seed_quality = float(rng.normal(0.0, 1.0))

            raw_col = profile.collision_mean - 0.55 * profile.collision_sd * seed_quality + rng.normal(
                0.0, 0.75 * profile.collision_sd
            )
            n_collisions = int(np.clip(np.round(raw_col * N_EVAL_EPISODES), 0, N_EVAL_EPISODES))
            collision_rate = n_collisions / float(N_EVAL_EPISODES)

            # In highway-fast-v0 (offroad_terminal=False), terminal offroad is 0.0.
            n_offroad = 0
            offroad_rate = n_offroad / float(N_EVAL_EPISODES)
            n_success = N_EVAL_EPISODES - n_collisions - n_offroad
            success_rate = n_success / float(N_EVAL_EPISODES)

            mean_crash_step = float(np.clip(rng.normal(13.5, 2.2), 6.0, 24.0))
            survival_steps = (
                n_success * float(MAX_EPISODE_STEPS) + n_collisions * mean_crash_step
            ) / float(N_EVAL_EPISODES)
            survival_steps = float(np.clip(survival_steps, 5.0, float(MAX_EPISODE_STEPS)))

            speed_mps = float(
                np.clip(
                    profile.speed_mean_mps + rng.normal(0.0, profile.speed_sd_mps),
                    19.5,
                    31.5,
                )
            )

            # Raw return follows HighwayEnv monotonic relationship with survival and speed.
            base_ret = (
                profile.return_mean
                + 0.72 * profile.return_sd * seed_quality
                + rng.normal(0.0, 0.55 * profile.return_sd)
            )
            collision_adj = -14.0 * (collision_rate - profile.collision_mean)
            speed_adj = 0.25 * (speed_mps - profile.speed_mean_mps)
            final_return = float(np.clip(base_ret + collision_adj + speed_adj, 8.0, 29.5))

            eval_rows.append(
                {
                    "experiment_id": profile.experiment_id,
                    "short_id": profile.short_id,
                    "algorithm": profile.algorithm,
                    "reward_condition": profile.reward_condition,
                    "hpo_strategy": profile.hpo_strategy,
                    "seed": int(train_seed),
                    "n_eval_episodes": N_EVAL_EPISODES,
                    "mean_return_raw": round(final_return, 4),
                    "mean_speed_mps": round(speed_mps, 4),
                    "collision_rate": round(collision_rate, 4),
                    "offroad_rate": round(offroad_rate, 4),
                    "success_rate": round(success_rate, 4),
                    "survival_steps": round(survival_steps, 4),
                    "is_dummy": True,
                    "data_label": DATA_LABEL,
                }
            )

            # Learning curve converging from early_return toward final_return over 10k..100k.
            early_seed = float(
                np.clip(profile.early_return + rng.normal(0.0, 1.4), 4.5, final_return - 0.5)
            )
            t_max = float(EVAL_TIMESTEPS[-1])
            denom = 1.0 - np.exp(-profile.curve_rate * (t_max - 10000.0))

            for step in EVAL_TIMESTEPS:
                if step == int(t_max):
                    step_ret = final_return
                    step_col = collision_rate
                    step_speed = speed_mps
                else:
                    progress = (
                        1.0 - np.exp(-profile.curve_rate * (float(step) - 10000.0))
                    ) / max(denom, 1e-9)
                    noise_scale = 1.35 * (1.0 - 0.6 * progress)
                    step_ret = float(
                        np.clip(
                            early_seed + (final_return - early_seed) * progress + rng.normal(0.0, noise_scale),
                            4.0,
                            29.5,
                        )
                    )
                    early_col = min(0.85, collision_rate + 0.42)
                    step_col = float(
                        np.clip(
                            early_col + (collision_rate - early_col) * progress + rng.normal(0.0, 0.06),
                            0.0,
                            1.0,
                        )
                    )
                    early_spd = max(20.0, speed_mps - 2.2)
                    step_speed = float(
                        np.clip(
                            early_spd + (speed_mps - early_spd) * progress + rng.normal(0.0, 0.6),
                            18.5,
                            31.5,
                        )
                    )

                curve_rows.append(
                    {
                        "experiment_id": profile.experiment_id,
                        "short_id": profile.short_id,
                        "algorithm": profile.algorithm,
                        "reward_condition": profile.reward_condition,
                        "hpo_strategy": profile.hpo_strategy,
                        "seed": int(train_seed),
                        "eval_step": int(step),
                        "mean_return_raw": round(step_ret, 4),
                        "collision_rate": round(step_col, 4),
                        "mean_speed_mps": round(step_speed, 4),
                        "is_dummy": True,
                        "data_label": DATA_LABEL,
                    }
                )

    return pd.DataFrame(eval_rows), pd.DataFrame(curve_rows)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate synthetic dummy datasets for thesis evaluation visualization."
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Output directory for synthetic CSV files (default: demo/evaluation_visualization/).",
    )
    parser.add_argument(
        "--n-seeds",
        type=int,
        default=20,
        help="Number of synthetic training seeds per condition (default: 20).",
    )
    parser.add_argument(
        "--rng-seed",
        type=int,
        default=20261210,
        help="Random seed for synthetic data generator (default: 20261210).",
    )
    args = parser.parse_args()

    out_dir: Path = args.out_dir.resolve()
    if "results" in out_dir.parts or "experiments" in out_dir.parts:
        print(
            "[ERROR] Dilarang menulis data dummy ke dalam folder results/ atau experiments/. "
            "Gunakan demo/evaluation_visualization/."
        )
        return 1

    try:
        eval_df, curve_df = generate_synthetic_datasets(n_seeds=args.n_seeds, rng_seed=args.rng_seed)
        out_dir.mkdir(parents=True, exist_ok=True)
        eval_path = out_dir / "synthetic_eval_results.csv"
        curve_path = out_dir / "synthetic_learning_curves.csv"
        eval_df.to_csv(eval_path, index=False)
        curve_df.to_csv(curve_path, index=False)
    except Exception as exc:
        print(f"[ERROR] Gagal membuat dataset sintetis: {exc}")
        return 1

    print("=" * 72)
    print("PERINGATAN: DATA SINTETIS ILUSTRATIF (DUMMY) BERHASIL DIBUAT")
    print("Data ini BUKAN hasil eksperimen aktual skripsi.")
    print("=" * 72)
    print(f"- File evaluasi per-seed : {eval_path} ({len(eval_df)} baris, {args.n_seeds} seed x 8 kondisi)")
    print(f"- File kurva belajar     : {curve_path} ({len(curve_df)} baris)")
    summary = (
        eval_df.groupby(["short_id", "algorithm", "reward_condition", "hpo_strategy"], sort=True)
        .agg(
            mean_return=("mean_return_raw", "mean"),
            sd_return=("mean_return_raw", "std"),
            collision=("collision_rate", "mean"),
            speed_mps=("mean_speed_mps", "mean"),
            survival=("survival_steps", "mean"),
        )
        .reset_index()
    )
    print("\nRingkasan Ilustratif (Dummy):")
    print(summary.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
