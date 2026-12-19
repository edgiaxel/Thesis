"""Stage 3.6 tests for experiment IDs, metadata, resumability, and reproducibility."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import numpy as np
import pytest
import torch
import yaml

from src.algorithms.factory import ALGORITHM_REGISTRY, build_algorithm
from src.environments.factory import make_vec_env
from src.evaluation.analysis import aggregate_experiment_runs
from src.evaluation.evaluator import evaluate_policy_unshaped
from src.train import (
    ThesisTrainingCallback,
    create_planned_manifest,
    resolve_run_dir,
    run_single_seed,
)
from src.utils.checkpoints import CheckpointManager
from src.utils.config import (
    EXPECTED_MAIN_EXPERIMENT_IDS,
    REPO_ROOT,
    AlgorithmConfig,
    EvaluationConfig,
    ExperimentConfig,
    PBRSConfig,
    TrainingConfig,
    load_environment_config,
    load_experiment_matrix,
)
from src.utils.logging_schema import (
    EVAL_EPISODE_COLUMNS,
    EVAL_EPISODES_FILENAME,
    EVAL_SUMMARY_COLUMNS,
    EVAL_SUMMARY_FILENAME,
    RAW_RUN_ARTIFACTS,
    RESOLVED_CONFIG_FILENAME,
    RUN_METADATA_FILENAME,
    TRAIN_EPISODE_COLUMNS,
    TRAIN_EPISODES_FILENAME,
)
from src.utils.metadata import read_run_metadata

FAST_ENV_PATH = REPO_ROOT / "configs" / "environments" / "highway_fast_v0.yaml"


def _make_repro_config(
    algorithm: str,
    total_timesteps: int,
    eval_freq: int,
    checkpoint_freq: int,
) -> ExperimentConfig:
    env_cfg = load_environment_config(FAST_ENV_PATH)
    if algorithm == "DQN":
        hp: dict[str, Any] = {
            "learning_rate": 1e-4,
            "buffer_size": 128,
            "learning_starts": 8,
            "batch_size": 8,
            "tau": 1.0,
            "gamma": 0.99,
            "train_freq": 1,
            "gradient_steps": 1,
            "n_steps": 1,
            "target_update_interval": 16,
            "exploration_fraction": 0.5,
            "exploration_initial_eps": 1.0,
            "exploration_final_eps": 0.1,
            "max_grad_norm": 10.0,
        }
    elif algorithm == "PPO":
        hp = {
            "learning_rate": 3e-4,
            "n_steps": 16,
            "batch_size": 8,
            "n_epochs": 2,
            "gamma": 0.99,
            "gae_lambda": 0.95,
            "clip_range": 0.2,
            "normalize_advantage": True,
            "ent_coef": 0.0,
            "vf_coef": 0.5,
            "max_grad_norm": 0.5,
        }
    else:
        raise ValueError(f"Unsupported algorithm {algorithm}")

    return ExperimentConfig(
        experiment_id=f"E_REPRO_{algorithm}",
        stage="stage_3_6_test",
        environment=env_cfg,
        algorithm=AlgorithmConfig(
            algorithm=algorithm,
            policy="MlpPolicy",
            device="cpu",
            role="stage_3_6_repro",
            hyperparameters=hp,
        ),
        reward=PBRSConfig(enabled=False),
        training=TrainingConfig(
            seeds=[100],
            total_timesteps=total_timesteps,
            n_envs=1,
            use_subproc=False,
            eval_freq=eval_freq,
            checkpoint_freq=checkpoint_freq,
            save_replay_buffer=True,
        ),
        evaluation=EvaluationConfig(
            eval_seeds=[4000, 4001],
            deterministic=True,
            use_unshaped_reward=True,
        ),
    )


def _read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def test_experiment_matrix_e01_e08_and_disjoint_seed_partitions() -> None:
    """Verify E01-E08 registry covers 2x2x2 matrix and all seed partitions stay disjoint."""
    matrix = load_experiment_matrix()
    ids = tuple(item["experiment_id"] for item in matrix["conditions"])
    assert ids == EXPECTED_MAIN_EXPERIMENT_IDS
    frozen = matrix["frozen_protocol"]
    assert frozen["main_seed_count"] == 20
    assert len(frozen["main_seeds"]) == 20
    assert frozen["periodic_eval_seeds"] == list(range(5000, 5020))
    assert frozen["final_eval_seeds"] == list(range(6000, 6030))
    assert set(frozen["periodic_eval_seeds"]).isdisjoint(set(frozen["final_eval_seeds"]))
    assert frozen["threshold_tau_r"] == pytest.approx(23.0)
    assert frozen["hpo_n_trials"] == 30
    assert frozen["hpo_pruner_n_startup_trials"] == 10
    assert frozen["hpo_pruner_warmup_fraction"] == pytest.approx(0.60)
    assert frozen["hpo_train_seeds"] == [200, 201]


def test_planned_to_completed_metadata_and_config_serialization(tmp_path: Path) -> None:
    """Verify planned manifest creation, config serialization, and completed CSV contracts."""
    cfg = _make_repro_config("DQN", total_timesteps=36, eval_freq=18, checkpoint_freq=36)
    run_dir = tmp_path / cfg.experiment_id / "seed_100"

    meta_path = create_planned_manifest(cfg=cfg, seed=100, run_dir=run_dir)
    planned = read_run_metadata(meta_path)
    assert planned["run_status"] == "planned"
    assert planned["attempt_index"] == 1
    assert len(planned["config_sha256"]) == 64
    assert planned["run_id"].startswith("E_REPRO_DQN_seed100_a01_")
    assert planned["raw_artifacts"] == list(RAW_RUN_ARTIFACTS)
    assert (run_dir / RESOLVED_CONFIG_FILENAME).exists()

    completed = run_single_seed(cfg=cfg, seed=100, run_dir=run_dir)
    assert completed["run_status"] == "completed"
    assert completed["attempt_index"] == 1
    assert completed["config_sha256"] == planned["config_sha256"]
    assert completed["system"]["packages"]["stable-baselines3"] == "2.9.2"
    assert isinstance(completed["system"]["git"]["commit_sha"], str)

    resolved_yaml = yaml.safe_load((run_dir / RESOLVED_CONFIG_FILENAME).read_text(encoding="utf-8"))
    assert resolved_yaml["experiment_id"] == cfg.experiment_id
    assert resolved_yaml["training"]["total_timesteps"] == 36

    train_cols, train_rows = _read_csv(run_dir / TRAIN_EPISODES_FILENAME)
    eval_ep_cols, eval_ep_rows = _read_csv(run_dir / EVAL_EPISODES_FILENAME)
    eval_sum_cols, eval_sum_rows = _read_csv(run_dir / EVAL_SUMMARY_FILENAME)
    assert tuple(train_cols) == TRAIN_EPISODE_COLUMNS
    assert tuple(eval_ep_cols) == EVAL_EPISODE_COLUMNS
    assert tuple(eval_sum_cols) == EVAL_SUMMARY_COLUMNS
    assert len(train_rows) >= 1
    assert len(eval_sum_rows) == 2
    assert len(eval_ep_rows) == 4


def test_sb3_resumable_state_inventory_dqn_and_ppo(tmp_path: Path) -> None:
    """Verify exact state saved/restored vs omitted for SB3 DQN and PPO checkpoints."""
    dqn_cfg = _make_repro_config("DQN", total_timesteps=20, eval_freq=20, checkpoint_freq=20)
    dqn_env = make_vec_env(dqn_cfg.environment, n_envs=1, base_seed=100)
    try:
        dqn_model = build_algorithm(dqn_cfg.algorithm, env=dqn_env, seed=100)
        dqn_model.learn(total_timesteps=20)
        dqn_mgr = CheckpointManager(run_dir=tmp_path / "dqn_run", save_replay_buffer=True)
        dqn_meta = dqn_mgr.save_checkpoint(model=dqn_model, timesteps=20, tag="step_0000020")
        assert dqn_meta["weights_and_optimizer_saved"] is True
        assert dqn_meta["replay_buffer_saved"] is True
        assert dqn_meta["env_and_rng_state_saved"] is False
        assert dqn_meta["resumability_level"] == "continuation_with_replay_buffer"
        assert dqn_meta["model_num_timesteps"] == 20
        assert dqn_meta["model_n_updates"] > 0

        ckpt_dir = Path(dqn_meta["model_path"]).parent
        dqn_loaded, _ = CheckpointManager.load_checkpoint(
            algo_cls=ALGORITHM_REGISTRY["DQN"],
            checkpoint_dir=ckpt_dir,
            env=dqn_env,
            load_replay_buffer=True,
            device="cpu",
        )
        assert dqn_loaded.num_timesteps == 20
        assert dqn_loaded._n_updates == dqn_model._n_updates
        assert dqn_loaded.exploration_rate == pytest.approx(dqn_model.exploration_rate)
        assert dqn_loaded.replay_buffer.size() == 20
        for name, param in dqn_model.q_net_target.state_dict().items():
            assert torch.equal(param, dqn_loaded.q_net_target.state_dict()[name])

        dqn_no_buf, _ = CheckpointManager.load_checkpoint(
            algo_cls=ALGORITHM_REGISTRY["DQN"],
            checkpoint_dir=ckpt_dir,
            env=dqn_env,
            load_replay_buffer=False,
            device="cpu",
        )
        assert dqn_no_buf.replay_buffer.size() == 0
    finally:
        dqn_env.close()

    ppo_cfg = _make_repro_config("PPO", total_timesteps=16, eval_freq=16, checkpoint_freq=16)
    ppo_env = make_vec_env(ppo_cfg.environment, n_envs=1, base_seed=100)
    try:
        ppo_model = build_algorithm(ppo_cfg.algorithm, env=ppo_env, seed=100)
        ppo_model.learn(total_timesteps=16)
        ppo_mgr = CheckpointManager(run_dir=tmp_path / "ppo_run", save_replay_buffer=True)
        ppo_meta = ppo_mgr.save_checkpoint(model=ppo_model, timesteps=16, tag="step_0000016")
        assert ppo_meta["weights_and_optimizer_saved"] is True
        assert ppo_meta["replay_buffer_saved"] is False
        assert ppo_meta["env_and_rng_state_saved"] is False
        assert ppo_meta["resumability_level"] == "continuation_weights_optimizer_only"
        assert ppo_meta["model_num_timesteps"] == 16

        ppo_loaded, _ = CheckpointManager.load_checkpoint(
            algo_cls=ALGORITHM_REGISTRY["PPO"],
            checkpoint_dir=Path(ppo_meta["model_path"]).parent,
            env=ppo_env,
            load_replay_buffer=False,
            device="cpu",
        )
        assert ppo_loaded.num_timesteps == 16
        assert ppo_loaded._n_updates == ppo_model._n_updates
        for name, param in ppo_model.policy.state_dict().items():
            assert torch.equal(param, ppo_loaded.policy.state_dict()[name])
    finally:
        ppo_env.close()


@pytest.mark.parametrize(
    ("algorithm", "total_steps", "interrupt_at"),
    [("DQN", 40, 20), ("PPO", 32, 16)],
)
def test_interrupted_run_and_resume_continuation(
    algorithm: str,
    total_steps: int,
    interrupt_at: int,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify KeyboardInterrupt emergency save and non-doubled resume continuation."""
    half = interrupt_at
    cfg = _make_repro_config(
        algorithm=algorithm,
        total_timesteps=total_steps,
        eval_freq=half,
        checkpoint_freq=half,
    )
    orig_on_step = ThesisTrainingCallback._on_step

    def _interrupting_on_step(self: ThesisTrainingCallback) -> bool:
        keep_going = orig_on_step(self)
        if int(self.num_timesteps) >= interrupt_at:
            raise KeyboardInterrupt("Simulated user interrupt")
        return keep_going

    monkeypatch.setattr(ThesisTrainingCallback, "_on_step", _interrupting_on_step)
    run_dir, attempt_1, _ = resolve_run_dir(tmp_path, cfg.experiment_id, seed=100)
    assert attempt_1 == 1

    with pytest.raises(KeyboardInterrupt):
        run_single_seed(cfg=cfg, seed=100, run_dir=run_dir)

    interrupted_meta = read_run_metadata(run_dir / RUN_METADATA_FILENAME)
    assert interrupted_meta["run_status"] == "interrupted"
    assert interrupted_meta["attempt_index"] == 1
    interrupted_ckpt = run_dir / "checkpoints" / "interrupted"
    assert (interrupted_ckpt / "model.zip").exists()
    if algorithm == "DQN":
        assert (interrupted_ckpt / "replay_buffer.pkl").exists()

    ckpt_mgr = CheckpointManager(run_dir=run_dir)
    assert ckpt_mgr.latest_checkpoint(include_final=False) == interrupted_ckpt

    monkeypatch.undo()
    resume_dir, attempt_2, restarted_from = resolve_run_dir(
        tmp_path, cfg.experiment_id, seed=100, resume_from=interrupted_ckpt
    )
    assert resume_dir == run_dir
    assert attempt_2 == 2
    assert restarted_from is None

    resumed_meta = run_single_seed(
        cfg=cfg,
        seed=100,
        run_dir=resume_dir,
        resume_from=interrupted_ckpt,
        attempt_index=attempt_2,
    )
    assert resumed_meta["run_status"] == "completed"
    assert resumed_meta["attempt_index"] == 2
    assert resumed_meta["resumed_from"] == str(interrupted_ckpt)
    assert len(resumed_meta["attempt_history"]) == 1
    assert resumed_meta["attempt_history"][0]["run_status"] == "interrupted"

    final_ckpt_meta = json.loads(
        (run_dir / "checkpoints" / "final" / "checkpoint_meta.json").read_text(encoding="utf-8")
    )
    assert final_ckpt_meta["model_num_timesteps"] == total_steps

    _, train_rows = _read_csv(run_dir / TRAIN_EPISODES_FILENAME)
    episodes = [int(row["episode"]) for row in train_rows]
    assert episodes == list(range(1, len(episodes) + 1))


