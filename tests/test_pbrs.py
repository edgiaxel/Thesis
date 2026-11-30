"""Stage 3.5 verification and unit tests for stationary episodic PBRS."""

from __future__ import annotations

import copy
import math
from typing import Any

import gymnasium as gym
import numpy as np
import pytest
from highway_env.envs.highway_env import HighwayEnv

from src.environments.factory import make_env, make_eval_env
from src.rewards.pbrs import PBRSRewardWrapper, compute_speed_headway_exp_potential
from src.utils.config import (
    REPO_ROOT,
    PBRSConfig,
    load_environment_config,
    validate_pbrs_config,
)

FAST_ENV_PATH = REPO_ROOT / "configs" / "environments" / "highway_fast_v0.yaml"

REQUIRED_PBRS_STEP_KEYS = {
    "enabled",
    "r_env",
    "phi_prev",
    "phi_next",
    "f_shaping",
    "r_train",
    "gamma_shaping",
    "terminated",
    "truncated",
    "d_front_m",
    "v_ego_mps",
}

REQUIRED_PBRS_EPISODE_KEYS = {
    "ep_r_env",
    "ep_f_shaping",
    "ep_r_train",
    "ep_steps",
}


class _MockKinematicsEnv(gym.Env):
    """Deterministic Gymnasium env emitting pre-scripted (5, 5) float32 transitions."""

    def __init__(
        self,
        observations: list[np.ndarray],
        transitions: list[tuple[float, bool, bool, dict[str, Any]]],
        lanes_count: int = 4,
    ) -> None:
        super().__init__()
        self.observations = observations
        self.transitions = transitions
        self.config = {"lanes_count": lanes_count}
        self.observation_space = gym.spaces.Box(
            low=-1.0, high=1.0, shape=(5, 5), dtype=np.float32
        )
        self.action_space = gym.spaces.Discrete(5)
        self._step_idx = 0

    def reset(
        self, *, seed: int | None = None, options: dict[str, Any] | None = None
    ) -> tuple[np.ndarray, dict[str, Any]]:
        super().reset(seed=seed)
        self._step_idx = 0
        return self.observations[0].copy(), {"speed": float(self.observations[0][0, 3]) * 80.0}

    def step(self, action: Any) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        r_env, terminated, truncated, extra_info = self.transitions[self._step_idx]
        self._step_idx += 1
        obs_next = self.observations[self._step_idx].copy()
        info = {"speed": float(obs_next[0, 3]) * 80.0, **extra_info}
        return obs_next, float(r_env), bool(terminated), bool(truncated), info


def _obs(
    vx_mps: float = 25.0,
    vy_mps: float = 0.0,
    neighbors: list[tuple[float, float, float]] | None = None,
    lanes_count: int = 4,
) -> np.ndarray:
    arr = np.zeros((5, 5), dtype=np.float32)
    arr[0, 0] = 1.0
    arr[0, 3] = vx_mps / 80.0
    arr[0, 4] = vy_mps / 80.0
    y_scale = 4.0 * float(lanes_count)
    for idx, (presence, dx_m, dy_m) in enumerate(neighbors or [], start=1):
        arr[idx, 0] = presence
        arr[idx, 1] = dx_m / 200.0
        arr[idx, 2] = dy_m / y_scale
    return arr


def _has_pbrs_wrapper(env: gym.Env) -> bool:
    cur: Any = env
    while cur is not None:
        if isinstance(cur, PBRSRewardWrapper):
            return True
        cur = getattr(cur, "env", None)
    return False


