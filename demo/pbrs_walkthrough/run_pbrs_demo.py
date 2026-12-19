"""Standalone demonstration of the actual PBRSRewardWrapper and speed_headway_exp potential.

Menggunakan implementasi PBRS aktual repositori (src/rewards/pbrs.py dan
src/environments/factory.py) tanpa memodifikasi pipeline eksperimen.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Any

import gymnasium as gym
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

try:
    from src.environments.factory import EXPECTED_ACTIONS, make_env
    from src.rewards.pbrs import PBRSRewardWrapper
    from src.utils.config import load_environment_config, load_pbrs_config
except ImportError as exc:
    raise SystemExit(
        "[ERROR] Gagal mengimpor modul PBRS aktual proyek. "
        f"Jalankan skrip ini dari root repositori dengan .venv aktif. Detail: {exc}"
    )


class _TerminalTruncationFixtureEnv(gym.Env):
    """Fixture demonstrasi minimal (bukan eksperimen) untuk memicu terminated & truncated."""

    def __init__(self, lanes_count: int = 3) -> None:
        super().__init__()
        self.config = {"lanes_count": lanes_count}
        self.observation_space = gym.spaces.Box(low=-1.0, high=1.0, shape=(5, 5), dtype=np.float32)
        self.action_space = gym.spaces.Discrete(5)
        self._lanes_count = lanes_count
        self._states = [
            self._make_obs(v_mps=25.0, d_front_m=45.0),
            self._make_obs(v_mps=29.0, d_front_m=60.0),  # transisi normal (membaik)
            self._make_obs(v_mps=28.0, d_front_m=0.5),   # terminated=True (tabrakan)
            self._make_obs(v_mps=30.0, d_front_m=75.0),  # truncated=True (batas waktu)
        ]
        self._transitions = [
            (0.7500, False, False, {"crashed": False}),
            (0.0000, True, False, {"crashed": True}),
            (0.9500, False, True, {"crashed": False}),
        ]
        self._idx = 0

    def _make_obs(self, v_mps: float, d_front_m: float) -> np.ndarray:
        obs = np.zeros((5, 5), dtype=np.float32)
        obs[0, 0] = 1.0
        obs[0, 3] = v_mps / 80.0
        obs[1, 0] = 1.0
        obs[1, 1] = d_front_m / 200.0
        obs[1, 2] = 0.0  # kendaraan di lajur yang sama
        return obs

    def reset(
        self, *, seed: int | None = None, options: dict[str, Any] | None = None
    ) -> tuple[np.ndarray, dict[str, Any]]:
        super().reset(seed=seed)
        self._idx = 0
        return self._states[0].copy(), {"speed": float(self._states[0][0, 3]) * 80.0}

    def step(self, action: Any) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        if self._idx >= len(self._transitions):
            raise RuntimeError("Fixture steps exhausted; panggil reset() terlebih dahulu.")
        r_env, term, trunc, extra = self._transitions[self._idx]
        self._idx += 1
        obs_next = self._states[self._idx].copy()
        info = {"speed": float(obs_next[0, 3]) * 80.0, **extra}
        return obs_next, float(r_env), bool(term), bool(trunc), info


def _print_table_header() -> None:
    print(
        "| Step | Original Reward |   Phi(s) |  Phi(s') | Shaping Reward | Shaped Reward | "
        "v_ego (m/s) | d_front (m) | Status |"
    )
    print(
        "|-----:|----------------:|---------:|---------:|---------------:|--------------:|"
        "------------:|------------:|:-------|"
    )


def _format_row(step_idx: int, pbrs_info: dict[str, Any]) -> str:
    d_front = pbrs_info.get("d_front_m")
    d_str = f"{float(d_front):11.2f}" if d_front is not None else "   Clear(>200)"
    if pbrs_info["terminated"]:
        status = "terminated=True (Phi' dinolkan)"
    elif pbrs_info["truncated"]:
        status = "truncated=True (Phi' normal)"
    else:
        status = "normal"

    return (
        f"| {step_idx:4d} "
        f"| {pbrs_info['r_env']:15.4f} "
        f"| {pbrs_info['phi_prev']:8.4f} "
        f"| {pbrs_info['phi_next']:8.4f} "
        f"| {pbrs_info['f_shaping']:+14.4f} "
        f"| {pbrs_info['r_train']:13.4f} "
        f"| {pbrs_info['v_ego_mps']:11.2f} "
        f"| {d_str:>11s} "
        f"| {status} |"
    )


def run_live_highway_demo(gamma: float, seed: int, max_steps: int) -> None:
    """Run actual highway-fast-v0 wrapped by actual PBRSRewardWrapper."""
    env_cfg = load_environment_config(REPO_ROOT / "configs" / "environments" / "highway_fast_v0.yaml")
    pbrs_cfg = load_pbrs_config(
        REPO_ROOT / "configs" / "experiments" / "pbrs_speed_headway_exp.yaml",
        overrides={"enabled": True},
        algo_gamma=gamma,
    )

    print("=" * 105)
    print("BAGIAN 1: ROLLOUT AKTUAL PADA highway-fast-v0 DENGAN PBRSRewardWrapper AKTIF")
    print("=" * 105)
    print(
        f"Konfigurasi aktual: potential={pbrs_cfg.potential_name}, "
        f"v_target={pbrs_cfg.v_target_mps} m/s, sigma_v={pbrs_cfg.sigma_v_mps} m/s, "
        f"d0={pbrs_cfg.d0_m} m, w_speed={pbrs_cfg.w_speed}, w_headway={pbrs_cfg.w_headway}, "
        f"alpha={pbrs_cfg.alpha}, gamma_shaping={pbrs_cfg.gamma_shaping}"
    )
    print(f"Rumus: F(s, s') = gamma * Phi(s') - Phi(s)   |   R_shaped = R_original + F(s, s')\n")

    env = make_env(env_config=env_cfg, pbrs_config=pbrs_cfg, seed=seed)
    demo_actions = [3, 3, 1, 0, 1, 2, 1, 3]  # FASTER, FASTER, IDLE, LANE_LEFT, ...

    try:
        env.reset(seed=seed)
        _print_table_header()
        last_info: dict[str, Any] = {}
        for step_idx in range(1, max_steps + 1):
            action = demo_actions[(step_idx - 1) % len(demo_actions)]
            _, _, terminated, truncated, info = env.step(action)
            pbrs_info = info["pbrs"]
            last_info = info
            print(_format_row(step_idx, pbrs_info) + f"  [Aksi: {EXPECTED_ACTIONS[action]}]")
            if terminated or truncated:
                break

        if "pbrs_episode" in last_info:
            ep = last_info["pbrs_episode"]
            print(
                f"\nRingkasan episode: ep_r_env={ep['ep_r_env']:.4f}, "
                f"ep_f_shaping={ep['ep_f_shaping']:+.4f}, ep_r_train={ep['ep_r_train']:.4f}"
            )
        else:
            print(
                "\nCatatan: Episode belum selesai dalam "
                f"{max_steps} langkah; setiap langkah tetap memenuhi R_shaped = R_original + F."
            )
    finally:
        env.close()


def run_boundary_fixture_demo(gamma: float) -> None:
    """Demonstrate terminated=True vs truncated=True handling using actual PBRSRewardWrapper."""
    pbrs_cfg = load_pbrs_config(
        REPO_ROOT / "configs" / "experiments" / "pbrs_speed_headway_exp.yaml",
        overrides={"enabled": True},
        algo_gamma=gamma,
    )

    print("\n" + "=" * 105)
    print("BAGIAN 2: FIXTURE DEMONSTRASI TERMINAL vs TRUNCATION (MENGGUNAKAN PBRSRewardWrapper AKTUAL)")
    print("=" * 105)
    print(
        "Catatan: Bagian ini memakai lingkungan uji minimal (_TerminalTruncationFixtureEnv, "
        "BUKAN eksperimen baru) agar kondisi terminated=True dan truncated=True dapat "
        "ditampilkan berdampingan secara deterministik.\n"
    )

    # Case A: Normal transition -> terminated=True
    fixture_term = _TerminalTruncationFixtureEnv(lanes_count=3)
    wrapped_term = PBRSRewardWrapper(fixture_term, config=pbrs_cfg, lanes_count=3)
    wrapped_term.reset(seed=1)

    _print_table_header()
    _, _, _, _, info1 = wrapped_term.step(1)  # normal
    print(_format_row(1, info1["pbrs"]) + "  [Transisi normal]")
    _, _, _, _, info2 = wrapped_term.step(1)  # terminated=True
    print(_format_row(2, info2["pbrs"]) + "  [Tabrakan -> Phi(s') wajib 0.0]")

    # Case B: Separate episode ending with truncated=True (time limit, no crash)
    class _TruncOnlyFixture(_TerminalTruncationFixtureEnv):
        def __init__(self) -> None:
            super().__init__(lanes_count=3)
            self._states = [
                self._make_obs(v_mps=28.0, d_front_m=50.0),
                self._make_obs(v_mps=30.0, d_front_m=75.0),
            ]
            self._transitions = [(0.9500, False, True, {"crashed": False})]

    wrapped_trunc = PBRSRewardWrapper(_TruncOnlyFixture(), config=pbrs_cfg, lanes_count=3)
    wrapped_trunc.reset(seed=1)
    _, _, _, _, info3 = wrapped_trunc.step(1)
    print(_format_row(3, info3["pbrs"]) + "  [Batas waktu -> Phi(s') tetap dievaluasi]")

    print(
        "\nPenjelasan kunci:\n"
        "- Langkah 2 (terminated=True): Walaupun state tabrakan dihitung, wrapper memaksa "
        "Phi(s') = 0.0 sehingga F = -Phi(s) <= 0 (mencegah bonus shaping saat crash).\n"
        "- Langkah 3 (truncated=True): Episode dihentikan batas durasi tanpa tabrakan, "
        "sehingga Phi(s') tetap dievaluasi normal agar konsisten dengan value bootstrapping."
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Demonstrate the actual PBRSRewardWrapper step flow and terminal handling."
    )
    parser.add_argument("--gamma", type=float, default=0.95, help="Algorithm gamma (default: 0.95).")
    parser.add_argument("--seed", type=int, default=5013, help="Environment reset seed (default: 5013).")
    parser.add_argument("--steps", type=int, default=6, help="Number of live steps to display (default: 6).")
    args = parser.parse_args()

    try:
        run_live_highway_demo(gamma=args.gamma, seed=args.seed, max_steps=args.steps)
        run_boundary_fixture_demo(gamma=args.gamma)
    except Exception as exc:
        print(f"[ERROR] Demonstrasi PBRS gagal dijalankan: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