def test_failed_nan_and_duplicate_restart_protection(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify failed_nan logging, overwrite refusal, and numbered restart attempts."""
    nan_cfg = _make_repro_config("PPO", total_timesteps=32, eval_freq=16, checkpoint_freq=32)
    nan_cfg.experiment_id = "E_NAN_TEST"

    def _raise_nan(self: ThesisTrainingCallback) -> bool:
        raise FloatingPointError("Injected gradient NaN")

    monkeypatch.setattr(ThesisTrainingCallback, "_on_step", _raise_nan)
    nan_dir = tmp_path / nan_cfg.experiment_id / "seed_100"
    with pytest.raises(FloatingPointError):
        run_single_seed(cfg=nan_cfg, seed=100, run_dir=nan_dir)
    nan_meta = read_run_metadata(nan_dir / RUN_METADATA_FILENAME)
    assert nan_meta["run_status"] == "failed_nan"
    assert "Injected gradient NaN" in nan_meta["notes"]
    monkeypatch.undo()

    # Completed run cannot be overwritten silently, and --allow-restart allocates attempt_02.
    cfg = _make_repro_config("DQN", total_timesteps=36, eval_freq=18, checkpoint_freq=36)
    first_dir, attempt_1, _ = resolve_run_dir(tmp_path, cfg.experiment_id, seed=100)
    first_meta = run_single_seed(cfg=cfg, seed=100, run_dir=first_dir, attempt_index=attempt_1)

    with pytest.raises(FileExistsError):
        resolve_run_dir(tmp_path, cfg.experiment_id, seed=100, allow_restart=False)
    with pytest.raises(FileExistsError):
        run_single_seed(cfg=cfg, seed=100, run_dir=first_dir)
    assert read_run_metadata(first_dir / RUN_METADATA_FILENAME)["run_id"] == first_meta["run_id"]

    second_dir, attempt_2, restarted_from = resolve_run_dir(
        tmp_path, cfg.experiment_id, seed=100, allow_restart=True
    )
    assert second_dir == tmp_path / cfg.experiment_id / "seed_100_attempt_02"
    assert attempt_2 == 2
    assert restarted_from == str(first_dir)

    second_meta = run_single_seed(
        cfg=cfg,
        seed=100,
        run_dir=second_dir,
        attempt_index=attempt_2,
        restarted_from=restarted_from,
    )
    assert second_meta["run_id"] != first_meta["run_id"]
    assert second_meta["attempt_index"] == 2
    assert second_meta["restarted_from"] == str(first_dir)

    per_seed_df, _ = aggregate_experiment_runs(tmp_path)
    repro_rows = per_seed_df[per_seed_df["experiment_id"] == cfg.experiment_id]
    assert len(repro_rows) == 2
    assert set(repro_rows["attempt_index"]) == {1, 2}
    assert repro_rows["run_id"].nunique() == 2


@pytest.mark.parametrize(
    ("algorithm", "total_steps", "half_steps"),
    [("DQN", 36, 18), ("PPO", 32, 16)],
)
def test_short_configuration_reproducibility(
    algorithm: str, total_steps: int, half_steps: int, tmp_path: Path
) -> None:
    """Verify two independent fixed-seed CPU runs produce identical trajectories and models."""
    cfg = _make_repro_config(
        algorithm=algorithm,
        total_timesteps=total_steps,
        eval_freq=half_steps,
        checkpoint_freq=total_steps,
    )
    dir_a = tmp_path / "run_a" / cfg.experiment_id / "seed_100"
    dir_b = tmp_path / "run_b" / cfg.experiment_id / "seed_100"

    meta_a = run_single_seed(cfg=cfg, seed=100, run_dir=dir_a)
    meta_b = run_single_seed(cfg=cfg, seed=100, run_dir=dir_b)
    assert meta_a["config_sha256"] == meta_b["config_sha256"]

    _, train_a = _read_csv(dir_a / TRAIN_EPISODES_FILENAME)
    _, train_b = _read_csv(dir_b / TRAIN_EPISODES_FILENAME)
    assert len(train_a) == len(train_b) >= 1
    for row_a, row_b in zip(train_a, train_b):
        comparable_a = {k: v for k, v in row_a.items() if k != "wall_clock_sec"}
        comparable_b = {k: v for k, v in row_b.items() if k != "wall_clock_sec"}
        assert comparable_a == comparable_b

    _, eval_ep_a = _read_csv(dir_a / EVAL_EPISODES_FILENAME)
    _, eval_ep_b = _read_csv(dir_b / EVAL_EPISODES_FILENAME)
    _, eval_sum_a = _read_csv(dir_a / EVAL_SUMMARY_FILENAME)
    _, eval_sum_b = _read_csv(dir_b / EVAL_SUMMARY_FILENAME)
    assert eval_ep_a == eval_ep_b
    assert eval_sum_a == eval_sum_b

    model_a, _ = CheckpointManager.load_checkpoint(
        ALGORITHM_REGISTRY[algorithm], dir_a / "checkpoints" / "final", device="cpu"
    )
    model_b, _ = CheckpointManager.load_checkpoint(
        ALGORITHM_REGISTRY[algorithm], dir_b / "checkpoints" / "final", device="cpu"
    )
    probe_obs = np.zeros((5, 5), dtype=np.float32)
    probe_obs[0, 0] = 1.0
    probe_obs[0, 3] = 25.0 / 80.0
    act_a, _ = model_a.predict(probe_obs, deterministic=True)
    act_b, _ = model_b.predict(probe_obs, deterministic=True)
    assert int(np.asarray(act_a).item()) == int(np.asarray(act_b).item())


@pytest.mark.parametrize("algorithm", ["DQN", "PPO"])
def test_final_eval_summary_matches_saved_final_checkpoint_parity(
    algorithm: str, tmp_path: Path
) -> None:
    """Verify final eval_summary row matches reloaded checkpoints/final weights after last train()."""
    if algorithm == "DQN":
        cfg = _make_repro_config("DQN", total_timesteps=40, eval_freq=20, checkpoint_freq=20)
        cfg.algorithm.hyperparameters["train_freq"] = 4
        cfg.algorithm.hyperparameters["gradient_steps"] = 4
        cfg.algorithm.hyperparameters["learning_starts"] = 8
    else:
        cfg = _make_repro_config("PPO", total_timesteps=32, eval_freq=16, checkpoint_freq=16)

    run_dir = tmp_path / cfg.experiment_id / "seed_100"
    manifest = run_single_seed(cfg=cfg, seed=100, run_dir=run_dir)
    assert manifest["run_status"] == "completed"

    _, eval_sum_rows = _read_csv(run_dir / EVAL_SUMMARY_FILENAME)
    last_eval = eval_sum_rows[-1]
    assert int(last_eval["eval_step"]) == cfg.training.total_timesteps

    model, _ = CheckpointManager.load_checkpoint(
        algo_cls=ALGORITHM_REGISTRY[algorithm],
        checkpoint_dir=run_dir / "checkpoints" / "final",
        device="cpu",
    )
    standalone_summary, _ = evaluate_policy_unshaped(
        model=model,
        env_config=cfg.environment,
        eval_seeds=cfg.evaluation.eval_seeds,
        eval_step=int(last_eval["eval_step"]),
        experiment_id=cfg.experiment_id,
        train_seed=100,
        deterministic=cfg.evaluation.deterministic,
    )
    for metric in (
        "mean_return_raw",
        "collision_rate",
        "offroad_rate",
        "success_rate",
        "step_weighted_mean_speed_mps",
    ):
        assert float(standalone_summary[metric]) == pytest.approx(
            float(last_eval[metric]), abs=1e-12
        )


def test_bootstrap_contrast_and_did_ci_calculations() -> None:
    """Verify two-group contrast and DiD bootstrap CI helpers compute exact estimates and bounds."""
    from src.evaluation.analysis import bootstrap_contrast_ci, bootstrap_did_ci

    pbrs_opt = [22.0, 23.0, 24.0, 25.0]
    orig_opt = [19.0, 20.0, 21.0, 22.0]
    pbrs_fix = [20.0, 21.0, 22.0, 23.0]
    orig_fix = [19.5, 20.5, 21.5, 22.5]

    contrast = bootstrap_contrast_ci(pbrs_opt, orig_opt, n_boot=500, seed=7)
    assert contrast["estimate"] == pytest.approx(3.0, abs=1e-12)
    assert contrast["ci_low"] <= contrast["estimate"] <= contrast["ci_high"]
    assert contrast["ci_low"] > 0.0

    did = bootstrap_did_ci(pbrs_opt, orig_opt, pbrs_fix, orig_fix, n_boot=500, seed=7)
    assert did["delta_high"] == pytest.approx(3.0, abs=1e-12)
    assert did["delta_low"] == pytest.approx(0.5, abs=1e-12)
    assert did["estimate"] == pytest.approx(2.5, abs=1e-12)
    assert did["ci_low"] <= did["estimate"] <= did["ci_high"]


def test_evaluation_config_disjoint_and_cli_seed_set(tmp_path: Path) -> None:
    """Verify final_eval_seeds disjointness guard and src.evaluate --seed-set routing."""
    import subprocess
    import sys

    from src.utils.config import save_resolved_config, validate_experiment_config

    bad_cfg = _make_repro_config("PPO", total_timesteps=16, eval_freq=16, checkpoint_freq=16)
    bad_cfg.evaluation.final_eval_seeds = [4000, 6000]
    with pytest.raises(ValueError, match="overlaps"):
        validate_experiment_config(bad_cfg)

    env_cfg = bad_cfg.environment
    vec_env = make_vec_env(env_cfg, n_envs=1, base_seed=100)
    try:
        model = build_algorithm(bad_cfg.algorithm, env=vec_env, seed=100)
    finally:
        vec_env.close()
    ckpt_mgr = CheckpointManager(run_dir=tmp_path / "run", save_replay_buffer=False)
    ckpt_meta = ckpt_mgr.save_checkpoint(model=model, timesteps=16, tag="final")
    ckpt_dir = Path(ckpt_meta["model_path"]).parent

    algo_yaml = tmp_path / "algo.yaml"
    algo_yaml.write_text(
        yaml.safe_dump(
            {
                "algorithm": "PPO",
                "policy": "MlpPolicy",
                "device": "cpu",
                "hyperparameters": bad_cfg.algorithm.hyperparameters,
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    exp_yaml = tmp_path / "exp.yaml"
    save_resolved_config(
        {
            "experiment_id": "E_EVAL_SPLIT",
            "stage": "main",
            "environment_config_path": str(FAST_ENV_PATH),
            "algorithm_config_path": str(algo_yaml),
            "training": {"seeds": [100], "total_timesteps": 16},
            "evaluation": {
                "eval_seeds": [4000],
                "final_eval_seeds": [6000, 6001],
                "deterministic": True,
                "use_unshaped_reward": True,
            },
        },
        exp_yaml,
    )

    out_final = tmp_path / "out_final"
    proc_final = subprocess.run(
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
            "--out-dir",
            str(out_final),
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_final.returncode == 0, proc_final.stderr
    assert json.loads(proc_final.stdout)["n_episodes"] == 2
    _, ep_rows_final = _read_csv(out_final / EVAL_EPISODES_FILENAME)
    assert [int(r["eval_seed"]) for r in ep_rows_final] == [6000, 6001]

    proc_periodic = subprocess.run(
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
            "--seed-set",
            "periodic",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_periodic.returncode == 0, proc_periodic.stderr
    assert json.loads(proc_periodic.stdout)["n_episodes"] == 1


def test_optuna_best_trial_id_auto_inheritance_and_gamma_parity(tmp_path: Path) -> None:
    """Verify Optuna main configs inherit best_trial_id and propagate gamma_shaping cleanly."""
    from src.utils.config import load_experiment_config, save_resolved_config

    algo_yaml = tmp_path / "best_algorithm_config.yaml"
    algo_yaml.write_text(
        yaml.safe_dump(
            {
                "algorithm": "DQN",
                "policy": "MlpPolicy",
                "device": "cpu",
                "role": "optuna_best_E04_DQN_PBRS_HPO_trial_7",
                "hpo_study_id": "E04_DQN_PBRS_HPO",
                "best_trial_id": 7,
                "hyperparameters": {
                    "learning_rate": 3e-4,
                    "gamma": 0.97,
                    "buffer_size": 10000,
                    "learning_starts": 1000,
                    "batch_size": 64,
                    "train_freq": 1,
                    "gradient_steps": 1,
                },
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    exp_yaml = tmp_path / "e04.yaml"
    save_resolved_config(
        {
            "experiment_id": "E04_DQN_PBRS_Optuna",
            "stage": "main",
            "environment_config_path": str(FAST_ENV_PATH),
            "algorithm_config_path": str(algo_yaml),
            "pbrs_config_path": str(REPO_ROOT / "configs" / "experiments" / "pbrs_speed_headway_exp.yaml"),
            "hpo_study_id": "E04_DQN_PBRS_HPO",
            "best_trial_id": None,
            "reward_overrides": {"enabled": True},
            "training": {"seeds": [1000], "total_timesteps": 100000, "n_envs": 4},
            "evaluation": {
                "eval_seeds": list(range(5000, 5020)),
                "final_eval_seeds": list(range(6000, 6030)),
                "deterministic": True,
                "use_unshaped_reward": True,
            },
        },
        exp_yaml,
    )
    loaded = load_experiment_config(exp_yaml)
    assert loaded.hpo_study_id == "E04_DQN_PBRS_HPO"
    assert loaded.best_trial_id == 7
    assert loaded.reward.gamma_shaping == pytest.approx(0.97)


def test_analysis_defaults_final_eval_preference_and_threshold(tmp_path: Path) -> None:
    """Verify seed=42 bootstrap default, tau_r=23.0 threshold, and final_eval preference."""
    from src.evaluation.analysis import bootstrap_ci, summarize_condition_seeds
    from src.utils.logging_schema import CSVMetricLogger

    vals = [20.5, 22.1, 23.8, 24.4, 21.9, 25.0]
    assert summarize_condition_seeds(vals)["ci_low"] == bootstrap_ci(vals, seed=42)[0]

    run_dir = tmp_path / "E01_DQN_Original_Fixed" / "seed_1000"
    run_dir.mkdir(parents=True)
    (run_dir / RUN_METADATA_FILENAME).write_text(
        json.dumps(
            {
                "experiment_id": "E01_DQN_Original_Fixed",
                "seed": 1000,
                "run_id": "r1",
                "attempt_index": 1,
                "run_status": "completed",
                "wall_clock_sec": 120.0,
            }
        ),
        encoding="utf-8",
    )
    per_logger = CSVMetricLogger(run_dir / EVAL_SUMMARY_FILENAME, EVAL_SUMMARY_COLUMNS)
    for step, ret, col in [(10000, 19.0, 0.2), (20000, 23.2, 0.05), (30000, 23.5, 0.05)]:
        per_logger.log_row(
            {
                "experiment_id": "E01_DQN_Original_Fixed",
                "seed": 1000,
                "eval_step": step,
                "n_episodes": 20,
                "mean_return_raw": ret,
                "std_return_raw": 1.0,
                "collision_rate": col,
                "offroad_rate": 0.0,
                "success_rate": 1.0 - col,
                "step_weighted_mean_speed_mps": 24.0,
                "episode_mean_speed_mps": 24.0,
                "mean_episode_length": 28.0,
            }
        )
    final_logger = CSVMetricLogger(
        run_dir / "final_eval" / EVAL_SUMMARY_FILENAME, EVAL_SUMMARY_COLUMNS
    )
    final_logger.log_row(
        {
            "experiment_id": "E01_DQN_Original_Fixed",
            "seed": 1000,
            "eval_step": 30000,
            "n_episodes": 30,
            "mean_return_raw": 24.8,
            "std_return_raw": 0.8,
            "collision_rate": 0.0,
            "offroad_rate": 0.0,
            "success_rate": 1.0,
            "step_weighted_mean_speed_mps": 25.0,
            "episode_mean_speed_mps": 25.0,
            "mean_episode_length": 30.0,
        }
    )

    per_seed_df, per_cond_df = aggregate_experiment_runs(tmp_path)
    assert len(per_seed_df) == 1
    assert per_seed_df.iloc[0]["final_eval_source"] == "final_eval"
    assert per_seed_df.iloc[0]["mean_return_raw"] == pytest.approx(24.8)
    assert per_seed_df.iloc[0]["timesteps_to_threshold"] == pytest.approx(20000.0)
    assert per_cond_df.iloc[0]["reached_threshold_count"] == 1
    assert per_cond_df.iloc[0]["reached_threshold_rate"] == pytest.approx(1.0)
