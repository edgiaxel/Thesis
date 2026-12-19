"""Explicit YAML configuration loading and schema validation."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import yaml

from src.utils.seeding import SEED_PARTITIONS

SUPPORTED_ENV_IDS = ("highway-v0", "highway-fast-v0")
SUPPORTED_ALGORITHMS = ("DQN", "PPO")
EXPECTED_MAIN_EXPERIMENT_IDS: tuple[str, ...] = (
    "E01_DQN_Original_Fixed",
    "E02_DQN_PBRS_Fixed",
    "E03_DQN_Original_Optuna",
    "E04_DQN_PBRS_Optuna",
    "E05_PPO_Original_Fixed",
    "E06_PPO_PBRS_Fixed",
    "E07_PPO_Original_Optuna",
    "E08_PPO_PBRS_Optuna",
)
REPO_ROOT = Path(__file__).resolve().parents[2]


@dataclass
class EnvironmentConfig:
    """Configuration for a highway-env variant."""

    env_id: str
    variant_status: str = "candidate_pending_pilot_p5"
    render_mode: str | None = None
    config_overrides: dict[str, Any] = field(default_factory=dict)
    expected_properties: dict[str, Any] = field(default_factory=dict)


@dataclass
class PBRSConfig:
    """Configuration for Potential-Based Reward Shaping."""

    enabled: bool = False
    potential_name: str = "speed_headway_exp"
    w_speed: float = 0.5
    w_headway: float = 0.5
    alpha: float = 0.5
    v_target_mps: float = 30.0
    sigma_v_mps: float = 5.0
    d0_m: float = 30.0
    bias: float = 0.0
    lane_width_m: float = 4.0
    perception_distance_m: float = 200.0
    max_speed_mps: float = 40.0
    speed_scale_mps: float = 80.0
    gamma_shaping: float | None = None


@dataclass
class AlgorithmConfig:
    """Configuration for an SB3 algorithm instance."""

    algorithm: str
    policy: str = "MlpPolicy"
    device: str = "auto"
    role: str = ""
    hyperparameters: dict[str, Any] = field(default_factory=dict)
    hpo_study_id: str | None = None
    best_trial_id: int | None = None


@dataclass
class TrainingConfig:
    """Execution parameters for training runs."""

    seeds: list[int]
    total_timesteps: int
    n_envs: int = 1
    use_subproc: bool = False
    eval_freq: int = 10000
    checkpoint_freq: int = 20000
    save_replay_buffer: bool = True


@dataclass
class EvaluationConfig:
    """Unshaped deterministic evaluation specification."""

    eval_seeds: list[int]
    final_eval_seeds: list[int] | None = None
    deterministic: bool = True
    use_unshaped_reward: bool = True


@dataclass
class ExperimentConfig:
    """Complete resolved configuration for an experiment or pilot run."""

    experiment_id: str
    stage: str
    environment: EnvironmentConfig
    algorithm: AlgorithmConfig
    reward: PBRSConfig
    training: TrainingConfig
    evaluation: EvaluationConfig
    output_root: str = "experiments/pilot"
    source_paths: dict[str, str] = field(default_factory=dict)
    hpo_study_id: str | None = None
    best_trial_id: int | None = None


def load_yaml(path: str | Path) -> dict[str, Any]:
    """Load a YAML mapping from disk."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {file_path}")
    with file_path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ValueError(f"Expected YAML mapping at top level in {file_path}")
    return data


def _resolve_subconfig_path(raw_path: str | Path, base_dir: Path) -> Path:
    candidate = Path(raw_path)
    if candidate.is_absolute():
        return candidate
    relative_to_file = base_dir / candidate
    if relative_to_file.exists():
        return relative_to_file
    return REPO_ROOT / candidate


def validate_environment_config(cfg: EnvironmentConfig) -> EnvironmentConfig:
    """Validate an EnvironmentConfig against supported variants."""
    if cfg.env_id not in SUPPORTED_ENV_IDS:
        raise ValueError(
            f"Unsupported env_id '{cfg.env_id}'. Expected one of {SUPPORTED_ENV_IDS}."
        )
    if not isinstance(cfg.config_overrides, dict):
        raise ValueError("config_overrides must be a mapping")
    return cfg


