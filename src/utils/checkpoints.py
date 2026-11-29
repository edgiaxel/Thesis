"""Checkpoint saving and loading including optional DQN replay buffer state."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class CheckpointManager:
    """Manage versioned SB3 model checkpoints and replay buffer artifacts."""

    def __init__(self, run_dir: str | Path, save_replay_buffer: bool = True) -> None:
        self.run_dir = Path(run_dir)
        self.checkpoints_dir = self.run_dir / "checkpoints"
        self.save_replay_buffer = bool(save_replay_buffer)
        self.checkpoints_dir.mkdir(parents=True, exist_ok=True)

    def save_checkpoint(
        self,
        model: Any,
        timesteps: int,
        tag: str | None = None,
        extra_metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Save model archive, optional replay buffer, and checkpoint metadata."""
        folder_name = tag if tag else f"step_{int(timesteps):07d}"
        ckpt_dir = self.checkpoints_dir / folder_name
        ckpt_dir.mkdir(parents=True, exist_ok=True)

        model_path = ckpt_dir / "model.zip"
        model.save(str(model_path))

        replay_buffer_path: Path | None = None
        if self.save_replay_buffer and hasattr(model, "save_replay_buffer"):
            replay_buffer_path = ckpt_dir / "replay_buffer.pkl"
            model.save_replay_buffer(str(replay_buffer_path))

        meta = {
            "timesteps": int(timesteps),
            "tag": folder_name,
            "saved_at": datetime.now(timezone.utc).isoformat(),
            "model_path": str(model_path),
            "replay_buffer_saved": replay_buffer_path is not None,
            "replay_buffer_path": str(replay_buffer_path) if replay_buffer_path else None,
            "exact_resumable": replay_buffer_path is not None or not hasattr(model, "replay_buffer"),
            "extra": extra_metadata or {},
        }
        with (ckpt_dir / "checkpoint_meta.json").open("w", encoding="utf-8") as handle:
            json.dump(meta, handle, indent=2)
        return meta

    @staticmethod
    def load_checkpoint(
        algo_cls: Any,
        checkpoint_dir: str | Path,
        env: Any = None,
        load_replay_buffer: bool = True,
        device: str = "auto",
    ) -> tuple[Any, dict[str, Any]]:
        """Load model weights, optimizer state, and optional replay buffer."""
        ckpt_dir = Path(checkpoint_dir)
        model_path = ckpt_dir if ckpt_dir.suffix == ".zip" else ckpt_dir / "model.zip"
        if not model_path.exists():
            raise FileNotFoundError(f"Checkpoint model archive not found: {model_path}")

        model = algo_cls.load(str(model_path), env=env, device=device)
        meta: dict[str, Any] = {}
        meta_file = model_path.parent / "checkpoint_meta.json"
        if meta_file.exists():
            meta = json.loads(meta_file.read_text(encoding="utf-8"))

        replay_path = model_path.parent / "replay_buffer.pkl"
        if load_replay_buffer and replay_path.exists() and hasattr(model, "load_replay_buffer"):
            model.load_replay_buffer(str(replay_path))
        return model, meta

    def list_checkpoints(self) -> list[Path]:
        """List saved checkpoint directories ordered by name."""
        if not self.checkpoints_dir.exists():
            return []
        return sorted(
            path
            for path in self.checkpoints_dir.iterdir()
            if path.is_dir() and (path / "model.zip").exists()
        )

    def latest_checkpoint(self) -> Path | None:
        """Return the highest-step checkpoint directory if any exists."""
        step_dirs = [
            path for path in self.list_checkpoints() if path.name.startswith("step_")
        ]
        if step_dirs:
            return step_dirs[-1]
        all_dirs = self.list_checkpoints()
        return all_dirs[-1] if all_dirs else None