@pytest.mark.parametrize("lanes_count", [3, 4])
def test_potential_closed_form_and_shaping_equation(lanes_count: int) -> None:
    """Verify exact closed-form potential and F = gamma * Phi(s') - Phi(s) on synthetic states."""
    cfg = PBRSConfig(enabled=True, gamma_shaping=0.95)
    s0 = _obs(vx_mps=25.0, neighbors=[(1.0, 30.0, 1.0)], lanes_count=lanes_count)
    s1 = _obs(vx_mps=30.0, neighbors=[(1.0, 60.0, 0.0)], lanes_count=lanes_count)

    phi0, v0, d0 = compute_speed_headway_exp_potential(s0, lanes_count=lanes_count, config=cfg)
    expected_phi0 = 0.5 * (
        0.5 * math.exp(-((25.0 - 30.0) ** 2) / (2.0 * 25.0))
        + 0.5 * (1.0 - math.exp(-30.0 / 30.0))
    )
    assert v0 == pytest.approx(25.0, abs=1e-4)
    assert d0 == pytest.approx(30.0, abs=1e-4)
    assert phi0 == pytest.approx(expected_phi0, abs=1e-5)

    phi1, v1, d1 = compute_speed_headway_exp_potential(s1, lanes_count=lanes_count, config=cfg)
    expected_phi1 = 0.5 * (0.5 * 1.0 + 0.5 * (1.0 - math.exp(-60.0 / 30.0)))
    assert v1 == pytest.approx(30.0, abs=1e-4)
    assert d1 == pytest.approx(60.0, abs=1e-4)
    assert phi1 == pytest.approx(expected_phi1, abs=1e-5)

    mock_env = _MockKinematicsEnv(
        observations=[s0, s1],
        transitions=[(0.75, False, False, {"crashed": False})],
        lanes_count=lanes_count,
    )
    wrapped = PBRSRewardWrapper(mock_env, config=cfg, lanes_count=lanes_count)
    wrapped.reset(seed=1)
    _, r_train, term, trunc, info = wrapped.step(1)

    expected_f = 0.95 * phi1 - phi0
    assert not term and not trunc
    assert info["pbrs"]["r_env"] == pytest.approx(0.75)
    assert info["pbrs"]["phi_prev"] == pytest.approx(phi0)
    assert info["pbrs"]["phi_next"] == pytest.approx(phi1)
    assert info["pbrs"]["f_shaping"] == pytest.approx(expected_f)
    assert r_train == pytest.approx(0.75 + expected_f)


def test_clear_lane_and_lane_filtering() -> None:
    """Verify clear-lane fallback and filtering of absent, behind, or off-lane cars."""
    cfg = PBRSConfig(enabled=True, gamma_shaping=0.99)
    # Row 1: absent (presence=0.4); Row 2: behind (dx=-10); Row 3: adjacent lane (dy=2.1m);
    # Row 4: absent edge (presence=0.5). All excluded -> clear-lane fallback.
    obs_clear = _obs(
        vx_mps=30.0,
        neighbors=[(0.4, 5.0, 0.0), (1.0, -10.0, 0.0), (1.0, 12.0, 2.1), (0.5, 4.0, 0.0)],
        lanes_count=3,
    )
    phi, _, d_front = compute_speed_headway_exp_potential(obs_clear, lanes_count=3, config=cfg)
    assert d_front is None
    assert phi == pytest.approx(0.5 * (0.5 * 1.0 + 0.5 * 1.0), abs=1e-5)

    # Multiple valid ahead same-lane vehicles select the nearest positive gap.
    obs_multi = _obs(
        vx_mps=30.0,
        neighbors=[(1.0, 50.0, 0.5), (1.0, 15.0, -1.5), (1.0, 5.0, 2.5)],
        lanes_count=3,
    )
    _, _, d_multi = compute_speed_headway_exp_potential(obs_multi, lanes_count=3, config=cfg)
    assert d_multi == pytest.approx(15.0, abs=1e-4)


def test_gamma_parity_and_missing_gamma_rejection() -> None:
    """Verify gamma_shaping parity enforcement and pre-reset guard."""
    locked = validate_pbrs_config(PBRSConfig(enabled=True, gamma_shaping=None), algo_gamma=0.97)
    assert locked.gamma_shaping == pytest.approx(0.97)

    with pytest.raises(ValueError, match="must equal algorithm gamma"):
        validate_pbrs_config(PBRSConfig(enabled=True, gamma_shaping=0.99), algo_gamma=0.95)

    mock_env = _MockKinematicsEnv(
        observations=[_obs(), _obs()],
        transitions=[(0.5, False, False, {})],
    )
    with pytest.raises(ValueError, match="gamma_shaping"):
        PBRSRewardWrapper(mock_env, config=PBRSConfig(enabled=True, gamma_shaping=None))

    wrapped = PBRSRewardWrapper(mock_env, config=PBRSConfig(enabled=True, gamma_shaping=0.99))
    with pytest.raises(RuntimeError, match="reset\\(\\)"):
        wrapped.step(1)