def validate_pbrs_config(
    cfg: PBRSConfig,
    algo_gamma: float | None = None,
) -> PBRSConfig:
    """Validate PBRS parameters and enforce gamma parity when enabled."""
    if cfg.sigma_v_mps <= 0.0:
        raise ValueError("sigma_v_mps must be positive")
    if cfg.d0_m <= 0.0:
        raise ValueError("d0_m must be positive")
    if cfg.alpha < 0.0:
        raise ValueError("alpha must be non-negative")
    if cfg.w_speed < 0.0 or cfg.w_headway < 0.0 or (cfg.w_speed + cfg.w_headway) <= 0.0:
        raise ValueError("w_speed and w_headway must be non-negative with positive sum")
    if cfg.lane_width_m <= 0.0 or cfg.perception_distance_m <= 0.0:
        raise ValueError("lane_width_m and perception_distance_m must be positive")
    if cfg.max_speed_mps <= 0.0 or cfg.speed_scale_mps <= 0.0:
        raise ValueError("max_speed_mps and speed_scale_mps must be positive")
    if cfg.enabled and algo_gamma is not None:
        if cfg.gamma_shaping is None:
            cfg.gamma_shaping = float(algo_gamma)
        elif abs(float(cfg.gamma_shaping) - float(algo_gamma)) > 1e-12:
            raise ValueError(
                f"PBRS gamma_shaping ({cfg.gamma_shaping}) must equal algorithm gamma ({algo_gamma})"
            )
    return cfg


def validate_algorithm_config(cfg: AlgorithmConfig) -> AlgorithmConfig:
    """Validate an AlgorithmConfig and its discount factor."""
    if cfg.algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError(
            f"Unsupported algorithm '{cfg.algorithm}'. Expected one of {SUPPORTED_ALGORITHMS}."
        )
    gamma = float(cfg.hyperparameters.get("gamma", 0.99))
    if not (0.0 < gamma <= 1.0):
        raise ValueError(f"Algorithm gamma must lie in (0, 1], got {gamma}")
    return cfg


def validate_experiment_config(cfg: ExperimentConfig) -> ExperimentConfig:
    """Validate an entire ExperimentConfig including reward/eval invariants."""
    validate_environment_config(cfg.environment)
    validate_algorithm_config(cfg.algorithm)
    algo_gamma = float(cfg.algorithm.hyperparameters.get("gamma", 0.99))
    validate_pbrs_config(cfg.reward, algo_gamma=algo_gamma)
    if not cfg.evaluation.use_unshaped_reward:
        raise ValueError("evaluation.use_unshaped_reward must remain True per protocol")
    if cfg.training.total_timesteps <= 0:
        raise ValueError("training.total_timesteps must be positive")
    if cfg.training.n_envs < 1:
        raise ValueError("training.n_envs must be at least 1")
    if not cfg.training.seeds:
        raise ValueError("training.seeds must contain at least one seed")
    if not cfg.evaluation.eval_seeds:
        raise ValueError("evaluation.eval_seeds must contain at least one seed")
    if cfg.evaluation.final_eval_seeds is not None:
        if not cfg.evaluation.final_eval_seeds:
            raise ValueError("evaluation.final_eval_seeds must not be empty when specified")
        overlap = set(int(s) for s in cfg.evaluation.eval_seeds) & set(
            int(s) for s in cfg.evaluation.final_eval_seeds
        )
        if overlap:
            raise ValueError(
                f"evaluation.eval_seeds overlaps evaluation.final_eval_seeds: {sorted(overlap)}"
            )
    return cfg


def load_environment_config(path: str | Path) -> EnvironmentConfig:
    """Load and validate an EnvironmentConfig YAML file."""
    raw = load_yaml(path)
    cfg = EnvironmentConfig(
        env_id=str(raw["env_id"]),
        variant_status=str(raw.get("variant_status", "candidate_pending_pilot_p5")),
        render_mode=raw.get("render_mode"),
        config_overrides=dict(raw.get("config_overrides") or {}),
        expected_properties=dict(raw.get("expected_properties") or {}),
    )
    return validate_environment_config(cfg)


