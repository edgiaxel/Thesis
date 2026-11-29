"""Disjoint seed partitions and deterministic RNG seeding helpers."""

from __future__ import annotations

import os
import random

import numpy as np
import torch

SEED_PARTITIONS: dict[str, tuple[int, ...]] = {
    "pilot": tuple(range(100, 110)),
    "optuna_train": (200, 201),
    "optuna_eval": tuple(range(300, 320)),
    "pilot_eval": tuple(range(4000, 4010)),
    "main_test_min_n5": tuple(range(1000, 1005)),
    "main_test_target_n10": tuple(range(1000, 1010)),
    "main_eval": tuple(range(5000, 5030)),
}


def set_global_seed(seed: int) -> None:
    """Seed Python, NumPy, and PyTorch RNGs for reproducible runs."""
    seed_int = int(seed)
    os.environ["PYTHONHASHSEED"] = str(seed_int)
    random.seed(seed_int)
    np.random.seed(seed_int)
    torch.manual_seed(seed_int)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed_int)


def derive_env_seeds(base_seed: int, n_envs: int) -> list[int]:
    """Derive deterministic per-worker seeds from a base training seed."""
    if n_envs < 1:
        raise ValueError(f"n_envs must be at least 1, got {n_envs}")
    base = int(base_seed)
    return [base + idx for idx in range(n_envs)]