def test_terminal_vs_truncated_and_telescoping_sums() -> None:
    """Verify terminated Phi=0 vs truncated continuation and exact telescoping identities."""
    gamma = 0.9
    cfg = PBRSConfig(enabled=True, gamma_shaping=gamma)
    s0 = _obs(vx_mps=25.0, neighbors=[(1.0, 40.0, 0.0)])
    s1 = _obs(vx_mps=28.0, neighbors=[(1.0, 25.0, 0.0)])
    s2 = _obs(vx_mps=20.0, neighbors=[(1.0, 5.0, 0.0)])

    phi0, _, _ = compute_speed_headway_exp_potential(s0, lanes_count=4, config=cfg)
    phi2, _, _ = compute_speed_headway_exp_potential(s2, lanes_count=4, config=cfg)

    # 1) Terminated failure: Phi(s_T) = 0, F_last = -phi_prev <= 0, telescoping = -Phi(s_0).
    env_term = PBRSRewardWrapper(
        _MockKinematicsEnv(
            observations=[s0, s1, s2],
            transitions=[(0.5, False, False, {}), (0.0, True, False, {"crashed": True})],
        ),
        config=cfg,
    )
    env_term.reset(seed=0)
    _, _, _, _, info_1 = env_term.step(1)
    _, _, term_2, trunc_2, info_2 = env_term.step(1)
    assert term_2 and not trunc_2
    assert info_2["pbrs"]["phi_next"] == 0.0
    assert info_2["pbrs"]["f_shaping"] == pytest.approx(-info_2["pbrs"]["phi_prev"])
    assert info_2["pbrs"]["f_shaping"] <= 0.0
    telescoping_term = info_1["pbrs"]["f_shaping"] + gamma * info_2["pbrs"]["f_shaping"]
    assert telescoping_term == pytest.approx(-phi0, abs=1e-7)

    # 2) Time-limit truncation: Phi(s_T) preserved, telescoping = gamma^T Phi(s_T) - Phi(s_0).
    env_trunc = PBRSRewardWrapper(
        _MockKinematicsEnv(
            observations=[s0, s1, s2],
            transitions=[(0.5, False, False, {}), (0.6, False, True, {"crashed": False})],
        ),
        config=cfg,
    )
    env_trunc.reset(seed=0)
    _, _, _, _, info_t1 = env_trunc.step(1)
    _, _, term_t2, trunc_t2, info_t2 = env_trunc.step(1)
    assert not term_t2 and trunc_t2
    assert info_t2["pbrs"]["phi_next"] == pytest.approx(phi2)
    telescoping_trunc = info_t1["pbrs"]["f_shaping"] + gamma * info_t2["pbrs"]["f_shaping"]
    assert telescoping_trunc == pytest.approx((gamma**2) * phi2 - phi0, abs=1e-7)

    # 3) Combined terminated and truncated treats state as terminal (Phi = 0).
    env_both = PBRSRewardWrapper(
        _MockKinematicsEnv(
            observations=[s0, s2],
            transitions=[(0.0, True, True, {"crashed": True})],
        ),
        config=cfg,
    )
    env_both.reset(seed=0)
    _, _, _, _, info_b = env_both.step(1)
    assert info_b["pbrs"]["phi_next"] == 0.0

    # 4) Live highway-fast-v0 telescoping check for both collision termination and truncation.
    fast_cfg = load_environment_config(FAST_ENV_PATH)
    live_pbrs = PBRSConfig(enabled=True, gamma_shaping=0.99)
    raw_env = make_env(fast_cfg, pbrs_config=live_pbrs, seed=7)
    try:
        # Horizon truncation run (action=4 SLOWER).
        obs0, _ = raw_env.reset(seed=7)
        phi_init, _, _ = compute_speed_headway_exp_potential(obs0, lanes_count=3, config=live_pbrs)
        disc_f_sum = 0.0
        t_step = 0
        last_phi_next = 0.0
        while True:
            _, _, term, trunc, info = raw_env.step(4)
            disc_f_sum += (0.99**t_step) * float(info["pbrs"]["f_shaping"])
            last_phi_next = float(info["pbrs"]["phi_next"])
            t_step += 1
            if term or trunc:
                assert trunc and not term
                break
        assert disc_f_sum == pytest.approx((0.99**t_step) * last_phi_next - phi_init, abs=1e-8)

        # Collision termination run (action=3 FASTER).
        saw_crash = False
        for seed in range(11):
            obs0, _ = raw_env.reset(seed=seed)
            phi_init, _, _ = compute_speed_headway_exp_potential(
                obs0, lanes_count=3, config=live_pbrs
            )
            disc_f_sum = 0.0
            t_step = 0
            while True:
                _, _, term, trunc, info = raw_env.step(3)
                disc_f_sum += (0.99**t_step) * float(info["pbrs"]["f_shaping"])
                t_step += 1
                if term:
                    assert info["pbrs"]["phi_next"] == 0.0
                    assert disc_f_sum == pytest.approx(-phi_init, abs=1e-8)
                    saw_crash = True
                    break
                if trunc:
                    break
            if saw_crash:
                break
        assert saw_crash is True
    finally:
        raw_env.close()