def load_algorithm_config(path: str | Path) -> AlgorithmConfig:
    """Load and validate an AlgorithmConfig YAML file."""
    raw = load_yaml(path)
    cfg = AlgorithmConfig(
        algorithm=str(raw["algorithm"]),
        policy=str(raw.get("policy", "MlpPolicy")),
        device=str(raw.get("device", "auto")),
        role=str(raw.get("role", "")),
        hyperparameters=dict(raw.get("hyperparameters") or {}),
        hpo_study_id=None if raw.get("hpo_study_id") is None else str(raw["hpo_study_id"]),
        best_trial_id=None if raw.get("best_trial_id") is None else int(raw["best_trial_id"]),
    )
    return validate_algorithm_config(cfg)


def load_pbrs_config(
    path: str | Path | None = None,
    overrides: dict[str, Any] | None = None,
    algo_gamma: float | None = None,
) -> PBRSConfig:
    """Load PBRSConfig from YAML and apply optional field overrides."""
    raw: dict[str, Any] = load_yaml(path) if path is not None else {}
    if overrides:
        raw.update(overrides)
    cfg = PBRSConfig(
        enabled=bool(raw.get("enabled", False)),
        potential_name=str(raw.get("potential_name", "speed_headway_exp")),
        w_speed=float(raw.get("w_speed", 0.5)),
        w_headway=float(raw.get("w_headway", 0.5)),
        alpha=float(raw.get("alpha", 0.5)),
        v_target_mps=float(raw.get("v_target_mps", 30.0)),
        sigma_v_mps=float(raw.get("sigma_v_mps", 5.0)),
        d0_m=float(raw.get("d0_m", 30.0)),
        bias=float(raw.get("bias", 0.0)),
        lane_width_m=float(raw.get("lane_width_m", 4.0)),
        perception_distance_m=float(raw.get("perception_distance_m", 200.0)),
        max_speed_mps=float(raw.get("max_speed_mps", 40.0)),
        speed_scale_mps=float(raw.get("speed_scale_mps", 80.0)),
        gamma_shaping=(
            None if raw.get("gamma_shaping") is None else float(raw["gamma_shaping"])
        ),
    )
    return validate_pbrs_config(cfg, algo_gamma=algo_gamma)


def load_experiment_config(path: str | Path) -> ExperimentConfig:
    """Load and validate an ExperimentConfig with linked sub-configurations."""
    config_path = Path(path).resolve()
    raw = load_yaml(config_path)
    base_dir = config_path.parent

    env_path = _resolve_subconfig_path(raw["environment_config_path"], base_dir)
    algo_path = _resolve_subconfig_path(raw["algorithm_config_path"], base_dir)
    env_cfg = load_environment_config(env_path)
    if raw.get("environment_overrides"):
        env_cfg.config_overrides.update(dict(raw["environment_overrides"]))

    algo_cfg = load_algorithm_config(algo_path)
    if raw.get("algorithm_device") is not None:
        algo_cfg.device = str(raw["algorithm_device"])
    if raw.get("algorithm_overrides"):
        algo_cfg.hyperparameters.update(dict(raw["algorithm_overrides"]))
    algo_gamma = float(algo_cfg.hyperparameters.get("gamma", 0.99))

    pbrs_raw_path = raw.get("pbrs_config_path")
    pbrs_path = _resolve_subconfig_path(pbrs_raw_path, base_dir) if pbrs_raw_path else None
    pbrs_cfg = load_pbrs_config(
        pbrs_path,
        overrides=dict(raw.get("reward_overrides") or {}),
        algo_gamma=algo_gamma,
    )

    train_raw = dict(raw["training"])
    train_cfg = TrainingConfig(
        seeds=[int(s) for s in train_raw["seeds"]],
        total_timesteps=int(train_raw["total_timesteps"]),
        n_envs=int(train_raw.get("n_envs", 1)),
        use_subproc=bool(train_raw.get("use_subproc", False)),
        eval_freq=int(train_raw.get("eval_freq", 10000)),
        checkpoint_freq=int(train_raw.get("checkpoint_freq", 20000)),
        save_replay_buffer=bool(train_raw.get("save_replay_buffer", True)),
    )

    eval_raw = dict(raw["evaluation"])
    raw_final_eval = eval_raw.get("final_eval_seeds")
    eval_cfg = EvaluationConfig(
        eval_seeds=[int(s) for s in eval_raw["eval_seeds"]],
        final_eval_seeds=(
            None if raw_final_eval is None else [int(s) for s in raw_final_eval]
        ),
        deterministic=bool(eval_raw.get("deterministic", True)),
        use_unshaped_reward=bool(eval_raw.get("use_unshaped_reward", True)),
    )
    hpo_study_id = (
        str(raw["hpo_study_id"])
        if raw.get("hpo_study_id") is not None
        else algo_cfg.hpo_study_id
    )
    best_trial_id = (
        int(raw["best_trial_id"])
        if raw.get("best_trial_id") is not None
        else algo_cfg.best_trial_id
    )

    cfg = ExperimentConfig(
        experiment_id=str(raw["experiment_id"]),
        stage=str(raw.get("stage", "pilot")),
        environment=env_cfg,
        algorithm=algo_cfg,
        reward=pbrs_cfg,
        training=train_cfg,
        evaluation=eval_cfg,
        output_root=str(raw.get("output_root", "experiments/pilot")),
        source_paths={
            "experiment": str(config_path),
            "environment": str(env_path),
            "algorithm": str(algo_path),
            "pbrs": str(pbrs_path) if pbrs_path is not None else "",
        },
        hpo_study_id=hpo_study_id,
        best_trial_id=best_trial_id,
    )
    return validate_experiment_config(cfg)


