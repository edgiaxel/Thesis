"""Stage 3.3 verification CLI for candidate highway-env variants."""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np

from src.environments.factory import EXPECTED_ACTIONS, extract_env_metadata, make_env
from src.utils.config import REPO_ROOT, EnvironmentConfig, load_environment_config
from src.utils.metadata import json_sanitize

DEFAULT_ENV_CONFIGS = (
    "configs/environments/highway_v0.yaml",
    "configs/environments/highway_fast_v0.yaml",
)


def _check_headless_subprocess(env_id: str) -> bool:
    code = (
        "import gymnasium as gym, highway_env; "
        f"e = gym.make('{env_id}', render_mode=None); "
        "o, _ = e.reset(seed=42); "
        "res = [e.step(1) for _ in range(3)]; "
        "e.close(); "
        "assert o.shape == (5, 5) and len(res) == 3"
    )
    clean_env = dict(os.environ)
    clean_env["DISPLAY"] = ""
    clean_env["SDL_VIDEODRIVER"] = "dummy"
    proc = subprocess.run(
        [sys.executable, "-c", code],
        env=clean_env,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode == 0


def _verify_determinism(cfg: EnvironmentConfig, n_steps: int, seed: int = 42) -> bool:
    env_a = make_env(cfg, seed=seed)
    env_b = make_env(cfg, seed=seed)
    try:
        obs_a, _ = env_a.reset(seed=seed)
        obs_b, _ = env_b.reset(seed=seed)
        if not np.array_equal(obs_a, obs_b):
            return False
        for idx in range(n_steps):
            action = idx % 5
            na, ra, ta, tra, ia = env_a.step(action)
            nb, rb, tb, trb, ib = env_b.step(action)
            if not (
                np.array_equal(na, nb)
                and ra == rb
                and ta == tb
                and tra == trb
                and ia.get("speed") == ib.get("speed")
            ):
                return False
            if ta or tra:
                obs_a, _ = env_a.reset(seed=seed + idx + 1)
                obs_b, _ = env_b.reset(seed=seed + idx + 1)
                if not np.array_equal(obs_a, obs_b):
                    return False
        return True
    finally:
        env_a.close()
        env_b.close()


def _probe_termination_and_truncation(cfg: EnvironmentConfig) -> dict[str, bool]:
    """Check whether terminated and truncated outcomes occur on the variant."""
    env = make_env(cfg, seed=7)
    saw_terminated = False
    saw_truncated = False
    max_horizon = int(env.unwrapped.config["duration"]) + 5
    try:
        # Action 4 (SLOWER) avoids rear-end collisions and reaches duration truncation.
        env.reset(seed=7)
        for _ in range(max_horizon):
            _, _, term, trunc, info = env.step(4)
            if term:
                saw_terminated = True
                break
            if trunc and not term and not info.get("crashed", False):
                saw_truncated = True
                break

        # Action 3 (FASTER) across early seeds checks collision termination.
        for seed in range(6):
            if saw_terminated:
                break
            env.reset(seed=seed)
            for _ in range(max_horizon):
                _, _, term, trunc, info = env.step(3)
                if term and not trunc and bool(info.get("crashed", False)):
                    saw_terminated = True
                    break
                if trunc:
                    break
    finally:
        env.close()
    return {"saw_terminated": saw_terminated, "saw_truncated": saw_truncated}


def verify_single_environment(
    cfg: EnvironmentConfig,
    probe_endings: bool = True,
) -> dict[str, Any]:
    """Run all Stage 3.3 checks for one environment configuration."""
    env = make_env(cfg, seed=42)
    try:
        metadata = extract_env_metadata(env)
        obs0, info0 = env.reset(seed=42)

        assert metadata["max_episode_steps"] is None
        assert tuple(metadata["observation_space"]["shape"]) == (5, 5)
        assert metadata["observation_space"]["dtype"] == "float32"
        assert metadata["action_space"]["n"] == 5
        assert metadata["action_space"]["actions"] == EXPECTED_ACTIONS
        assert obs0.shape == (5, 5) and obs0.dtype == np.float32
        assert np.all(np.isfinite(obs0))
        assert float(obs0[0, 0]) == 1.0

        speed_from_obs = math.hypot(float(obs0[0, 3]) * 80.0, float(obs0[0, 4]) * 80.0)
        speed_delta_reset = abs(speed_from_obs - float(info0["speed"]))
        assert speed_delta_reset < 1e-3

        reward_keys: list[str] = []
        step_rewards: list[float] = []
        for action in range(5):
            obs_step, reward, terminated, truncated, info_step = env.step(action)
            assert obs_step.shape == (5, 5) and obs_step.dtype == np.float32
            assert np.all(np.isfinite(obs_step))
            assert math.isfinite(float(reward))
            assert 0.0 <= float(reward) <= 1.0
            reward_keys = sorted(info_step["rewards"].keys())
            step_rewards.append(float(reward))
            if terminated or truncated:
                env.reset(seed=100 + action)

        for key, expected_val in cfg.expected_properties.items():
            if key == "observation_shape":
                assert metadata["observation_space"]["shape"] == list(expected_val)
            elif key == "action_count":
                assert metadata["action_space"]["n"] == int(expected_val)
            elif key == "y_range":
                assert metadata["observation_details"]["features_range"]["y"] == list(expected_val)
            else:
                assert metadata["resolved_config"][key] == expected_val, (
                    f"{cfg.env_id} mismatch on {key}: "
                    f"{metadata['resolved_config'][key]} != {expected_val}"
                )
    finally:
        env.close()

    det_steps = 12 if cfg.env_id == "highway-fast-v0" else 5
    deterministic_ok = _verify_determinism(cfg, n_steps=det_steps, seed=42)
    assert deterministic_ok, f"Determinism check failed for {cfg.env_id}"

    headless_ok = _check_headless_subprocess(cfg.env_id)
    assert headless_ok, f"Headless execution failed for {cfg.env_id}"

    endings = (
        _probe_termination_and_truncation(cfg)
        if probe_endings
        else {"saw_terminated": None, "saw_truncated": None}
    )
    return {
        "env_id": cfg.env_id,
        "variant_status": cfg.variant_status,
        "metadata": metadata,
        "reset_speed_mps": float(info0["speed"]),
        "reset_speed_obs_delta": speed_delta_reset,
        "reward_component_keys": reward_keys,
        "sample_step_rewards": step_rewards,
        "deterministic_ok": deterministic_ok,
        "headless_ok": headless_ok,
        **endings,
    }


def summarize_variant_differences(reports: list[dict[str, Any]]) -> dict[str, Any]:
    """Identify identical vs differing resolved config keys across variants."""
    if len(reports) < 2:
        return {"shared_count": 0, "diff_keys": {}}
    first_cfg = reports[0]["metadata"]["resolved_config"]
    second_cfg = reports[1]["metadata"]["resolved_config"]
    all_keys = sorted(set(first_cfg) | set(second_cfg))
    shared = [k for k in all_keys if first_cfg.get(k) == second_cfg.get(k)]
    diffs = {
        k: {reports[0]["env_id"]: first_cfg.get(k), reports[1]["env_id"]: second_cfg.get(k)}
        for k in all_keys
        if first_cfg.get(k) != second_cfg.get(k)
    }
    return {"shared_count": len(shared), "diff_keys": diffs}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify candidate highway-env variants.")
    parser.add_argument(
        "--configs",
        nargs="+",
        default=list(DEFAULT_ENV_CONFIGS),
        help="Environment YAML config paths.",
    )
    parser.add_argument(
        "--json-out",
        type=Path,
        default=None,
        help="Optional path to save verification report JSON.",
    )
    args = parser.parse_args(argv)

    reports: list[dict[str, Any]] = []
    for raw_path in args.configs:
        cfg_path = Path(raw_path)
        if not cfg_path.is_absolute() and not cfg_path.exists():
            cfg_path = REPO_ROOT / cfg_path
        cfg = load_environment_config(cfg_path)
        # Full duration probe runs on highway-fast-v0; highway-v0 runs 5-step smoke to stay fast.
        probe_endings = cfg.env_id == "highway-fast-v0"
        report = verify_single_environment(cfg, probe_endings=probe_endings)
        reports.append(report)
        print(
            f"[PASS] {report['env_id']} | obs={report['metadata']['observation_space']['shape']} "
            f"{report['metadata']['observation_space']['dtype']} | "
            f"actions={report['metadata']['action_space']['n']} | "
            f"det={report['deterministic_ok']} | headless={report['headless_ok']} | "
            f"term={report['saw_terminated']} | trunc={report['saw_truncated']}"
        )

    comparison = summarize_variant_differences(reports)
    if comparison["diff_keys"]:
        print(
            f"Config comparison: {comparison['shared_count']} shared keys, "
            f"{len(comparison['diff_keys'])} differing keys: "
            f"{', '.join(sorted(comparison['diff_keys']))}"
        )

    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        payload = json_sanitize({"reports": reports, "comparison": comparison})
        args.json_out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(f"Saved report to {args.json_out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
