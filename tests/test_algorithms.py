"""Stage 3.4 verification and smoke tests for SB3 DQN and PPO."""

from __future__ import annotations

import csv
import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Any

import gymnasium as gym
import numpy as np
import pytest
import torch

from src.algorithms.factory import (
    ALGORITHM_REGISTRY,
    build_algorithm,
    get_sb3_default_hyperparameters,
    load_algorithm,
)
from src.environments.factory import make_vec_env
from src.evaluation.evaluator import evaluate_policy_unshaped
from src.train import run_single_seed
from src.utils.checkpoints import CheckpointManager
from src.utils.config import (
    REPO_ROOT,
    AlgorithmConfig,
    EnvironmentConfig,
    EvaluationConfig,
    ExperimentConfig,
    PBRSConfig,
    TrainingConfig,
    load_algorithm_config,
    load_environment_config,
    save_resolved_config,
)
from src.utils.logging_schema import (
    EVAL_EPISODES_FILENAME,
    EVAL_SUMMARY_FILENAME,
    RUN_METADATA_FILENAME,
    TRAIN_EPISODES_FILENAME,
)

FAST_ENV_PATH = REPO_ROOT / "configs" / "environments" / "highway_fast_v0.yaml"
DQN_DEFAULT_PATH = REPO_ROOT / "configs" / "algorithms" / "dqn_sb3_default.yaml"
PPO_DEFAULT_PATH = REPO_ROOT / "configs" / "algorithms" / "ppo_sb3_default.yaml"


def _make_smoke_config(
    algorithm: str,
    pbrs_enabled: bool = False,
    total_timesteps: int | None = None,
) -> ExperimentConfig:
    env_cfg: EnvironmentConfig = load_environment_config(FAST_ENV_PATH)
    gamma = 0.99
    if algorithm == "DQN":
        hp: dict[str, Any] = {
            "learning_rate": 1e-4,
            "buffer_size": 256,
            "learning_starts": 8,
            "batch_size": 8,
            "tau": 1.0,
            "gamma": gamma,
            "train_freq": 1,
            "gradient_steps": 1,
            "n_steps": 1,
            "target_update_interval": 16,
            "exploration_fraction": 0.5,
            "exploration_initial_eps": 1.0,
            "exploration_final_eps": 0.1,
            "max_grad_norm": 10.0,
        }
        steps = 40 if total_timesteps is None else total_timesteps
        eval_freq = 20
        ckpt_freq = 40
    elif algorithm == "PPO":
        hp = {
            "learning_rate": 3e-4,
            "n_steps": 16,
            "batch_size": 8,
            "n_epochs": 2,
            "gamma": gamma,
            "gae_lambda": 0.95,
            "clip_range": 0.2,
            "normalize_advantage": True,
            "ent_coef": 0.0,
            "vf_coef": 0.5,
            "max_grad_norm": 0.5,
        }
        steps = 32 if total_timesteps is None else total_timesteps
        eval_freq = 16
        ckpt_freq = 32
    else:
        raise ValueError(f"Unexpected algorithm {algorithm}")

    return ExperimentConfig(
        experiment_id=f"SMOKE_{algorithm}_{'PBRS' if pbrs_enabled else 'Original'}",
        stage="smoke",
        environment=env_cfg,
        algorithm=AlgorithmConfig(
            algorithm=algorithm,
            policy="MlpPolicy",
            device="cpu",
            role="stage_3_4_smoke",
            hyperparameters=hp,
        ),
        reward=PBRSConfig(
            enabled=pbrs_enabled,
            gamma_shaping=gamma if pbrs_enabled else None,
        ),
        training=TrainingConfig(
            seeds=[100],
            total_timesteps=steps,
            n_envs=1,
            use_subproc=False,
            eval_freq=eval_freq,
            checkpoint_freq=ckpt_freq,
            save_replay_buffer=True,
        ),
        evaluation=EvaluationConfig(
            eval_seeds=[4000, 4001],
            deterministic=True,
            use_unshaped_reward=True,
        ),
    )


