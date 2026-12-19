"""Optuna hyperparameter optimization CLI and study manager."""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Sequence

import optuna
import torch
import yaml
from stable_baselines3.common.callbacks import BaseCallback

from src.algorithms.factory import build_algorithm
from src.environments.factory import make_vec_env
from src.evaluation.evaluator import evaluate_policy_unshaped
from src.utils.config import (
    REPO_ROOT,
    AlgorithmConfig,
    EnvironmentConfig,
    PBRSConfig,
    _resolve_subconfig_path,
    load_environment_config,
    load_pbrs_config,
    load_yaml,
    validate_pbrs_config,
)
from src.utils.metadata import collect_system_metadata, json_sanitize
from src.utils.seeding import SEED_PARTITIONS, set_global_seed

PBRS_FORBIDDEN_SEARCH_KEYS = frozenset(
    {
        "w_speed",
        "w_headway",
        "alpha",
        "v_target_mps",
        "sigma_v_mps",
        "d0_m",
        "bias",
        "gamma_shaping",
        "potential_name",
    }
)
VALID_OBJECTIVE_MODES = ("option_a_raw_return", "option_b_crash_penalized")


@dataclass
class HPOSettings:
    """Budget, pruning, objective, and seed-partition settings for an Optuna study."""

    n_trials: int
    sampler_seed: int
    pruner_n_startup_trials: int
    pruner_warmup_fraction: float
    objective_mode: str
    crash_penalty_beta: float
    trial_timesteps: int
    eval_freq: int
    n_envs: int
    use_subproc: bool
    device: str
    train_seeds: list[int]
    val_eval_seeds: list[int]


@dataclass
class HPOConfig:
    """Resolved configuration for an independent Optuna HPO study."""

    study_id: str
    experiment_id: str
    stage: str
    environment: EnvironmentConfig
    algorithm: str
    policy: str
    reward: PBRSConfig
    hpo: HPOSettings
    search_space: dict[str, Any]
    output_root: str = "experiments/hpo"
    source_paths: dict[str, str] = field(default_factory=dict)


def _validate_disjoint_hpo_seeds(train_seeds: Sequence[int], val_eval_seeds: Sequence[int]) -> None:
    if not train_seeds:
        raise ValueError("hpo.train_seeds must contain at least one seed")
    if not val_eval_seeds:
        raise ValueError("hpo.val_eval_seeds must contain at least one seed")

    train_set = {int(s) for s in train_seeds}
    val_set = {int(s) for s in val_eval_seeds}
    self_overlap = train_set & val_set
    if self_overlap:
        raise ValueError(
            f"hpo.train_seeds overlaps hpo.val_eval_seeds: {sorted(self_overlap)}"
        )

    test_overlap = train_set & set(SEED_PARTITIONS["main_test_target_n20"])
    if test_overlap:
        raise ValueError(
            f"hpo.train_seeds overlaps held-out main_test_target_n20 seeds: {sorted(test_overlap)}"
        )

    main_eval_seeds = (
        set(SEED_PARTITIONS["main_eval_periodic"]) | set(SEED_PARTITIONS["main_eval_final"])
    )
    eval_overlap = val_set & main_eval_seeds
    if eval_overlap:
        raise ValueError(
            f"hpo.val_eval_seeds overlaps held-out main_eval seeds: {sorted(eval_overlap)}"
        )


def validate_hpo_config(cfg: HPOConfig) -> HPOConfig:
    """Enforce protocol invariants for seed separation, pruning warmup, and PBRS freeze."""
    if cfg.algorithm not in ("DQN", "PPO"):
        raise ValueError(f"Unsupported HPO algorithm '{cfg.algorithm}'. Expected 'DQN' or 'PPO'.")
    if cfg.hpo.n_trials < 1:
        raise ValueError("hpo.n_trials must be at least 1")
    if cfg.hpo.trial_timesteps < 1:
        raise ValueError("hpo.trial_timesteps must be positive")
    if cfg.hpo.n_envs < 1:
        raise ValueError("hpo.n_envs must be at least 1")
    if cfg.hpo.pruner_warmup_fraction < 0.40:
        raise ValueError(
            f"hpo.pruner_warmup_fraction ({cfg.hpo.pruner_warmup_fraction}) must be >= 0.40"
        )
    if cfg.hpo.objective_mode not in VALID_OBJECTIVE_MODES:
        raise ValueError(
            f"Unsupported objective_mode '{cfg.hpo.objective_mode}'. "
            f"Expected one of {VALID_OBJECTIVE_MODES}."
        )

    forbidden_keys = PBRS_FORBIDDEN_SEARCH_KEYS & set(cfg.search_space.keys())
    if forbidden_keys:
        raise ValueError(
            f"PBRS potential parameters are frozen outside Optuna (D06): {sorted(forbidden_keys)}"
        )

    _validate_disjoint_hpo_seeds(cfg.hpo.train_seeds, cfg.hpo.val_eval_seeds)
    validate_pbrs_config(cfg.reward, algo_gamma=None)
    return cfg


