"""Stage 3.3 verification and smoke tests for candidate highway-env variants."""

from __future__ import annotations

import importlib
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import gymnasium as gym
import numpy as np
import pytest

from src.environments.factory import EXPECTED_ACTIONS, extract_env_metadata, make_env
from src.environments.verify import summarize_variant_differences
from src.utils.config import REPO_ROOT, load_environment_config

ENV_CONFIG_PATHS = (
    REPO_ROOT / "configs" / "environments" / "highway_v0.yaml",
    REPO_ROOT / "configs" / "environments" / "highway_fast_v0.yaml",
)


@pytest.mark.parametrize("cfg_path", ENV_CONFIG_PATHS, ids=["highway-v0", "highway-fast-v0"])
def test_configs_and_registration(cfg_path: Path) -> None:
    """Verify YAML loading, Gymnasium spec registration, and 29 resolved config keys."""
    cfg = load_environment_config(cfg_path)
    env = make_env(cfg, seed=42)
    try:
        meta = extract_env_metadata(env)
        assert meta["max_episode_steps"] is None
        resolved = meta["resolved_config"]
        assert len(resolved) == 29
        assert resolved["offscreen_rendering"] is True
        assert resolved["offroad_terminal"] is False
        assert resolved["normalize_reward"] is True
        for key, expected in cfg.expected_properties.items():
            if key == "observation_shape":
                assert meta["observation_space"]["shape"] == list(expected)
            elif key == "action_count":
                assert meta["action_space"]["n"] == int(expected)
            elif key == "y_range":
                assert meta["observation_details"]["features_range"]["y"] == list(expected)
            else:
                assert resolved[key] == expected
    finally:
        env.close()


def test_variant_config_diff_has_24_shared_and_5_diffs() -> None:
    """Verify highway-v0 and highway-fast-v0 share 24 keys and differ on 5 keys."""
    reports = []
    for cfg_path in ENV_CONFIG_PATHS:
        env = make_env(load_environment_config(cfg_path), seed=42)
        try:
            reports.append({"env_id": env.spec.id, "metadata": extract_env_metadata(env)})
        finally:
            env.close()
    summary = summarize_variant_differences(reports)
    assert summary["shared_count"] == 24
    assert set(summary["diff_keys"]) == {
        "simulation_frequency",
        "lanes_count",
        "vehicles_count",
        "duration",
        "ego_spacing",
    }


@pytest.mark.parametrize("cfg_path", ENV_CONFIG_PATHS, ids=["highway-v0", "highway-fast-v0"])
def test_observation_and_action_spaces(cfg_path: Path) -> None:
    """Verify (5, 5) float32 kinematics observation and Discrete(5) meta-actions."""
    cfg = load_environment_config(cfg_path)
    env = make_env(cfg, seed=42)
    try:
        assert isinstance(env.observation_space, gym.spaces.Box)
        assert env.observation_space.shape == (5, 5)
        assert env.observation_space.dtype == np.float32
        assert isinstance(env.action_space, gym.spaces.Discrete)
        assert env.action_space.n == 5
        assert dict(env.unwrapped.action_type.actions) == EXPECTED_ACTIONS

        obs_type = env.unwrapped.observation_type
        assert obs_type.features == ["presence", "x", "y", "vx", "vy"]
        assert obs_type.normalize is True
        assert obs_type.clip is True
        assert obs_type.absolute is False
        assert obs_type.order == "sorted"
        assert obs_type.see_behind is False
        expected_y = [-16, 16] if cfg.env_id == "highway-v0" else [-12, 12]
        assert obs_type.features_range["x"] == [-200.0, 200.0]
        assert obs_type.features_range["y"] == expected_y
        assert obs_type.features_range["vx"] == [-80.0, 80.0]
        assert obs_type.features_range["vy"] == [-80.0, 80.0]
    finally:
        env.close()


@pytest.mark.parametrize("cfg_path", ENV_CONFIG_PATHS, ids=["highway-v0", "highway-fast-v0"])
def test_reset_step_normalization_and_reward_components(cfg_path: Path) -> None:
    """Verify reset/step outputs, inverse speed recovery, and reward components."""
    cfg = load_environment_config(cfg_path)
    env = make_env(cfg, seed=42)
    try:
        obs, info = env.reset(seed=42)
        assert obs.shape == (5, 5)
        assert obs.dtype == np.float32
        assert np.all(np.isfinite(obs))
        assert np.all((obs >= -1.0) & (obs <= 1.0))
        assert float(obs[0, 0]) == 1.0
        obs_speed = math.hypot(float(obs[0, 3]) * 80.0, float(obs[0, 4]) * 80.0)
        assert abs(obs_speed - float(info["speed"])) < 1e-3

        expected_reward_keys = {
            "collision_reward",
            "right_lane_reward",
            "high_speed_reward",
            "on_road_reward",
        }
        for action in range(5):
            next_obs, reward, terminated, truncated, step_info = env.step(action)
            assert next_obs.shape == (5, 5)
            assert next_obs.dtype == np.float32
            assert np.all(np.isfinite(next_obs))
            assert np.all((next_obs >= -1.0) & (next_obs <= 1.0))
            assert math.isfinite(float(reward))
            assert 0.0 <= float(reward) <= 1.0
            assert set(step_info["rewards"]) == expected_reward_keys
            assert isinstance(terminated, (bool, np.bool_))
            assert isinstance(truncated, (bool, np.bool_))
            if terminated or truncated:
                env.reset(seed=100 + action)
    finally:
        env.close()


