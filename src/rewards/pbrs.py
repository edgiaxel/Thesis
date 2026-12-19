"""Potential-Based Reward Shaping (PBRS) wrapper.

Implements the speed_headway_exp potential function and applies
potential-based reward shaping to HighwayEnv transitions.
"""

from __future__ import annotations

import math
from typing import Any

import gymnasium as gym
import numpy as np

from src.utils.config import PBRSConfig


def compute_speed_headway_exp_potential(
    obs: np.ndarray,
    lanes_count: int,
    config: PBRSConfig,
) -> tuple[float, float, float | None]:
    """Calculate state potential using speed alignment and headway clearance.

    The observation contains the ego vehicle and surrounding vehicles,
    represented by [presence, x, y, vx, vy].
    """

    # 1. Validate and prepare the observation
    obs_arr = np.asarray(obs, dtype=np.float64)

    if obs_arr.ndim != 2 or obs_arr.shape[0] < 1 or obs_arr.shape[1] < 5:
        raise ValueError(
            f"Expected 2D Kinematics observation with >=5 columns, "
            f"got shape {obs_arr.shape}"
        )

    if not np.all(np.isfinite(obs_arr)):
        raise ValueError("Observation contains non-finite values")

    # 2. Calculate ego vehicle speed alignment
    vx_ego = config.speed_scale_mps * float(obs_arr[0, 3])
    vy_ego = config.speed_scale_mps * float(obs_arr[0, 4])

    v_ego = float(
        np.clip(
            math.hypot(vx_ego, vy_ego),
            0.0,
            config.max_speed_mps,
        )
    )

    speed_diff = v_ego - config.v_target_mps

    phi_speed = math.exp(
        -(speed_diff**2) / (2.0 * config.sigma_v_mps**2)
    )

    # 3. Identify the nearest vehicle ahead in the same lane
    y_scale = config.lane_width_m * float(lanes_count)
    half_lane = 0.5 * config.lane_width_m

    front_distances: list[float] = []

    for row_idx in range(1, obs_arr.shape[0]):
        presence = float(obs_arr[row_idx, 0])

        dx = config.perception_distance_m * float(obs_arr[row_idx, 1])
        dy = y_scale * float(obs_arr[row_idx, 2])

        if presence > 0.5 and dx > 0.0 and abs(dy) < half_lane:
            front_distances.append(dx)

    # 4. Calculate headway clearance
    if front_distances:
        d_front: float | None = float(min(front_distances))

        phi_headway = 1.0 - math.exp(
            -max(d_front, 0.0) / config.d0_m
        )
    else:
        d_front = None
        phi_headway = 1.0

    # 5. Combine both components into the final potential
    phi = (
        config.alpha
        * (
            config.w_speed * phi_speed
            + config.w_headway * phi_headway
        )
        + config.bias
    )

    return float(phi), float(v_ego), d_front


class PBRSRewardWrapper(gym.Wrapper):
    """Apply PBRS while preserving the original environment reward."""

    def __init__(
        self,
        env: gym.Env,
        config: PBRSConfig,
        lanes_count: int | None = None,
    ) -> None:
        super().__init__(env)

        # 1. Initialize PBRS configuration and environment parameters
        self.config = config

        if lanes_count is not None:
            self.lanes_count = int(lanes_count)
        else:
            self.lanes_count = int(
                getattr(env.unwrapped, "config", {}).get("lanes_count", 4)
            )

        if config.enabled and config.gamma_shaping is None:
            raise ValueError(
                "PBRSConfig.gamma_shaping must be set to match "
                "algorithm gamma when enabled=True"
            )

        self.gamma_shaping = (
            float(config.gamma_shaping)
            if config.gamma_shaping is not None
            else 0.0
        )

        # 2. Initialize episode state and reward tracking
        self._has_reset = False
        self._phi_prev = 0.0

        self._ep_r_env = 0.0
        self._ep_f_shaping = 0.0
        self._ep_r_train = 0.0
        self._ep_steps = 0

    def _compute_potential(
        self,
        obs: np.ndarray,
    ) -> tuple[float, float, float | None]:
        """Dispatch the configured potential function."""

        if self.config.potential_name != "speed_headway_exp":
            raise ValueError(
                f"Unsupported PBRS potential_name "
                f"'{self.config.potential_name}'"
            )

        return compute_speed_headway_exp_potential(
            obs=obs,
            lanes_count=self.lanes_count,
            config=self.config,
        )

    def reset(
        self,
        *,
        seed: int | None = None,
        options: dict[str, Any] | None = None,
    ) -> tuple[np.ndarray, dict[str, Any]]:
        """Reset the environment and initialize the first potential."""

        # 1. Reset the underlying environment
        obs, info = self.env.reset(seed=seed, options=options)

        self._has_reset = True

        # 2. Clear episode-level reward accumulators
        self._ep_r_env = 0.0
        self._ep_f_shaping = 0.0
        self._ep_r_train = 0.0
        self._ep_steps = 0

        # 3. Calculate the initial potential for the first transition
        if self.config.enabled:
            self._phi_prev, _, _ = self._compute_potential(obs)
        else:
            self._phi_prev = 0.0

        return obs, info

    def step(
        self,
        action: Any,
    ) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        """Execute an action and calculate the shaped training reward."""

        if not self._has_reset:
            raise RuntimeError(
                "PBRSRewardWrapper.reset() must be called before step()"
            )

        # 1. Execute the action in the underlying environment
        obs_next, r_env, terminated, truncated, info = self.env.step(action)
        r_env_float = float(r_env)

        if self.config.enabled:
            # 2. Calculate current and next state potentials
            phi_prev = float(self._phi_prev)

            raw_phi_next, v_ego_mps, d_front_m = (
                self._compute_potential(obs_next)
            )

            # 3. Apply terminal-state potential handling
            phi_next = 0.0 if terminated else raw_phi_next

            # 4. Calculate shaping reward and final training reward
            f_shaping = (
                self.gamma_shaping * phi_next - phi_prev
            )

            r_train = r_env_float + f_shaping

            # 5. Carry the next potential into the following transition
            self._phi_prev = phi_next

        else:
            # Original-reward condition: no shaping is applied
            phi_prev = 0.0
            phi_next = 0.0
            f_shaping = 0.0
            r_train = r_env_float

            v_ego_mps = float(info.get("speed", 0.0))
            d_front_m = None

        # 6. Update episode-level reward statistics
        self._ep_r_env += r_env_float
        self._ep_f_shaping += f_shaping
        self._ep_r_train += r_train
        self._ep_steps += 1

        # 7. Record individual PBRS components for inspection and auditing
        info_out = dict(info)

        info_out["pbrs"] = {
            "enabled": bool(self.config.enabled),
            "r_env": r_env_float,
            "phi_prev": phi_prev,
            "phi_next": phi_next,
            "f_shaping": f_shaping,
            "r_train": r_train,
            "gamma_shaping": self.gamma_shaping,
            "terminated": bool(terminated),
            "truncated": bool(truncated),
            "d_front_m": d_front_m,
            "v_ego_mps": float(v_ego_mps),
        }

        # 8. Attach episode summary when the episode ends
        if terminated or truncated:
            info_out["pbrs_episode"] = {
                "ep_r_env": self._ep_r_env,
                "ep_f_shaping": self._ep_f_shaping,
                "ep_r_train": self._ep_r_train,
                "ep_steps": self._ep_steps,
            }

        # 9. Return the shaped reward to the RL agent
        return (
            obs_next,
            float(r_train),
            bool(terminated),
            bool(truncated),
            info_out,
        )