def _assert_state_dicts_equal(state_a: dict[str, Any], state_b: dict[str, Any]) -> None:
    assert state_a.keys() == state_b.keys()
    for key in state_a:
        val_a, val_b = state_a[key], state_b[key]
        if isinstance(val_a, torch.Tensor):
            assert torch.equal(val_a, val_b), f"Tensor mismatch on key '{key}'"
        elif isinstance(val_a, dict):
            _assert_state_dicts_equal(val_a, val_b)
        else:
            assert val_a == val_b


def test_sb3_default_configs_match_installed_sb3() -> None:
    """Verify baseline YAML defaults match installed SB3 2.9.2 constructor defaults."""
    dqn_yaml = load_algorithm_config(DQN_DEFAULT_PATH)
    ppo_yaml = load_algorithm_config(PPO_DEFAULT_PATH)

    dqn_sb3 = get_sb3_default_hyperparameters("DQN")
    ppo_sb3 = get_sb3_default_hyperparameters("PPO")

    assert dqn_yaml.hyperparameters["learning_starts"] == 100
    assert dqn_yaml.hyperparameters["n_steps"] == 1
    assert ppo_yaml.hyperparameters["n_steps"] == 2048
    assert ppo_yaml.hyperparameters["clip_range"] == 0.2
    assert ppo_yaml.hyperparameters["gae_lambda"] == 0.95

    for yaml_cfg, sb3_defaults in ((dqn_yaml, dqn_sb3), (ppo_yaml, ppo_sb3)):
        for key, value in yaml_cfg.hyperparameters.items():
            if key == "policy_kwargs":
                assert value == {}
                assert sb3_defaults[key] is None
            else:
                assert value == sb3_defaults[key], f"{yaml_cfg.algorithm}.{key}: {value} != {sb3_defaults[key]}"


@pytest.mark.parametrize("algorithm", ["DQN", "PPO"])
def test_algorithm_instantiation_and_space_compatibility(algorithm: str) -> None:
    """Verify SB3 DQN and PPO instantiate and predict valid discrete actions."""
    cfg = _make_smoke_config(algorithm)
    vec_env = make_vec_env(cfg.environment, n_envs=1, base_seed=100)
    try:
        model = build_algorithm(cfg.algorithm, env=vec_env, seed=100)
        assert isinstance(model, ALGORITHM_REGISTRY[algorithm])
        assert isinstance(model.observation_space, gym.spaces.Box)
        assert model.observation_space.shape == (5, 5)
        assert model.observation_space.dtype == np.float32
        assert isinstance(model.action_space, gym.spaces.Discrete)
        assert model.action_space.n == 5

        obs = vec_env.reset()
        action, _ = model.predict(obs, deterministic=True)
        action_scalar = int(np.asarray(action).item())
        assert action_scalar in range(5)
    finally:
        vec_env.close()


