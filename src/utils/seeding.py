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
    "main_test_target_n20": tuple(range(1000, 1020)),
    "main_eval_periodic": tuple(range(5000, 5020)),
    "main_eval_final": tuple(range(6000, 6030)),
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
    """Derive disjoint per-worker seeds from a base training seed."""
    if n_envs < 1:
        raise ValueError(f"n_envs must be at least 1, got {n_envs}")
    base = int(base_seed)
    if n_envs == 1:
        return [base]
    # Scale base_seed so adjacent training seeds never share worker seeds.
    return [base * 1000 + idx for idx in range(n_envs)]