def test_disabled_and_zero_potential_equal_original_reward() -> None:
    """Verify disabled PBRS and zero-alpha potential yield F=0 and r_train == r_env."""
    s0 = _obs(vx_mps=25.0)
    s1 = _obs(vx_mps=30.0)
    s2 = _obs(vx_mps=20.0)

    for cfg in (
        PBRSConfig(enabled=False, gamma_shaping=None),
        PBRSConfig(enabled=True, alpha=0.0, bias=0.0, gamma_shaping=0.99),
    ):
        wrapped = PBRSRewardWrapper(
            _MockKinematicsEnv(
                observations=[s0, s1, s2],
                transitions=[(0.4, False, False, {}), (0.8, False, True, {})],
            ),
            config=cfg,
        )
        wrapped.reset(seed=1)
        _, r1, _, _, i1 = wrapped.step(1)
        _, r2, _, _, i2 = wrapped.step(1)
        assert r1 == pytest.approx(0.4)
        assert r2 == pytest.approx(0.8)
        assert i1["pbrs"]["f_shaping"] == 0.0
        assert i2["pbrs"]["f_shaping"] == 0.0
        assert i2["pbrs_episode"]["ep_f_shaping"] == 0.0
        assert i2["pbrs_episode"]["ep_r_train"] == pytest.approx(i2["pbrs_episode"]["ep_r_env"])


def test_numerical_stability_bounds_and_nonfinite_rejection() -> None:
    """Verify analytical bounds across extreme normalized observations and NaN/Inf rejection."""
    alpha = 0.5
    gamma = 0.99
    cfg = PBRSConfig(enabled=True, alpha=alpha, bias=0.0, gamma_shaping=gamma)
    rng = np.random.default_rng(42)

    extremes = [
        np.full((5, 5), -1.0, dtype=np.float32),
        np.full((5, 5), 1.0, dtype=np.float32),
        np.zeros((5, 5), dtype=np.float32),
    ]
    extremes.extend(rng.uniform(-1.0, 1.0, size=(5, 5)).astype(np.float32) for _ in range(50))

    phis: list[float] = []
    for obs in extremes:
        phi, v_ego, _ = compute_speed_headway_exp_potential(obs, lanes_count=3, config=cfg)
        assert math.isfinite(phi) and math.isfinite(v_ego)
        assert 0.0 <= phi <= alpha + 1e-12
        phis.append(phi)

    for prev_phi, next_phi in zip(phis[:-1], phis[1:]):
        f_val = gamma * next_phi - prev_phi
        assert math.isfinite(f_val)
        assert -alpha - 1e-12 <= f_val <= gamma * alpha + 1e-12

    bad_nan = _obs()
    bad_nan[0, 3] = np.nan
    with pytest.raises(ValueError, match="non-finite"):
        compute_speed_headway_exp_potential(bad_nan, lanes_count=4, config=cfg)

    bad_inf = _obs()
    bad_inf[1, 1] = np.inf
    with pytest.raises(ValueError, match="non-finite"):
        compute_speed_headway_exp_potential(bad_inf, lanes_count=4, config=cfg)