def test_dqn_smoke_train_updates_and_logs(tmp_path: Path) -> None:
    """Verify short CPU DQN smoke training updates weights and logs complete metrics."""
    cfg = _make_smoke_config("DQN", pbrs_enabled=False, total_timesteps=40)
    run_dir = tmp_path / cfg.experiment_id / "seed_100"
    manifest = run_single_seed(cfg=cfg, seed=100, run_dir=run_dir)

    assert manifest["run_status"] == "completed"
    ckpt_meta = json.loads(
        (run_dir / "checkpoints" / "final" / "checkpoint_meta.json").read_text(encoding="utf-8")
    )
    assert ckpt_meta["model_num_timesteps"] == 40
    assert ckpt_meta["model_n_updates"] > 0

    with (run_dir / TRAIN_EPISODES_FILENAME).open("r", encoding="utf-8") as handle:
        train_rows = list(csv.DictReader(handle))
    assert len(train_rows) >= 1
    for row in train_rows:
        assert math.isfinite(float(row["ep_r_env"]))
        assert float(row["ep_f_shaping"]) == 0.0
        assert float(row["ep_r_train"]) == float(row["ep_r_env"])
        assert row["outcome_label"] in {"collision", "offroad", "success"}

    with (run_dir / EVAL_EPISODES_FILENAME).open("r", encoding="utf-8") as handle:
        eval_rows = list(csv.DictReader(handle))
    with (run_dir / EVAL_SUMMARY_FILENAME).open("r", encoding="utf-8") as handle:
        summary_rows = list(csv.DictReader(handle))

    assert len(summary_rows) >= 2
    assert len(eval_rows) == len(summary_rows) * len(cfg.evaluation.eval_seeds)
    for row in summary_rows:
        rate_sum = (
            float(row["collision_rate"])
            + float(row["offroad_rate"])
            + float(row["success_rate"])
        )
        assert rate_sum == pytest.approx(1.0)


def test_ppo_smoke_train_updates_and_logs(tmp_path: Path) -> None:
    """Verify short CPU PPO smoke training updates policy and logs complete metrics."""
    cfg = _make_smoke_config("PPO", pbrs_enabled=False, total_timesteps=32)
    run_dir = tmp_path / cfg.experiment_id / "seed_100"
    manifest = run_single_seed(cfg=cfg, seed=100, run_dir=run_dir)

    assert manifest["run_status"] == "completed"
    ckpt_meta = json.loads(
        (run_dir / "checkpoints" / "final" / "checkpoint_meta.json").read_text(encoding="utf-8")
    )
    assert ckpt_meta["model_num_timesteps"] == 32
    assert ckpt_meta["model_n_updates"] > 0

    with (run_dir / TRAIN_EPISODES_FILENAME).open("r", encoding="utf-8") as handle:
        train_rows = list(csv.DictReader(handle))
    assert len(train_rows) >= 1
    for row in train_rows:
        assert math.isfinite(float(row["ep_r_env"]))
        assert float(row["ep_f_shaping"]) == 0.0
        assert row["outcome_label"] in {"collision", "offroad", "success"}

    with (run_dir / EVAL_SUMMARY_FILENAME).open("r", encoding="utf-8") as handle:
        summary_rows = list(csv.DictReader(handle))
    assert len(summary_rows) >= 2