def save_resolved_config(cfg: ExperimentConfig | dict[str, Any], out_path: str | Path) -> Path:
    """Serialize a resolved configuration to YAML."""
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = asdict(cfg) if not isinstance(cfg, dict) else cfg
    with target.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(payload, handle, sort_keys=False)
    return target


def load_experiment_matrix(path: str | Path | None = None) -> dict[str, Any]:
    """Load and validate permanent E01-E08 experiment IDs and disjoint seed partitions."""
    matrix_path = (
        Path(path)
        if path is not None
        else REPO_ROOT / "configs" / "experiments" / "experiment_matrix.yaml"
    )
    raw = load_yaml(matrix_path)

    conditions = list(raw.get("conditions") or [])
    observed_ids = tuple(str(item["experiment_id"]) for item in conditions)
    if observed_ids != EXPECTED_MAIN_EXPERIMENT_IDS:
        raise ValueError(
            f"Expected experiment_matrix conditions {EXPECTED_MAIN_EXPERIMENT_IDS}, got {observed_ids}"
        )

    observed_cells = {
        (str(item["algorithm"]), str(item["reward_condition"]), str(item["hpo_strategy"]))
        for item in conditions
    }
    expected_cells = {
        (algo, reward, hpo)
        for algo in ("DQN", "PPO")
        for reward in ("Original", "PBRS")
        for hpo in ("Fixed", "Optuna")
    }
    if observed_cells != expected_cells:
        raise ValueError(f"Factorial matrix incomplete: {observed_cells} != {expected_cells}")

    yaml_partitions = dict(raw.get("seed_partitions") or {})
    for name, expected_seeds in SEED_PARTITIONS.items():
        if name not in yaml_partitions:
            raise ValueError(f"Missing seed partition '{name}' in {matrix_path}")
        actual = tuple(int(s) for s in yaml_partitions[name])
        if actual != expected_seeds:
            raise ValueError(f"Seed partition '{name}' mismatch: {actual} != {expected_seeds}")

    disjoint_groups = (
        "pilot",
        "optuna_train",
        "optuna_eval",
        "pilot_eval",
        "main_test_target_n20",
        "main_eval_periodic",
        "main_eval_final",
    )
    seen: dict[int, str] = {}
    for group_name in disjoint_groups:
        for seed in SEED_PARTITIONS[group_name]:
            if seed in seen:
                raise ValueError(
                    f"Seed {seed} overlaps between '{seen[seed]}' and '{group_name}'"
                )
            seen[seed] = group_name

    if not set(SEED_PARTITIONS["main_test_min_n5"]).issubset(
        set(SEED_PARTITIONS["main_test_target_n10"])
    ):
        raise ValueError("main_test_min_n5 must be a subset of main_test_target_n10")
    if not set(SEED_PARTITIONS["main_test_target_n10"]).issubset(
        set(SEED_PARTITIONS["main_test_target_n20"])
    ):
        raise ValueError("main_test_target_n10 must be a subset of main_test_target_n20")

    return raw