def test_wrapper_preserves_obs_actions_dynamics_and_original_reward() -> None:
    """Verify PBRS wrapper never alters observations, actions, dynamics, or raw R_env."""
    env_cfg = load_environment_config(FAST_ENV_PATH)
    pbrs_cfg = PBRSConfig(enabled=True, gamma_shaping=0.99)
    raw_reward_fn = HighwayEnv._reward
    raw_rewards_fn = HighwayEnv._rewards

    env_raw = make_env(env_cfg, pbrs_config=None, seed=42)
    env_pbrs = make_env(env_cfg, pbrs_config=pbrs_cfg, seed=42)
    try:
        obs_raw, _ = env_raw.reset(seed=42)
        obs_pbrs, _ = env_pbrs.reset(seed=42)
        assert np.array_equal(obs_raw, obs_pbrs)
        assert env_raw.action_space == env_pbrs.action_space
        assert env_raw.observation_space == env_pbrs.observation_space

        for step_idx in range(20):
            action = step_idx % 5
            nr, rr, tr, trr, ir = env_raw.step(action)
            np_, rp, tp, trp, ip = env_pbrs.step(action)

            assert np.array_equal(nr, np_)
            assert tr == tp
            assert trr == trp
            assert ir["speed"] == ip["speed"]
            assert ir["crashed"] == ip["crashed"]
            assert ir["rewards"] == ip["rewards"]
            assert ip["pbrs"]["r_env"] == pytest.approx(float(rr))
            assert rp == pytest.approx(float(rr) + float(ip["pbrs"]["f_shaping"]))

            if tr or trr:
                assert REQUIRED_PBRS_EPISODE_KEYS.issubset(ip["pbrs_episode"].keys())
                env_raw.reset(seed=100 + step_idx)
                env_pbrs.reset(seed=100 + step_idx)
    finally:
        env_raw.close()
        env_pbrs.close()

    assert HighwayEnv._reward is raw_reward_fn
    assert HighwayEnv._rewards is raw_rewards_fn


def test_original_condition_unwrapped_and_pbrs_info_schema() -> None:
    """Verify Original condition uses unmodified env path and PBRS exposes full info schema."""
    env_cfg = load_environment_config(FAST_ENV_PATH)
    env_none = make_env(env_cfg, pbrs_config=None, seed=42)
    env_disabled = make_env(env_cfg, pbrs_config=PBRSConfig(enabled=False), seed=42)
    env_eval = make_eval_env(env_cfg, seed=42)
    env_enabled = make_env(env_cfg, pbrs_config=PBRSConfig(enabled=True, gamma_shaping=0.99), seed=42)
    try:
        assert not _has_pbrs_wrapper(env_none)
        assert not _has_pbrs_wrapper(env_disabled)
        assert not _has_pbrs_wrapper(env_eval)
        assert _has_pbrs_wrapper(env_enabled)

        env_none.reset(seed=42)
        _, _, _, _, info_none = env_none.step(1)
        assert "pbrs" not in info_none

        env_enabled.reset(seed=42)
        _, _, _, _, info_pbrs = env_enabled.step(1)
        assert REQUIRED_PBRS_STEP_KEYS.issubset(info_pbrs["pbrs"].keys())
        assert copy.copy(info_pbrs["pbrs"])["enabled"] is True
    finally:
        env_none.close()
        env_disabled.close()
        env_eval.close()
        env_enabled.close()