def load_hpo_config(path: str | Path) -> HPOConfig:
    """Load and validate an Optuna HPO YAML specification."""
    config_path = Path(path).resolve()
    raw = load_yaml(config_path)
    base_dir = config_path.parent

    env_path = _resolve_subconfig_path(raw["environment_config_path"], base_dir)
    env_cfg = load_environment_config(env_path)
    if raw.get("environment_overrides"):
        env_cfg.config_overrides.update(dict(raw["environment_overrides"]))

    pbrs_raw_path = raw.get("pbrs_config_path")
    pbrs_path = _resolve_subconfig_path(pbrs_raw_path, base_dir) if pbrs_raw_path else None
    pbrs_cfg = load_pbrs_config(
        pbrs_path,
        overrides=dict(raw.get("reward_overrides") or {}),
        algo_gamma=None,
    )

    hpo_raw = dict(raw["hpo"])
    settings = HPOSettings(
        n_trials=int(hpo_raw["n_trials"]),
        sampler_seed=int(hpo_raw.get("sampler_seed", 42)),
        pruner_n_startup_trials=int(hpo_raw.get("pruner_n_startup_trials", 5)),
        pruner_warmup_fraction=float(hpo_raw.get("pruner_warmup_fraction", 0.40)),
        objective_mode=str(hpo_raw.get("objective_mode", "option_a_raw_return")),
        crash_penalty_beta=float(hpo_raw.get("crash_penalty_beta", 0.0)),
        trial_timesteps=int(hpo_raw["trial_timesteps"]),
        eval_freq=int(hpo_raw["eval_freq"]),
        n_envs=int(hpo_raw.get("n_envs", 1)),
        use_subproc=bool(hpo_raw.get("use_subproc", False)),
        device=str(hpo_raw.get("device", "cpu")),
        train_seeds=[int(s) for s in hpo_raw["train_seeds"]],
        val_eval_seeds=[int(s) for s in hpo_raw["val_eval_seeds"]],
    )

    cfg = HPOConfig(
        study_id=str(raw["study_id"]),
        experiment_id=str(raw["experiment_id"]),
        stage=str(raw.get("stage", "pilot_p4")),
        environment=env_cfg,
        algorithm=str(raw["algorithm"]),
        policy=str(raw.get("policy", "MlpPolicy")),
        reward=pbrs_cfg,
        hpo=settings,
        search_space=dict(raw.get("search_space") or {}),
        output_root=str(raw.get("output_root", "experiments/hpo")),
        source_paths={
            "hpo_config": str(config_path),
            "environment": str(env_path),
            "pbrs": str(pbrs_path) if pbrs_path is not None else "",
        },
    )
    return validate_hpo_config(cfg)


def _suggest_float(trial: optuna.Trial, name: str, spec: Any, default_log: bool = False) -> float:
    if isinstance(spec, (list, tuple)):
        return float(trial.suggest_categorical(name, [float(v) for v in spec]))
    if isinstance(spec, dict):
        if "choices" in spec:
            return float(trial.suggest_categorical(name, [float(v) for v in spec["choices"]]))
        return float(
            trial.suggest_float(
                name,
                float(spec["low"]),
                float(spec["high"]),
                log=bool(spec.get("log", default_log)),
            )
        )
    raise ValueError(f"Unsupported float search space spec for '{name}': {spec!r}")


