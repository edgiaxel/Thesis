"""Runtime metadata capture and run-manifest persistence."""

from __future__ import annotations

import hashlib
import importlib.metadata as md
import json
import math
import os
import platform
import subprocess
import sys
import uuid
from dataclasses import asdict, dataclass, field, is_dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import psutil
import torch

from src.utils.logging_schema import RAW_RUN_ARTIFACTS

VALID_RUN_STATUSES = (
    "planned",
    "running",
    "completed",
    "failed_infra",
    "failed_nan",
    "interrupted",
)

TRACKED_PACKAGES = (
    "torch",
    "stable-baselines3",
    "gymnasium",
    "highway-env",
    "optuna",
    "numpy",
    "pandas",
    "scipy",
    "matplotlib",
    "PyYAML",
    "tensorboard",
    "tqdm",
    "psutil",
    "pytest",
)


def json_sanitize(value: Any) -> Any:
    """Recursively convert NumPy, Path, and dataclass values to JSON-safe types."""
    if is_dataclass(value) and not isinstance(value, type):
        return json_sanitize(asdict(value))
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(k): json_sanitize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_sanitize(item) for item in value]
    if isinstance(value, np.ndarray):
        return json_sanitize(value.tolist())
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        scalar = float(value)
        return scalar if math.isfinite(scalar) else None
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, np.bool_):
        return bool(value)
    return value


def _read_os_pretty_name() -> str:
    os_release = Path("/etc/os-release")
    if not os_release.exists():
        return platform.platform()
    for line in os_release.read_text(encoding="utf-8").splitlines():
        if line.startswith("PRETTY_NAME="):
            return line.split("=", 1)[1].strip().strip('"')
    return platform.platform()


def _read_cpu_model() -> str:
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        for line in cpuinfo.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor() or "unknown"


def _git_info(repo_root: Path) -> dict[str, Any]:
    info: dict[str, Any] = {"commit_sha": "unknown", "dirty": None}
    try:
        sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_root,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        status = subprocess.check_output(
            ["git", "status", "--porcelain"],
            cwd=repo_root,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        info["commit_sha"] = sha
        info["dirty"] = bool(status)
    except Exception:
        pass
    return info


def collect_system_metadata(repo_root: str | Path | None = None) -> dict[str, Any]:
    """Capture software versions, hardware context, and Git revision."""
    root = Path(repo_root) if repo_root is not None else Path(__file__).resolve().parents[2]
    packages: dict[str, str] = {}
    for pkg in TRACKED_PACKAGES:
        try:
            packages[pkg] = md.version(pkg)
        except md.PackageNotFoundError:
            packages[pkg] = "not_installed"

    cuda_available = bool(torch.cuda.is_available())
    gpus: list[dict[str, Any]] = []
    if cuda_available:
        for idx in range(torch.cuda.device_count()):
            props = torch.cuda.get_device_properties(idx)
            gpus.append(
                {
                    "index": idx,
                    "name": props.name,
                    "total_memory_gib": round(props.total_memory / (1024**3), 2),
                    "compute_capability": f"{props.major}.{props.minor}",
                }
            )

    return {
        "os_pretty_name": _read_os_pretty_name(),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "python_version": sys.version.split()[0],
        "cpu_model": _read_cpu_model(),
        "cpu_logical_cores": os.cpu_count(),
        "ram_total_gib": round(psutil.virtual_memory().total / (1024**3), 2),
        "cuda_available": cuda_available,
        "torch_cuda_version": torch.version.cuda,
        "cudnn_version": torch.backends.cudnn.version() if torch.backends.cudnn.is_available() else None,
        "gpus": gpus,
        "packages": packages,
        "git": _git_info(root),
    }


@dataclass
class RunManifest:
    """Structured metadata saved in each run directory."""

    experiment_id: str
    stage: str
    seed: int
    run_status: str
    started_at: str
    finished_at: str | None = None
    wall_clock_sec: float | None = None
    env_config: dict[str, Any] = field(default_factory=dict)
    algo_params: dict[str, Any] = field(default_factory=dict)
    pbrs_config: dict[str, Any] = field(default_factory=dict)
    gamma_algo: float | None = None
    gamma_shaping: float | None = None
    hpo_study_id: str | None = None
    best_trial_id: int | None = None
    checkpoint_paths: list[str] = field(default_factory=list)
    system: dict[str, Any] = field(default_factory=dict)
    notes: str = ""
    run_id: str = ""
    attempt_index: int = 1
    config_sha256: str = ""
    resumed_from: str | None = None
    restarted_from: str | None = None
    attempt_history: list[dict[str, Any]] = field(default_factory=list)
    raw_artifacts: list[str] = field(default_factory=lambda: list(RAW_RUN_ARTIFACTS))

    def __post_init__(self) -> None:
        if self.run_status not in VALID_RUN_STATUSES:
            raise ValueError(
                f"Invalid run_status '{self.run_status}'. Expected one of {VALID_RUN_STATUSES}."
            )


def generate_run_id(experiment_id: str, seed: int, attempt_index: int = 1) -> str:
    """Create a unique identifier for a single run attempt."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    suffix = uuid.uuid4().hex[:8]
    return f"{experiment_id}_seed{int(seed)}_a{int(attempt_index):02d}_{stamp}_{suffix}"


def compute_config_sha256(cfg: Any) -> str:
    """Compute SHA-256 hex digest of a canonical JSON-serialized configuration."""
    canonical = json.dumps(json_sanitize(cfg), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def read_run_metadata(path: str | Path) -> dict[str, Any]:
    """Load an existing run_metadata.json payload from disk."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_run_metadata(path: str | Path, manifest: RunManifest | dict[str, Any]) -> Path:
    """Write run metadata JSON to disk."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = json_sanitize(manifest)
    with target.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
    return target


def update_run_metadata(path: str | Path, **updates: Any) -> dict[str, Any]:
    """Update fields in an existing run_metadata.json file."""
    target = Path(path)
    with target.open("r", encoding="utf-8") as handle:
        current = json.load(handle)
    if "run_status" in updates and updates["run_status"] not in VALID_RUN_STATUSES:
        raise ValueError(
            f"Invalid run_status '{updates['run_status']}'. Expected one of {VALID_RUN_STATUSES}."
        )
    current.update(json_sanitize(updates))
    with target.open("w", encoding="utf-8") as handle:
        json.dump(current, handle, indent=2)
    return current