@pytest.mark.parametrize("algorithm", ["DQN", "PPO"])
def test_save_load_and_deterministic_eval_cli(algorithm: str, tmp_path: Path) -> None:
    """Verify save/load preserves weights/optimizer and deterministic eval matches CLI."""
    cfg = _make_smoke_config(algorithm, pbrs_enabled=False, total_timesteps=16)
    if algorithm == "DQN":
        cfg.algorithm.hyperparameters["learning_starts"] = 4
    cfg.algorithm.hyperparameters["batch_size"] = 4

    vec_env = make_vec_env(cfg.environment, n_envs=1, base_seed=100)
    try:
        model = build_algorithm(cfg.algorithm, env=vec_env, seed=100)
        model.learn(total_timesteps=16)
    finally:
        vec_env.close()

    ckpt_mgr = CheckpointManager(run_dir=tmp_path / "run", save_replay_buffer=True)
    ckpt_meta = ckpt_mgr.save_checkpoint(model=model, timesteps=16, tag="final")
    ckpt_dir = Path(ckpt_meta["model_path"]).parent

    summary_before_a, rows_before_a = evaluate_policy_unshaped(
        model=model,
        env_config=cfg.environment,
        eval_seeds=cfg.evaluation.eval_seeds,
        eval_step=16,
        experiment_id=cfg.experiment_id,
        train_seed=100,
        deterministic=True,
    )
    summary_before_b, rows_before_b = evaluate_policy_unshaped(
        model=model,
        env_config=cfg.environment,
        eval_seeds=cfg.evaluation.eval_seeds,
        eval_step=16,
        experiment_id=cfg.experiment_id,
        train_seed=100,
        deterministic=True,
    )
    assert summary_before_a == summary_before_b
    assert rows_before_a == rows_before_b

    loaded_ckpt, _ = CheckpointManager.load_checkpoint(
        algo_cls=ALGORITHM_REGISTRY[algorithm],
        checkpoint_dir=ckpt_dir,
        env=None,
        load_replay_buffer=False,
        device="cpu",
    )
    loaded_direct = load_algorithm(algorithm=algorithm, path=ckpt_meta["model_path"], device="cpu")

    _assert_state_dicts_equal(model.policy.state_dict(), loaded_ckpt.policy.state_dict())
    _assert_state_dicts_equal(model.policy.state_dict(), loaded_direct.policy.state_dict())
    _assert_state_dicts_equal(
        model.policy.optimizer.state_dict(), loaded_ckpt.policy.optimizer.state_dict()
    )

    summary_after, rows_after = evaluate_policy_unshaped(
        model=loaded_ckpt,
        env_config=cfg.environment,
        eval_seeds=cfg.evaluation.eval_seeds,
        eval_step=16,
        experiment_id=cfg.experiment_id,
        train_seed=100,
        deterministic=True,
    )
    assert summary_after == summary_before_a
    assert rows_after == rows_before_a

    # Verify standalone src.evaluate CLI against the saved checkpoint.
    algo_yaml = tmp_path / "algo.yaml"
    algo_yaml.write_text(
        json.dumps(
            {
                "algorithm": cfg.algorithm.algorithm,
                "policy": cfg.algorithm.policy,
                "device": "cpu",
                "hyperparameters": cfg.algorithm.hyperparameters,
            }
        ),
        encoding="utf-8",
    )
    exp_yaml = tmp_path / "exp.yaml"
    save_resolved_config(
        {
            "experiment_id": cfg.experiment_id,
            "stage": "smoke",
            "environment_config_path": str(FAST_ENV_PATH),
            "algorithm_config_path": str(algo_yaml),
            "training": {
                "seeds": cfg.training.seeds,
                "total_timesteps": cfg.training.total_timesteps,
            },
            "evaluation": {
                "eval_seeds": cfg.evaluation.eval_seeds,
                "deterministic": True,
                "use_unshaped_reward": True,
            },
        },
        exp_yaml,
    )

    eval_out = tmp_path / "eval_cli"
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "src.evaluate",
            "--config",
            str(exp_yaml),
            "--checkpoint",
            str(ckpt_dir),
            "--train-seed",
            "100",
            "--eval-step",
            "16",
            "--out-dir",
            str(eval_out),
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout) == summary_before_a
    assert (eval_out / EVAL_EPISODES_FILENAME).exists()
    assert (eval_out / EVAL_SUMMARY_FILENAME).exists()


@pytest.mark.parametrize("algorithm", ["DQN", "PPO"])
def test_algorithms_with_pbrs_log_separated_rewards(algorithm: str, tmp_path: Path) -> None:
    """Verify PBRS training logs separated r_env, f_shaping, and r_train terms."""
    cfg = _make_smoke_config(algorithm, pbrs_enabled=True)
    run_dir = tmp_path / cfg.experiment_id / "seed_100"
    manifest = run_single_seed(cfg=cfg, seed=100, run_dir=run_dir)

    assert manifest["run_status"] == "completed"
    assert (run_dir / RUN_METADATA_FILENAME).exists()
    with (run_dir / TRAIN_EPISODES_FILENAME).open("r", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) >= 1
    assert any(abs(float(row["ep_f_shaping"])) > 1e-8 for row in rows)
    for row in rows:
        r_env = float(row["ep_r_env"])
        f_shaping = float(row["ep_f_shaping"])
        r_train = float(row["ep_r_train"])
        assert r_train == pytest.approx(r_env + f_shaping, abs=1e-7)
