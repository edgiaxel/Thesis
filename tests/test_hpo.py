"""Tests for Phase 4 multi-env seeding, behavior inspection, PBRS diagnostics, and Optuna HPO."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import optuna
import pytest
import yaml

from src.evaluation.behavior import evaluate_driving_behavior
from src.hpo import load_hpo_config, run_hpo_study, suggest_algorithm_hyperparameters
from src.rewards.diagnostics import audit_pbrs_live_rollout, audit_untrained_dqn_q_init
from src.utils.config import (
    REPO_ROOT,
    AlgorithmConfig,
    PBRSConfig,
    load_algorithm_config,
    load_environment_config,
)
from src.utils.seeding import derive_env_seeds

FAST_ENV_PATH = REPO_ROOT / "configs" / "environments" / "highway_fast_v0.yaml"
PBRS_CFG_PATH = REPO_ROOT / "configs" / "experiments" / "pbrs_speed_headway_exp.yaml"


def _dqn_search_space() -> dict[str, Any]:
    return {
        "learning_rate": {"low": 5e-5, "high": 1e-3, "log": True},
        "gamma": [0.90, 0.95, 0.99],
        "buffer_size": [64, 128],
        "learning_starts": [16, 32],
        "batch_size": [8, 16],
        "train_freq": [1, 4],
        "target_update_interval": [16, 32],
        "exploration_fraction": {"low": 0.1, "high": 0.5, "log": False},
        "exploration_final_eps": {"low": 0.01, "high": 0.1, "log": False},
        "net_arch": ["64x64", "128x128"],
    }


def _ppo_search_space() -> dict[str, Any]:
    return {
        "learning_rate": {"low": 5e-5, "high": 1e-3, "log": True},
        "gamma": [0.90, 0.95, 0.99],
        "n_steps": [16, 32],
        "batch_size": [8, 16],
        "n_epochs": [2, 4],
        "gae_lambda": {"low": 0.85, "high": 0.99, "log": False},
        "clip_range": {"low": 0.1, "high": 0.3, "log": False},
        "ent_coef": {"low": 1e-5, "high": 0.05, "log": True},
        "vf_coef": {"low": 0.25, "high": 1.0, "log": False},
        "max_grad_norm": [0.5, 1.0],
        "net_arch": ["64x64", "128x128"],
    }


def _write_hpo_yaml(
    path: Path,
    algorithm: str,
    pbrs_enabled: bool,
    train_seeds: list[int] | None = None,
    val_eval_seeds: list[int] | None = None,
    warmup_fraction: float = 0.40,
    search_space: dict[str, Any] | None = None,
) -> Path:
    payload = {
        "study_id": f"test_{algorithm.lower()}_{'pbrs' if pbrs_enabled else 'orig'}",
        "experiment_id": f"TEST_{algorithm}",
        "stage": "test_p4",
        "environment_config_path": str(FAST_ENV_PATH),
        "algorithm": algorithm,
        "policy": "MlpPolicy",
        "pbrs_config_path": str(PBRS_CFG_PATH),
        "reward_overrides": {"enabled": pbrs_enabled},
        "output_root": str(path.parent / "studies"),
        "hpo": {
            "n_trials": 2,
            "sampler_seed": 42,
            "pruner_n_startup_trials": 2,
            "pruner_warmup_fraction": warmup_fraction,
            "objective_mode": "option_a_raw_return",
            "crash_penalty_beta": 0.0,
            "trial_timesteps": 64,
            "eval_freq": 32,
            "n_envs": 1,
            "use_subproc": False,
            "device": "cpu",
            "train_seeds": train_seeds if train_seeds is not None else [200],
            "val_eval_seeds": val_eval_seeds if val_eval_seeds is not None else [300, 301],
        },
        "search_space": (
            search_space
            if search_space is not None
            else (_dqn_search_space() if algorithm == "DQN" else _ppo_search_space())
        ),
    }
    path.write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")
    return path


def test_derive_env_seeds_single_and_disjoint_multi_env() -> None:
    """Single env keeps base seed; multi-env scales seeds to stay disjoint across runs."""
    assert derive_env_seeds(100, 1) == [100]
    assert derive_env_seeds(1000, 1) == [1000]

    s100 = derive_env_seeds(100, 4)
    s101 = derive_env_seeds(101, 4)
    assert len(s100) == 4 and len(set(s100)) == 4
    assert set(s100).isdisjoint(set(s101))

    s1000 = derive_env_seeds(1000, 4)
    s1001 = derive_env_seeds(1001, 4)
    assert set(s1000).isdisjoint(set(s1001))


def test_evaluate_driving_behavior_random_baseline() -> None:
    """Random driving behavior inspection reports exact outcome conservation and stats."""
    env_cfg = load_environment_config(FAST_ENV_PATH)
    report = evaluate_driving_behavior(
        model=None,
        env_config=env_cfg,
        eval_seeds=[4000, 4001],
        random_policy=True,
        policy_seed=42,
    )
    assert report["env_id"] == "highway-fast-v0"
    assert report["n_episodes"] == 2
    total_outcome = report["collision_rate"] + report["offroad_rate"] + report["success_rate"]
    assert total_outcome == pytest.approx(1.0)
    assert abs(sum(report["action_fractions"].values()) - 1.0) < 1e-6
    assert 0.0 <= report["lane_change_action_rate"] <= 1.0
    assert report["actual_lane_changes_per_ep"] >= 0.0
    assert 0.0 <= report["clear_lane_fraction"] <= 1.0


def test_audit_pbrs_live_rollout_and_q_init() -> None:
    """Live PBRS rollout audit enforces zero terminal potential and measures occlusion."""
    env_cfg = load_environment_config(FAST_ENV_PATH)
    pbrs_cfg = PBRSConfig(enabled=True, gamma_shaping=0.99)
    rollout = audit_pbrs_live_rollout(
        env_config=env_cfg,
        pbrs_config=pbrs_cfg,
        eval_seeds=[4000, 4001, 4002],
        model=None,
        policy_seed=7,
    )
    assert rollout["max_step_additive_error"] < 1e-9
    assert rollout["terminated_phi_next_nonzero_count"] == 0
    assert 0.0 <= rollout["occlusion_drop_rate"] <= 1.0
    assert rollout["phi_discrepancy_mean"] >= 0.0

    algo_cfg = AlgorithmConfig(
        algorithm="DQN",
        device="cpu",
        hyperparameters={"gamma": 0.99, "buffer_size": 128, "learning_starts": 16},
    )
    q_audit = audit_untrained_dqn_q_init(
        env_config=env_cfg,
        algo_config=algo_cfg,
        pbrs_config=pbrs_cfg,
        eval_seeds=[4000],
        seed=100,
    )
    assert q_audit["n_steps"] > 0
    assert q_audit["phi_mean"] >= 0.0


def test_hpo_validation_guards(tmp_path: Path) -> None:
    """Reject held-out seed overlap, PBRS parameters in search space, and short warmup."""
    bad_train = _write_hpo_yaml(tmp_path / "bad_train.yaml", "DQN", False, train_seeds=[1000])
    with pytest.raises(ValueError, match="main_test_target_n20"):
        load_hpo_config(bad_train)

    bad_train_b3 = _write_hpo_yaml(tmp_path / "bad_train_b3.yaml", "DQN", False, train_seeds=[1015])
    with pytest.raises(ValueError, match="main_test_target_n20"):
        load_hpo_config(bad_train_b3)

    bad_eval = _write_hpo_yaml(tmp_path / "bad_eval.yaml", "DQN", False, val_eval_seeds=[5000])
    with pytest.raises(ValueError, match="main_eval"):
        load_hpo_config(bad_eval)

    bad_final_eval = _write_hpo_yaml(tmp_path / "bad_final_eval.yaml", "DQN", False, val_eval_seeds=[6000])
    with pytest.raises(ValueError, match="main_eval"):
        load_hpo_config(bad_final_eval)

    bad_self = _write_hpo_yaml(
        tmp_path / "bad_self.yaml", "DQN", False, train_seeds=[300], val_eval_seeds=[300, 301]
    )
    with pytest.raises(ValueError, match="val_eval_seeds"):
        load_hpo_config(bad_self)

    bad_warmup = _write_hpo_yaml(tmp_path / "bad_warmup.yaml", "PPO", False, warmup_fraction=0.25)
    with pytest.raises(ValueError, match="pruner_warmup_fraction"):
        load_hpo_config(bad_warmup)

    bad_space = _dqn_search_space()
    bad_space["alpha"] = [0.5, 1.0]
    bad_pbrs = _write_hpo_yaml(tmp_path / "bad_pbrs.yaml", "DQN", True, search_space=bad_space)
    with pytest.raises(ValueError, match="frozen outside Optuna"):
        load_hpo_config(bad_pbrs)


def test_hpo_hyperparameter_constraints() -> None:
    """Sampled DQN and PPO hyperparameters satisfy SB3 batch and buffer constraints."""
    study = optuna.create_study(direction="maximize")
    for _ in range(5):
        dqn_trial = study.ask()
        dqn_hp = suggest_algorithm_hyperparameters(
            dqn_trial,
            "DQN",
            _dqn_search_space(),
            n_envs=4,
            trial_timesteps=20000,
        )
        assert dqn_hp["batch_size"] <= dqn_hp["learning_starts"] <= dqn_hp["buffer_size"]
        assert dqn_hp["gradient_steps"] == 1
        study.tell(dqn_trial, 1.0)

        ppo_trial = study.ask()
        ppo_hp = suggest_algorithm_hyperparameters(
            ppo_trial,
            "PPO",
            _ppo_search_space(),
            n_envs=4,
            trial_timesteps=20000,
        )
        assert (4 * ppo_hp["n_steps"]) % ppo_hp["batch_size"] == 0
        study.tell(ppo_trial, 1.0)


@pytest.mark.parametrize(
    ("algorithm", "pbrs_enabled"),
    [("DQN", True), ("PPO", False)],
)
def test_hpo_smoke_study_end_to_end(
    tmp_path: Path,
    algorithm: str,
    pbrs_enabled: bool,
) -> None:
    """Two-trial smoke studies produce valid SQLite, CSV, JSON, and loadable YAML configs."""
    cfg_path = _write_hpo_yaml(tmp_path / f"{algorithm}.yaml", algorithm, pbrs_enabled)
    hpo_cfg = load_hpo_config(cfg_path)
    out_root = tmp_path / "out"
    result = run_hpo_study(hpo_cfg, out_dir_override=out_root)

    study_dir = out_root / hpo_cfg.study_id
    assert (study_dir / "optuna_study.db").exists()
    assert (study_dir / "resolved_hpo_config.yaml").exists()
    assert (study_dir / "trials.csv").exists()
    assert (study_dir / "best_trial.json").exists()
    assert (study_dir / "best_algorithm_config.yaml").exists()
    assert result["n_trials_total"] == 2
    assert result["n_trials_complete"] >= 1

    with (study_dir / "trials.csv").open("r", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 2
    for row in rows:
        if pbrs_enabled:
            assert float(row["gamma_shaping"]) == pytest.approx(float(row["gamma_algo"]))
        else:
            assert row["gamma_shaping"] == ""

    loaded_algo = load_algorithm_config(study_dir / "best_algorithm_config.yaml")
    assert loaded_algo.algorithm == algorithm
    assert loaded_algo.hpo_study_id == hpo_cfg.study_id
    assert loaded_algo.best_trial_id == result["best_trial_id"]
    best_json = json.loads((study_dir / "best_trial.json").read_text(encoding="utf-8"))
    assert best_json["best_trial_id"] is not None


def test_main_hpo_configs_match_pass3_protocol() -> None:
    """All four main HPO YAML configs enforce Pass 3 seed, warmup, and search-space bounds."""
    for rel in (
        "configs/main/hpo_e03_dqn_orig.yaml",
        "configs/main/hpo_e04_dqn_pbrs.yaml",
        "configs/main/hpo_e07_ppo_orig.yaml",
        "configs/main/hpo_e08_ppo_pbrs.yaml",
    ):
        cfg = load_hpo_config(REPO_ROOT / rel)
        assert cfg.hpo.n_trials == 30
        assert cfg.hpo.pruner_n_startup_trials == 10
        assert cfg.hpo.pruner_warmup_fraction == pytest.approx(0.60)
        assert cfg.hpo.train_seeds == [200, 201]
        assert cfg.hpo.val_eval_seeds == list(range(300, 320))
        if cfg.algorithm == "DQN":
            assert cfg.search_space["train_freq"] == [1, 2, 4]
            assert cfg.search_space["buffer_size"] == [10000, 20000, 50000]
        else:
            assert float(cfg.search_space["ent_coef"]["low"]) == pytest.approx(1e-3)


def test_multi_seed_hpo_skips_secondary_periodic_eval_and_accumulates_resume_time(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Secondary HPO seed skips intermediate callback eval and resumed studies sum prior duration."""
    import src.hpo as hpo_mod

    eval_calls: list[tuple[int, int]] = []
    orig_eval = hpo_mod.evaluate_policy_unshaped

    def _spy_eval(*args: Any, **kwargs: Any) -> Any:
        eval_calls.append((int(kwargs["train_seed"]), int(kwargs["eval_step"])))
        return orig_eval(*args, **kwargs)

    monkeypatch.setattr(hpo_mod, "evaluate_policy_unshaped", _spy_eval)
    cfg_path = _write_hpo_yaml(
        tmp_path / "ppo_2seed.yaml",
        "PPO",
        False,
        train_seeds=[200, 201],
        val_eval_seeds=[300],
    )
    hpo_cfg = load_hpo_config(cfg_path)
    out_root = tmp_path / "out_2seed"

    res_1 = run_hpo_study(hpo_cfg, n_trials_override=1, out_dir_override=out_root)
    assert res_1["n_trials_total"] == 1
    assert res_1["n_trials_complete"] == 1
    # Trial 0 with total=64, eval_freq=32: seed 200 evaluates step=32 and step=64; seed 201 skips 32 and only evaluates step=64.
    assert len(eval_calls) == 3

    res_2 = run_hpo_study(hpo_cfg, n_trials_override=2, out_dir_override=out_root)
    assert res_2["n_trials_total"] == 2
    assert res_2["n_trials_complete"] == 2
    assert res_2["hpo_wall_clock_sec"] >= res_2["session_wall_clock_sec"]