def _suggest_choice(trial: optuna.Trial, name: str, spec: Any) -> Any:
    if isinstance(spec, dict) and "choices" in spec:
        choices = list(spec["choices"])
    elif isinstance(spec, (list, tuple)):
        choices = list(spec)
    else:
        raise ValueError(f"Unsupported categorical search space spec for '{name}': {spec!r}")
    return trial.suggest_categorical(name, choices)


def _parse_net_arch(arch_value: Any) -> list[int]:
    if isinstance(arch_value, (list, tuple)):
        return [int(x) for x in arch_value]
    if isinstance(arch_value, str):
        return [int(part) for part in arch_value.lower().split("x") if part.strip()]
    raise ValueError(f"Unsupported net_arch specification: {arch_value!r}")


def suggest_algorithm_hyperparameters(
    trial: optuna.Trial,
    algorithm: str,
    search_space: dict[str, Any],
    n_envs: int,
    trial_timesteps: int,
) -> dict[str, Any]:
    """Sample valid SB3 hyperparameters from an explicit search space."""
    forbidden_keys = PBRS_FORBIDDEN_SEARCH_KEYS & set(search_space.keys())
    if forbidden_keys:
        raise ValueError(
            f"PBRS potential parameters are forbidden in search_space: {sorted(forbidden_keys)}"
        )

    if algorithm == "DQN":
        lr = _suggest_float(trial, "learning_rate", search_space["learning_rate"], default_log=True)
        gamma = _suggest_float(trial, "gamma", search_space["gamma"], default_log=False)
        buffer_size = int(_suggest_choice(trial, "buffer_size", search_space["buffer_size"]))

        raw_ls_choices = (
            list(search_space["learning_starts"]["choices"])
            if isinstance(search_space["learning_starts"], dict)
            else list(search_space["learning_starts"])
        )
        max_ls = max(1000, int(trial_timesteps) // 2)
        valid_ls_choices = [int(v) for v in raw_ls_choices if int(v) <= max_ls]
        if not valid_ls_choices:
            valid_ls_choices = [min(int(v) for v in raw_ls_choices)]
        learning_starts = int(trial.suggest_categorical("learning_starts", valid_ls_choices))
        if learning_starts > buffer_size:
            learning_starts = buffer_size

        raw_batch_choices = (
            list(search_space["batch_size"]["choices"])
            if isinstance(search_space["batch_size"], dict)
            else list(search_space["batch_size"])
        )
        sampled_batch = int(
            trial.suggest_categorical("batch_size", [int(v) for v in raw_batch_choices])
        )
        valid_batches = [int(b) for b in raw_batch_choices if int(b) <= learning_starts]
        batch_size = (
            sampled_batch
            if sampled_batch in valid_batches
            else max(valid_batches or [min(int(b) for b in raw_batch_choices)])
        )

        train_freq = int(_suggest_choice(trial, "train_freq", search_space["train_freq"]))
        target_update_interval = int(
            _suggest_choice(trial, "target_update_interval", search_space["target_update_interval"])
        )
        exploration_fraction = _suggest_float(
            trial, "exploration_fraction", search_space["exploration_fraction"]
        )
        exploration_final_eps = _suggest_float(
            trial, "exploration_final_eps", search_space["exploration_final_eps"]
        )
        arch_spec = _suggest_choice(trial, "net_arch", search_space["net_arch"])
        return {
            "learning_rate": lr,
            "gamma": gamma,
            "buffer_size": buffer_size,
            "learning_starts": learning_starts,
            "batch_size": batch_size,
            "tau": 1.0,
            "train_freq": train_freq,
            "gradient_steps": 1,
            "n_steps": 1,
            "target_update_interval": target_update_interval,
            "exploration_fraction": exploration_fraction,
            "exploration_initial_eps": 1.0,
            "exploration_final_eps": exploration_final_eps,
            "max_grad_norm": 10.0,
            "policy_kwargs": {"net_arch": _parse_net_arch(arch_spec)},
        }

    if algorithm == "PPO":
        lr = _suggest_float(trial, "learning_rate", search_space["learning_rate"], default_log=True)
        gamma = _suggest_float(trial, "gamma", search_space["gamma"], default_log=False)
        n_steps = int(_suggest_choice(trial, "n_steps", search_space["n_steps"]))

        raw_batch_choices = (
            list(search_space["batch_size"]["choices"])
            if isinstance(search_space["batch_size"], dict)
            else list(search_space["batch_size"])
        )
        sampled_batch = int(
            trial.suggest_categorical("batch_size", [int(v) for v in raw_batch_choices])
        )
        rollout_total = int(n_envs) * n_steps
        valid_batches = [int(b) for b in raw_batch_choices if rollout_total % int(b) == 0]
        if sampled_batch in valid_batches:
            batch_size = sampled_batch
        elif valid_batches:
            le_choices = [b for b in valid_batches if b <= sampled_batch]
            batch_size = max(le_choices) if le_choices else min(valid_batches)
        else:
            batch_size = math.gcd(rollout_total, sampled_batch) or 1

        n_epochs = int(_suggest_choice(trial, "n_epochs", search_space["n_epochs"]))
        gae_lambda = _suggest_float(trial, "gae_lambda", search_space["gae_lambda"])
        clip_range = _suggest_float(trial, "clip_range", search_space["clip_range"])
        ent_coef = _suggest_float(trial, "ent_coef", search_space["ent_coef"], default_log=True)
        vf_coef = _suggest_float(trial, "vf_coef", search_space["vf_coef"])
        max_grad_norm = float(_suggest_choice(trial, "max_grad_norm", search_space["max_grad_norm"]))
        arch_spec = _suggest_choice(trial, "net_arch", search_space["net_arch"])
        return {
            "learning_rate": lr,
            "gamma": gamma,
            "n_steps": n_steps,
            "batch_size": batch_size,
            "n_epochs": n_epochs,
            "gae_lambda": gae_lambda,
            "clip_range": clip_range,
            "normalize_advantage": True,
            "ent_coef": ent_coef,
            "vf_coef": vf_coef,
            "max_grad_norm": max_grad_norm,
            "policy_kwargs": {"net_arch": _parse_net_arch(arch_spec)},
        }

    raise ValueError(f"Unsupported algorithm '{algorithm}'")


def _compute_objective_score(
    summary: dict[str, Any],
    objective_mode: str,
    crash_penalty_beta: float,
) -> float:
    mean_ret = float(summary["mean_return_raw"])
    col_rate = float(summary["collision_rate"])
    if objective_mode == "option_a_raw_return":
        return mean_ret
    return mean_ret - float(crash_penalty_beta) * col_rate


class OptunaPruningCallback(BaseCallback):
    """Evaluate unshaped validation episodes and report intermediate Optuna values."""

    def __init__(
        self,
        trial: optuna.Trial,
        env_config: EnvironmentConfig,
        val_eval_seeds: Sequence[int],
        eval_freq: int,
        warmup_steps: int,
        objective_mode: str,
        crash_penalty_beta: float,
        report_to_optuna: bool,
        trial_timesteps: int | None = None,
    ) -> None:
        super().__init__(verbose=0)
        self.trial = trial
        self.env_config = env_config
        self.val_eval_seeds = list(val_eval_seeds)
        self.eval_freq = int(eval_freq)
        self.warmup_steps = int(warmup_steps)
        self.objective_mode = objective_mode
        self.crash_penalty_beta = float(crash_penalty_beta)
        self.report_to_optuna = bool(report_to_optuna)
        self.trial_timesteps = None if trial_timesteps is None else int(trial_timesteps)
        self.next_eval_step = max(1, int(eval_freq))
        self.last_eval_step = -1
        self.last_summary: dict[str, Any] | None = None
        self.eval_history: list[dict[str, Any]] = []

    def _assert_finite_parameters(self) -> None:
        for param in self.model.policy.parameters():
            if not torch.isfinite(param).all():
                raise FloatingPointError("Non-finite policy parameter during HPO trial")

    def _on_step(self) -> bool:
        rewards = self.locals.get("rewards", [])
        for r in rewards:
            if not math.isfinite(float(r)):
                raise FloatingPointError(f"Non-finite reward at step {self.num_timesteps}")

        is_final_step = self.trial_timesteps is not None and int(self.num_timesteps) >= self.trial_timesteps
        if self.eval_freq > 0 and self.num_timesteps >= self.next_eval_step and not is_final_step:
            self._assert_finite_parameters()
            if self.report_to_optuna:
                summary, _ = evaluate_policy_unshaped(
                    model=self.model,
                    env_config=self.env_config,
                    eval_seeds=self.val_eval_seeds,
                    eval_step=int(self.num_timesteps),
                    experiment_id=f"trial_{self.trial.number}",
                    train_seed=0,
                    deterministic=True,
                )
                score = _compute_objective_score(
                    summary, self.objective_mode, self.crash_penalty_beta
                )
                self.last_eval_step = int(self.num_timesteps)
                self.last_summary = summary
                self.eval_history.append(
                    {
                        "step": int(self.num_timesteps),
                        "objective": float(score),
                        "mean_return_raw": float(summary["mean_return_raw"]),
                        "collision_rate": float(summary["collision_rate"]),
                        "success_rate": float(summary["success_rate"]),
                    }
                )
                self.trial.report(float(score), step=int(self.num_timesteps))
                if int(self.num_timesteps) >= self.warmup_steps and self.trial.should_prune():
                    raise optuna.TrialPruned()
            while self.next_eval_step <= int(self.num_timesteps):
                self.next_eval_step += self.eval_freq
        return True


def run_hpo_study(
    cfg: HPOConfig,
    n_trials_override: int | None = None,
    out_dir_override: Path | None = None,
) -> dict[str, Any]:
    """Execute an Optuna study and export SQLite storage, trial CSV, and best configs."""
    validate_hpo_config(cfg)
    study_root = (
        out_dir_override / cfg.study_id
        if out_dir_override is not None
        else (REPO_ROOT / cfg.output_root / cfg.study_id)
    )
    study_root.mkdir(parents=True, exist_ok=True)

    resolved_cfg_path = study_root / "resolved_hpo_config.yaml"
    with resolved_cfg_path.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(json_sanitize(asdict(cfg)), handle, sort_keys=False)

    n_trials_target = int(n_trials_override) if n_trials_override is not None else cfg.hpo.n_trials
    warmup_steps = int(math.ceil(cfg.hpo.pruner_warmup_fraction * cfg.hpo.trial_timesteps))
    storage_url = f"sqlite:///{study_root / 'optuna_study.db'}"
    sampler = optuna.samplers.TPESampler(seed=cfg.hpo.sampler_seed)
    pruner = optuna.pruners.MedianPruner(
        n_startup_trials=cfg.hpo.pruner_n_startup_trials,
        n_warmup_steps=warmup_steps,
    )
    study = optuna.create_study(
        study_name=cfg.study_id,
        storage=storage_url,
        load_if_exists=True,
        direction="maximize",
        sampler=sampler,
        pruner=pruner,
    )

    def _objective(trial: optuna.Trial) -> float:
        t0 = time.monotonic()
        trial_hp = suggest_algorithm_hyperparameters(
            trial=trial,
            algorithm=cfg.algorithm,
            search_space=cfg.search_space,
            n_envs=cfg.hpo.n_envs,
            trial_timesteps=cfg.hpo.trial_timesteps,
        )
        gamma_algo = float(trial_hp["gamma"])
        pbrs_cfg = PBRSConfig(**asdict(cfg.reward))
        if pbrs_cfg.enabled:
            pbrs_cfg.gamma_shaping = gamma_algo
            validate_pbrs_config(pbrs_cfg, algo_gamma=gamma_algo)
        else:
            pbrs_cfg.gamma_shaping = None

        trial.set_user_attr("gamma_algo", gamma_algo)
        trial.set_user_attr("gamma_shaping", pbrs_cfg.gamma_shaping)
        trial.set_user_attr("resolved_hyperparameters", json_sanitize(trial_hp))
        trial.set_user_attr("failure_reason", "")

        algo_cfg = AlgorithmConfig(
            algorithm=cfg.algorithm,
            policy=cfg.policy,
            device=cfg.hpo.device,
            role=f"optuna_{cfg.study_id}_trial_{trial.number}",
            hyperparameters=trial_hp,
        )

        seed_summaries: list[dict[str, Any]] = []
        active_cb: OptunaPruningCallback | None = None
        try:
            for seed_idx, seed in enumerate(cfg.hpo.train_seeds):
                set_global_seed(seed)
                vec_env = make_vec_env(
                    env_config=cfg.environment,
                    pbrs_config=pbrs_cfg if pbrs_cfg.enabled else None,
                    n_envs=cfg.hpo.n_envs,
                    base_seed=seed,
                    use_subproc=cfg.hpo.use_subproc,
                    monitor_dir=None,
                )
                try:
                    model = build_algorithm(
                        algo_config=algo_cfg,
                        env=vec_env,
                        seed=seed,
                        tensorboard_log=None,
                    )
                    cb = OptunaPruningCallback(
                        trial=trial,
                        env_config=cfg.environment,
                        val_eval_seeds=cfg.hpo.val_eval_seeds,
                        eval_freq=cfg.hpo.eval_freq,
                        warmup_steps=warmup_steps,
                        objective_mode=cfg.hpo.objective_mode,
                        crash_penalty_beta=cfg.hpo.crash_penalty_beta,
                        report_to_optuna=(seed_idx == 0),
                        trial_timesteps=cfg.hpo.trial_timesteps,
                    )
                    if seed_idx == 0:
                        active_cb = cb
                    model.learn(total_timesteps=cfg.hpo.trial_timesteps, callback=cb)
                    cb._assert_finite_parameters()
                    if cb.last_eval_step != int(model.num_timesteps) or cb.last_summary is None:
                        summary, _ = evaluate_policy_unshaped(
                            model=model,
                            env_config=cfg.environment,
                            eval_seeds=cfg.hpo.val_eval_seeds,
                            eval_step=int(model.num_timesteps),
                            experiment_id=f"trial_{trial.number}",
                            train_seed=int(seed),
                            deterministic=True,
                        )
                    else:
                        summary = cb.last_summary
                    seed_summaries.append(summary)
                finally:
                    vec_env.close()
        except optuna.TrialPruned:
            trial.set_user_attr("wall_clock_sec", round(time.monotonic() - t0, 3))
            trial.set_user_attr(
                "intermediate_history",
                json_sanitize(active_cb.eval_history if active_cb is not None else []),
            )
            raise
        except FloatingPointError as exc:
            trial.set_user_attr("wall_clock_sec", round(time.monotonic() - t0, 3))
            trial.set_user_attr("failure_reason", f"failed_nan: {exc}")
            trial.set_user_attr(
                "intermediate_history",
                json_sanitize(active_cb.eval_history if active_cb is not None else []),
            )
            raise optuna.TrialPruned() from exc

        mean_ret = float(sum(float(s["mean_return_raw"]) for s in seed_summaries) / len(seed_summaries))
        mean_col = float(sum(float(s["collision_rate"]) for s in seed_summaries) / len(seed_summaries))
        mean_suc = float(sum(float(s["success_rate"]) for s in seed_summaries) / len(seed_summaries))
        mean_spd = float(
            sum(float(s["step_weighted_mean_speed_mps"]) for s in seed_summaries) / len(seed_summaries)
        )
        elapsed = round(time.monotonic() - t0, 3)

        trial.set_user_attr("mean_return_raw", mean_ret)
        trial.set_user_attr("collision_rate", mean_col)
        trial.set_user_attr("success_rate", mean_suc)
        trial.set_user_attr("step_weighted_mean_speed_mps", mean_spd)
        trial.set_user_attr("wall_clock_sec", elapsed)
        trial.set_user_attr(
            "intermediate_history",
            json_sanitize(active_cb.eval_history if active_cb is not None else []),
        )

        if cfg.hpo.objective_mode == "option_a_raw_return":
            return mean_ret
        return mean_ret - cfg.hpo.crash_penalty_beta * mean_col

    study_t0 = time.monotonic()
    finished_trials = sum(
        1
        for t in study.trials
        if t.state in (optuna.trial.TrialState.COMPLETE, optuna.trial.TrialState.PRUNED)
    )
    remaining = max(0, n_trials_target - finished_trials)
    if remaining > 0:
        study.optimize(_objective, n_trials=remaining)
    total_wall_clock = round(time.monotonic() - study_t0, 3)
    cumulative_trial_wall_clock = round(
        sum(float(t.user_attrs.get("wall_clock_sec", 0.0) or 0.0) for t in study.trials),
        3,
    )

    trials_csv_path = study_root / "trials.csv"
    fieldnames = [
        "trial_number",
        "state",
        "value",
        "mean_return_raw",
        "collision_rate",
        "success_rate",
        "step_weighted_mean_speed_mps",
        "gamma_algo",
        "gamma_shaping",
        "wall_clock_sec",
        "failure_reason",
        "params_json",
        "intermediate_values_json",
    ]
    n_complete = 0
    n_pruned = 0
    n_failed_nan = 0
    with trials_csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for t in study.trials:
            if t.state == optuna.trial.TrialState.COMPLETE:
                n_complete += 1
            elif t.state == optuna.trial.TrialState.PRUNED:
                n_pruned += 1
            failure_reason = str(t.user_attrs.get("failure_reason", ""))
            if failure_reason.startswith("failed_nan"):
                n_failed_nan += 1
            writer.writerow(
                {
                    "trial_number": t.number,
                    "state": t.state.name,
                    "value": "" if t.value is None else t.value,
                    "mean_return_raw": t.user_attrs.get("mean_return_raw", ""),
                    "collision_rate": t.user_attrs.get("collision_rate", ""),
                    "success_rate": t.user_attrs.get("success_rate", ""),
                    "step_weighted_mean_speed_mps": t.user_attrs.get(
                        "step_weighted_mean_speed_mps", ""
                    ),
                    "gamma_algo": t.user_attrs.get("gamma_algo", ""),
                    "gamma_shaping": t.user_attrs.get("gamma_shaping", ""),
                    "wall_clock_sec": t.user_attrs.get("wall_clock_sec", ""),
                    "failure_reason": failure_reason,
                    "params_json": json.dumps(json_sanitize(t.params), sort_keys=True),
                    "intermediate_values_json": json.dumps(
                        json_sanitize(t.intermediate_values), sort_keys=True
                    ),
                }
            )

    best_payload: dict[str, Any] = {
        "study_id": cfg.study_id,
        "experiment_id": cfg.experiment_id,
        "best_trial_id": None,
        "best_value": None,
        "best_params": None,
        "best_hyperparameters": None,
        "best_user_attrs": None,
        "n_trials_total": len(study.trials),
        "n_trials_complete": n_complete,
        "n_trials_pruned": n_pruned,
        "n_trials_failed_nan": n_failed_nan,
        "hpo_wall_clock_sec": max(cumulative_trial_wall_clock, total_wall_clock),
        "session_wall_clock_sec": total_wall_clock,
        "system": collect_system_metadata(),
    }
    if n_complete > 0:
        best_trial = study.best_trial
        best_hp = dict(best_trial.user_attrs["resolved_hyperparameters"])
        best_payload.update(
            {
                "best_trial_id": int(best_trial.number),
                "best_value": float(best_trial.value),
                "best_params": json_sanitize(best_trial.params),
                "best_hyperparameters": json_sanitize(best_hp),
                "best_user_attrs": json_sanitize(best_trial.user_attrs),
            }
        )
        best_algo_yaml = {
            "algorithm": cfg.algorithm,
            "policy": cfg.policy,
            "device": cfg.hpo.device,
            "role": f"optuna_best_{cfg.study_id}_trial_{best_trial.number}",
            "hpo_study_id": cfg.study_id,
            "best_trial_id": int(best_trial.number),
            "hyperparameters": json_sanitize(best_hp),
        }
        with (study_root / "best_algorithm_config.yaml").open("w", encoding="utf-8") as handle:
            yaml.safe_dump(best_algo_yaml, handle, sort_keys=False)

    with (study_root / "best_trial.json").open("w", encoding="utf-8") as handle:
        json.dump(json_sanitize(best_payload), handle, indent=2)

    return best_payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Optuna HPO study for DQN or PPO.")
    parser.add_argument("--config", type=Path, required=True, help="HPO YAML config path.")
    parser.add_argument("--n-trials", type=int, default=None, help="Override trial count.")
    parser.add_argument("--out-dir", type=Path, default=None, help="Override study output root.")
    args = parser.parse_args(argv)

    cfg = load_hpo_config(args.config)
    result = run_hpo_study(
        cfg=cfg,
        n_trials_override=args.n_trials,
        out_dir_override=args.out_dir,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
