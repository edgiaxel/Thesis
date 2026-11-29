"""Gymnasium environment builders for highway-v0 and highway-fast-v0."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import gymnasium as gym
import highway_env  # noqa: F401
from stable_baselines3.common.monitor import Monitor
from stable_baselines3.common.vec_env import DummyVecEnv, SubprocVecEnv

from src.rewards.pbrs import PBRSRewardWrapper
from src.utils.config import SUPPORTED_ENV_IDS, EnvironmentConfig, PBRSConfig
from src.utils.metadata import json_sanitize
from src.utils.seeding import derive_env_seeds

EXPECTED_ACTIONS: dict[int, str] = {
    0: "LANE_LEFT",
    1: "IDLE",
    2: "LANE_RIGHT",
    3: "FASTER",
    4: "SLOWER",
}


def make_env(
    env_config: EnvironmentConfig,
    pbrs_config: PBRSConfig | None = None,
    seed: int | None = None,
    monitor_path: str | Path | None = None,
) -> gym.Env:
    """Create a configured highway-env Gymnasium instance with optional PBRS wrapper."""
    if env_config.env_id not in SUPPORTED_ENV_IDS:
        raise ValueError(
            f"Unsupported env_id '{env_config.env_id}'. Expected one of {SUPPORTED_ENV_IDS}."
        )

    make_kwargs: dict[str, Any] = {"render_mode": env_config.render_mode}
    if env_config.config_overrides:
        make_kwargs["config"] = dict(env_config.config_overrides)

    env = gym.make(env_config.env_id, **make_kwargs)

    # Keep Original conditions on the unmodified environment reward path.
    if pbrs_config is not None and pbrs_config.enabled:
        lanes_count = int(env.unwrapped.config.get("lanes_count", 4))
        env = PBRSRewardWrapper(env, config=pbrs_config, lanes_count=lanes_count)

    if monitor_path is not None:
        mon_path = Path(monitor_path)
        mon_path.parent.mkdir(parents=True, exist_ok=True)
        env = Monitor(env, filename=str(mon_path))

    if seed is not None:
        seed_int = int(seed)
        env.action_space.seed(seed_int)
        env.observation_space.seed(seed_int)
    return env


def make_eval_env(env_config: EnvironmentConfig, seed: int | None = None) -> gym.Env:
    """Create a strictly unshaped environment for deterministic evaluation."""
    return make_env(env_config=env_config, pbrs_config=None, seed=seed, monitor_path=None)


def make_vec_env(
    env_config: EnvironmentConfig,
    pbrs_config: PBRSConfig | None = None,
    n_envs: int = 1,
    base_seed: int | None = None,
    use_subproc: bool = False,
    monitor_dir: str | Path | None = None,
) -> DummyVecEnv | SubprocVecEnv:
    """Create a vectorized SB3 environment across one or more workers."""
    if n_envs < 1:
        raise ValueError(f"n_envs must be at least 1, got {n_envs}")

    worker_seeds: list[int | None]
    if base_seed is not None:
        worker_seeds = [int(s) for s in derive_env_seeds(base_seed, n_envs)]
    else:
        worker_seeds = [None] * n_envs

    def _build_thunk(worker_idx: int, worker_seed: int | None) -> Callable[[], gym.Env]:
        def _init() -> gym.Env:
            mon_path = (
                Path(monitor_dir) / f"monitor_worker_{worker_idx}"
                if monitor_dir is not None
                else None
            )
            env = make_env(
                env_config=env_config,
                pbrs_config=pbrs_config,
                seed=worker_seed,
                monitor_path=mon_path,
            )
            if worker_seed is not None:
                env.reset(seed=worker_seed)
            return env

        return _init

    env_fns = [_build_thunk(i, worker_seeds[i]) for i in range(n_envs)]
    if use_subproc and n_envs > 1:
        return SubprocVecEnv(env_fns)
    return DummyVecEnv(env_fns)


def extract_env_metadata(env: gym.Env) -> dict[str, Any]:
    """Extract resolved registration, space, observation, and config metadata."""
    unwrapped = env.unwrapped
    obs_type = unwrapped.observation_type
    action_type = unwrapped.action_type
    spec = getattr(env, "spec", None)

    return {
        "env_id": spec.id if spec is not None else unwrapped.config.get("id", "unknown"),
        "max_episode_steps": spec.max_episode_steps if spec is not None else None,
        "render_mode": getattr(env, "render_mode", None),
        "observation_space": {
            "type": type(env.observation_space).__name__,
            "shape": list(env.observation_space.shape),
            "dtype": str(env.observation_space.dtype),
            "low_min": float(env.observation_space.low.min()),
            "high_max": float(env.observation_space.high.max()),
        },
        "action_space": {
            "type": type(env.action_space).__name__,
            "n": int(env.action_space.n),
            "actions": {int(k): str(v) for k, v in action_type.actions.items()},
        },
        "observation_details": {
            "class": type(obs_type).__name__,
            "features": list(obs_type.features),
            "features_range": json_sanitize(obs_type.features_range),
            "normalize": bool(obs_type.normalize),
            "clip": bool(obs_type.clip),
            "absolute": bool(obs_type.absolute),
            "order": str(obs_type.order),
            "see_behind": bool(obs_type.see_behind),
        },
        "resolved_config": json_sanitize(dict(unwrapped.config)),
    }
