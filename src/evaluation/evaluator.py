"""Strict unshaped deterministic evaluation loop for trained RL agents."""

from __future__ import annotations

from typing import Any, Sequence

import numpy as np

from src.environments.factory import make_eval_env
from src.utils.config import EnvironmentConfig
from src.utils.logging_schema import classify_episode_outcome


def evaluate_policy_unshaped(
    model: Any,
    env_config: EnvironmentConfig,
    eval_seeds: Sequence[int],
    eval_step: int = 0,
    experiment_id: str = "",
    train_seed: int = 0,
    deterministic: bool = True,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Evaluate a policy strictly on unmodified environment reward across fixed seeds."""
    if not eval_seeds:
        raise ValueError("eval_seeds must contain at least one evaluation seed")

    env = make_eval_env(env_config=env_config)
    episode_rows: list[dict[str, Any]] = []
    returns_raw: list[float] = []
    ep_speeds: list[float] = []
    ep_lengths: list[int] = []
    outcome_counts = {"collision": 0, "offroad": 0, "success": 0, "incomplete": 0}
    total_speed_sum = 0.0
    total_steps = 0

    try:
        for episode_idx, eval_seed in enumerate(eval_seeds):
            obs, _ = env.reset(seed=int(eval_seed))
            done = False
            ep_return = 0.0
            ep_len = 0
            ep_speed_sum = 0.0
            terminated = False
            truncated = False
            crashed = False
            on_road_final = True

            while not done:
                action, _ = model.predict(obs, deterministic=deterministic)
                action_val = int(action) if np.ndim(action) == 0 else int(np.asarray(action).item())
                obs, reward, terminated, truncated, info = env.step(action_val)
                ep_return += float(reward)
                ep_len += 1
                step_speed = float(info.get("speed", 0.0))
                ep_speed_sum += step_speed
                crashed = bool(info.get("crashed", False))
                vehicle = getattr(env.unwrapped, "vehicle", None)
                on_road_final = bool(getattr(vehicle, "on_road", True))
                done = bool(terminated or truncated)

            outcome = classify_episode_outcome(terminated, truncated, crashed)
            outcome_counts[outcome] = outcome_counts.get(outcome, 0) + 1
            ep_mean_speed = ep_speed_sum / max(ep_len, 1)

            returns_raw.append(ep_return)
            ep_speeds.append(ep_mean_speed)
            ep_lengths.append(ep_len)
            total_speed_sum += ep_speed_sum
            total_steps += ep_len

            episode_rows.append(
                {
                    "eval_step": int(eval_step),
                    "episode_idx": int(episode_idx),
                    "eval_seed": int(eval_seed),
                    "ep_return_raw": float(ep_return),
                    "ep_length": int(ep_len),
                    "ep_mean_speed_mps": float(ep_mean_speed),
                    "terminated": bool(terminated),
                    "truncated": bool(truncated),
                    "crashed": bool(crashed),
                    "on_road_final": bool(on_road_final),
                    "outcome_label": outcome,
                }
            )
    finally:
        env.close()

    n_episodes = len(eval_seeds)
    returns_arr = np.asarray(returns_raw, dtype=np.float64)
    summary = {
        "experiment_id": experiment_id,
        "seed": int(train_seed),
        "eval_step": int(eval_step),
        "n_episodes": n_episodes,
        "mean_return_raw": float(np.mean(returns_arr)),
        "std_return_raw": float(np.std(returns_arr, ddof=1)) if n_episodes > 1 else 0.0,
        "collision_rate": float(outcome_counts["collision"] / n_episodes),
        "offroad_rate": float(outcome_counts["offroad"] / n_episodes),
        "success_rate": float(outcome_counts["success"] / n_episodes),
        "step_weighted_mean_speed_mps": float(total_speed_sum / max(total_steps, 1)),
        "episode_mean_speed_mps": float(np.mean(ep_speeds)),
        "mean_episode_length": float(np.mean(ep_lengths)),
    }
    return summary, episode_rows
