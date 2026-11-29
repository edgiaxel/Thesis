"""Algorithm construction and checkpoint loading for SB3 DQN and PPO."""

from __future__ import annotations

import inspect
from pathlib import Path
from typing import Any

from stable_baselines3 import DQN, PPO

from src.utils.config import AlgorithmConfig

ALGORITHM_REGISTRY: dict[str, type[DQN] | type[PPO]] = {
    "DQN": DQN,
    "PPO": PPO,
}


def build_algorithm(
    algo_config: AlgorithmConfig,
    env: Any,
    seed: int,
    tensorboard_log: str | Path | None = None,
) -> DQN | PPO:
    """Instantiate DQN or PPO from an explicit AlgorithmConfig."""
    if algo_config.algorithm not in ALGORITHM_REGISTRY:
        raise ValueError(
            f"Unsupported algorithm '{algo_config.algorithm}'. Expected one of {tuple(ALGORITHM_REGISTRY)}."
        )

    algo_cls = ALGORITHM_REGISTRY[algo_config.algorithm]
    kwargs = dict(algo_config.hyperparameters)
    if "policy_kwargs" in kwargs and kwargs["policy_kwargs"] is not None:
        kwargs["policy_kwargs"] = dict(kwargs["policy_kwargs"])

    return algo_cls(
        policy=algo_config.policy,
        env=env,
        seed=int(seed),
        device=algo_config.device,
        tensorboard_log=str(tensorboard_log) if tensorboard_log is not None else None,
        **kwargs,
    )


def load_algorithm(
    algorithm: str,
    path: str | Path,
    env: Any = None,
    device: str = "auto",
) -> DQN | PPO:
    """Load a saved SB3 DQN or PPO archive."""
    if algorithm not in ALGORITHM_REGISTRY:
        raise ValueError(
            f"Unsupported algorithm '{algorithm}'. Expected one of {tuple(ALGORITHM_REGISTRY)}."
        )
    algo_cls = ALGORITHM_REGISTRY[algorithm]
    return algo_cls.load(str(path), env=env, device=device)


def get_sb3_default_hyperparameters(algorithm: str) -> dict[str, Any]:
    """Inspect default hyperparameter values directly from the installed SB3 class."""
    if algorithm not in ALGORITHM_REGISTRY:
        raise ValueError(
            f"Unsupported algorithm '{algorithm}'. Expected one of {tuple(ALGORITHM_REGISTRY)}."
        )
    algo_cls = ALGORITHM_REGISTRY[algorithm]
    sig = inspect.signature(algo_cls.__init__)
    skip = {"self", "policy", "env", "tensorboard_log", "verbose", "seed", "device", "_init_setup_model"}
    return {
        name: param.default
        for name, param in sig.parameters.items()
        if name not in skip and param.default is not inspect.Parameter.empty
    }
