"""Interactive keyboard-controlled driving demonstration for highway-fast-v0."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from common_manual_drive import run_manual_drive


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Buka jendela kontrol keyboard interaktif untuk highway-fast-v0."
    )
    parser.add_argument("--seed", type=int, default=42, help="Seed awal environment (default: 42).")
    parser.add_argument(
        "--max-steps",
        type=int,
        default=None,
        help="Opsional: hentikan otomatis setelah N langkah (untuk uji cepat).",
    )
    parser.add_argument(
        "--no-auto-reset",
        action="store_true",
        help="Berhenti setelah 1 episode selesai (default: otomatis reset episode baru).",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=30,
        help="Target FPS rendering untuk demonstrasi (default: 30). Gunakan --native-fps untuk 5 Hz bawaan.",
    )
    parser.add_argument(
        "--native-fps",
        action="store_true",
        help="Gunakan simulation_frequency bawaan highway-fast-v0 (5 Hz / 5 FPS).",
    )
    args = parser.parse_args()
    return run_manual_drive(
        env_id="highway-fast-v0",
        seed=args.seed,
        max_steps=args.max_steps,
        auto_reset=not args.no_auto_reset,
        fps=None if args.native_fps else args.fps,
    )


if __name__ == "__main__":
    raise SystemExit(main())