def test_terminated_and_truncated_flags() -> None:
    """Verify time-limit truncation and collision termination semantics."""
    cfg = load_environment_config(ENV_CONFIG_PATHS[1])
    env = make_env(cfg, seed=7)
    saw_truncated = False
    saw_terminated = False
    try:
        env.reset(seed=7)
        for _ in range(35):
            _, _, term, trunc, info = env.step(4)
            if trunc and not term and not info.get("crashed", False):
                saw_truncated = True
                break
            if term:
                break

        for seed in range(11):
            env.reset(seed=seed)
            for _ in range(35):
                _, _, term, trunc, info = env.step(3)
                if term and not trunc and bool(info.get("crashed", False)):
                    saw_terminated = True
                    break
                if trunc:
                    break
            if saw_terminated:
                break
    finally:
        env.close()

    assert saw_truncated is True
    assert saw_terminated is True


def test_headless_execution_without_display() -> None:
    """Verify stepping works headlessly without an X display or window."""
    clean_env = dict(os.environ)
    clean_env["DISPLAY"] = ""
    clean_env["SDL_VIDEODRIVER"] = "dummy"
    script = (
        "from pathlib import Path; "
        "from src.utils.config import load_environment_config; "
        "from src.environments.factory import make_env; "
        "cfg = load_environment_config(Path('configs/environments/highway_fast_v0.yaml')); "
        "env = make_env(cfg, seed=42); "
        "o, _ = env.reset(seed=42); "
        "steps = [env.step(1) for _ in range(5)]; "
        "env.close(); "
        "assert o.shape == (5, 5) and len(steps) == 5"
    )
    proc = subprocess.run(
        [sys.executable, "-c", script],
        cwd=REPO_ROOT,
        env=clean_env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr


@pytest.mark.parametrize(
    ("cfg_path", "n_steps"),
    [(ENV_CONFIG_PATHS[0], 5), (ENV_CONFIG_PATHS[1], 15)],
    ids=["highway-v0", "highway-fast-v0"],
)
def test_deterministic_fixed_seed(cfg_path: Path, n_steps: int) -> None:
    """Verify fixed seeds produce identical trajectories and distinct seeds diverge."""
    cfg = load_environment_config(cfg_path)
    env_a = make_env(cfg, seed=42)
    env_b = make_env(cfg, seed=42)
    env_c = make_env(cfg, seed=43)
    try:
        oa, _ = env_a.reset(seed=42)
        ob, _ = env_b.reset(seed=42)
        oc, _ = env_c.reset(seed=43)
        assert np.array_equal(oa, ob)
        assert not np.array_equal(oa, oc)

        for idx in range(n_steps):
            action = idx % 5
            na, ra, ta, tra, ia = env_a.step(action)
            nb, rb, tb, trb, ib = env_b.step(action)
            assert np.array_equal(na, nb)
            assert ra == rb
            assert ta == tb
            assert tra == trb
            assert ia["speed"] == ib["speed"]
            if ta or tra:
                oa, _ = env_a.reset(seed=100 + idx)
                ob, _ = env_b.reset(seed=100 + idx)
                assert np.array_equal(oa, ob)
    finally:
        env_a.close()
        env_b.close()
        env_c.close()


def test_cli_architecture_imports_and_dry_run(tmp_path: Path) -> None:
    """Verify core package imports and zero-side-effect training dry-run."""
    for mod_name in (
        "src",
        "src.algorithms",
        "src.environments",
        "src.evaluation",
        "src.rewards",
        "src.utils",
        "src.train",
        "src.evaluate",
        "src.analyze",
    ):
        importlib.import_module(mod_name)

    dry_out = tmp_path / "dry_run_out"
    pilot_target = REPO_ROOT / "experiments" / "pilot" / "P1_DQN_Original_Pilot"
    pilot_existed = pilot_target.exists()
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "src.train",
            "--config",
            "configs/experiments/pilot_template.yaml",
            "--out-dir",
            str(dry_out),
            "--dry-run",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["dry_run"] is True
    assert payload["experiment_id"] == "P1_DQN_Original_Pilot"
    assert payload["env_id"] == "highway-fast-v0"
    assert payload["pbrs_enabled"] is False
    assert not dry_out.exists()
    assert pilot_target.exists() == pilot_existed
