# Thesis Project

Research project investigating the effect of Potential-Based Reward Shaping (PBRS) on DQN and PPO in a highway-driving reinforcement-learning environment, including the contribution of hyperparameter optimization.

> **Project status:** Phases 0 to 4 completed (`2026-12-01`), post-submission **Passes 1-3, revised Passes 5-6** (`2026-12-07`), live **`53/53` pytest pass** (`2026-12-07`), and interim Pass 1-3 `DRAFT_REPORT.{md,docx,pdf}` sync completed, with Pass 4 minimum `pilot_v2/` desktop reruns (`R4-01`/`R4-02`/optional `R4-03`) queued on the Ubuntu RTX 3050 PC before Phase 5 Stage 5.1 freeze. Enacted **Option B** scope (`highway-fast-v0`, Fixed DQN/PPO configs, `speed_headway_exp` PBRS, `30 x 25k x 2`-seed Optuna `[200, 201]`, `60%` warmup `15k`, DQN `gradient_steps = 1`, PPO `ent_coef >= 1e-3`, `20` test seeds `{1000..1019}` across 4 batches, `T_train = 100k`, disjoint `final_eval_seeds = {6000..6029}`, `tau_R = 23.0`, per-seed IQM/bootstrap CI `seed = 42` & DiD comparisons); Canva Chapter III outline with AI prompt (`docs/PRESENTATION_OUTLINE.md`) and 3-track offline HTML defense trainer (`docs/thesis_defense_trainer.html`) ready for the `8 December 2026` online methodology presentation ahead of Phase 5 execution and ~March 2027 final thesis defense.
> **Researcher:** Axel  
> **Schedule milestones:** UAS submitted `4 December 2026`; online Chapter III methodology defense `8 December 2026`; full experiment execution and final thesis defense targeted around March 2027.

## Research focus

The planned main experiment is a \(2 \times 2 \times 2\) factorial design:

- Algorithm: DQN / PPO
- Reward: original HighwayEnv reward / PBRS-shaped reward
- Hyperparameter strategy: manually tuned fixed configuration / Optuna HPO

This produces eight main experimental conditions after one environment variant is selected during pilot testing.

The environment comparison (Highway-v0 versus Highway-fast-v0) is a **pilot selection study**, not automatically a fourth factor in the main experiment. The variants have different task configurations and must not be described as equivalent implementations that differ only in speed.

## Start here

1. Read [`AGENTS.md`](AGENTS.md) before modifying project files or running experiments.
2. Read [`docs/MILESTONES.md`](docs/MILESTONES.md) for the current phase, task checklist, gates, and unresolved decisions.
3. Read [`docs/RESEARCH.md`](docs/RESEARCH.md) for the current research question, scope, hypotheses, and research decisions.
4. Read [`docs/EXPERIMENT.md`](docs/EXPERIMENT.md) before changing the experimental protocol or code.
5. Read [`docs/LITERATURE.md`](docs/LITERATURE.md) for bibliography status and evidence synthesis.
6. Read [`docs/CHANGELOG.md`](docs/CHANGELOG.md) for the latest handoff and decision history.
7. For thesis prose, follow [`docs/AUTHOR_WRITING_STYLE.md`](docs/AUTHOR_WRITING_STYLE.md) and [`docs/THESIS_GUIDE_2025.md`](docs/THESIS_GUIDE_2025.md).

## Repository map

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── .gitattributes
├── pyproject.toml                        # Pinned Python 3.12 package spec and pytest config
├── requirements.txt                      # Direct pinned runtime and dev requirements
├── requirements-lock.txt                 # Clean Python 3.12 freeze lockfile (67 packages)
├── agents/
│   ├── PERSONA.md
│   └── BEHAVIOR.md
├── docs/
│   ├── CHANGELOG.md                      # Authoritative append-only session & decision log
│   ├── MILESTONES.md                     # Authoritative roadmap, gate checklists & D01-D20
│   ├── RESEARCH.md                       # Authoritative RQs, hypotheses, scope & PBRS math
│   ├── LITERATURE.md                     # Authoritative 103->98 audit, bibliography & synthesis
│   ├── EXPERIMENT.md                     # Authoritative E01-E08 matrix & verified env/SB3 specs
│   ├── ALGORITHMS.md                     # Reference background document
│   ├── AUTHOR_WRITING_STYLE.md           # Authoritative manuscript voice guide
│   ├── DRAFT_REPORT.md                   # Active revised thesis manuscript draft (Chapters I-III complete)
│   ├── DRAFT_REPORT.docx                 # Generated DOCX matching original template & margins
│   ├── DRAFT_REPORT.pdf                  # Generated A4 PDF from DRAFT_REPORT.docx
│   ├── PRESENTATION_OUTLINE.md           # Pass 5 Canva 14-slide outline, B1-B2, 20-item Q&A & Canva AI Prompt
│   ├── thesis_defense_trainer.html       # Pass 6 3-track offline HTML trainer (14x6 slide interruptions, 27-cat bank)
│   ├── figures/                          # Chapter III PNGs (two-branch workflow, raw highway-fast capture, PBRS loop)
│   ├── DRAFT_REPORT_ORIGINAL.md          # Preserved historical draft (not authoritative)
│   ├── HIGHWAY_ENV.md                    # Reference background (superseded on minor 1.12.1 defaults)
│   ├── HYPERPARAMETER.md                 # Reference background (superseded on SB3 2.9.2 DQN defaults)
│   └── THESIS_GUIDE_2025.md              # Institutional STMIK LIKMI formatting & guide
├── papers/                               # 98 verified PDF files
├── configs/
│   ├── environments/
│   │   ├── highway_v0.yaml               # Rejected candidate highway-v0 spec (Pilot P5)
│   │   └── highway_fast_v0.yaml          # Locked highway-fast-v0 spec (selected post-Pilot P5)
│   ├── algorithms/
│   │   ├── dqn_sb3_default.yaml          # SB3 2.9.2 DQN Pilot P1 baseline
│   │   ├── dqn_fixed.yaml                # Frozen DQN Fixed config (P2_DQN_T3) for E01 & E02
│   │   ├── ppo_sb3_default.yaml          # SB3 2.9.2 PPO Pilot P1 baseline
│   │   └── ppo_fixed.yaml                # Frozen PPO Fixed config (P2_PPO_T2) for E05 & E06
│   ├── pilot/                            # Pilot P1-P6 experiment and HPO YAML specifications
│   ├── main/                             # Frozen Phase 5 HPO (hpo_e03..hpo_e08) & E01-E08 configs
│   └── experiments/
│       ├── pbrs_speed_headway_exp.yaml   # Frozen PBRS configuration (validated Pilot P3)
│       ├── experiment_matrix.yaml        # Frozen E01-E08 protocol, registry & seed partitions
│       └── pilot_template.yaml           # Runnable pilot experiment template
├── src/
│   ├── __init__.py
│   ├── environments/                     # Factory and Stage 3.3 verification CLI
│   ├── algorithms/                       # SB3 DQN and PPO factory
│   ├── rewards/                          # Stationary episodic PBRS wrapper and P3 diagnostics CLI
│   ├── evaluation/                       # Unshaped evaluator, driving behavior inspector, and stats helpers
│   ├── utils/                            # Config, seeding, metadata, CSV schemas, checkpoints, draft export, diagram gen
│   ├── hpo.py                            # Optuna study runner and pruning CLI
│   ├── train.py                          # Training and dry-run CLI entry point
│   ├── evaluate.py                       # Standalone unshaped evaluation CLI entry point
│   └── analyze.py                        # Run aggregation and summary CLI entry point
├── experiments/
│   └── pilot/                            # Completed Phase 4 P1-P6 runs & P4 HPO studies
├── results/
│   └── processed/pilot/                  # Pilot P1-P6 CSV/JSON audit summaries & leg_a/all tables
└── tests/
    ├── test_environment.py               # Stage 3.3 environment and CLI smoke tests
    ├── test_algorithms.py                # Stage 3.4 DQN/PPO instantiation, smoke, and eval tests
    ├── test_pbrs.py                      # Stage 3.5 PBRS potential, terminal, and safety tests
    ├── test_reproducibility.py           # Stage 3.6 run manifest, resume, parity, and rerun tests
    └── test_hpo.py                       # Phase 4 multi-env seeding, behavior, diagnostics, and HPO tests
```

All `experiments/pilot/` and `results/processed/pilot/` outputs are now populated; `experiments/main/` and `results/processed/main/` are created when Phase 5 starts.

## Environment setup

Recreate the Python `3.12` virtual environment on each machine from the repository dependency files; never copy `.venv/` between machines:

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements-lock.txt
.venv/bin/pip check
```

For clean high-level installs without host-specific lock pins, `.venv/bin/pip install -r requirements.txt` installs the exact 14 direct package versions validated in Stage 3.1.

## Run commands (Phase 4 verified)

Verify candidate environments (`highway-v0` and `highway-fast-v0`) and run the full 53-test verification suite:

```bash
.venv/bin/python -m src.environments.verify
.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py tests/test_hpo.py
```

Validate a pilot or frozen main YAML configuration without starting training:

```bash
.venv/bin/python -m src.train --config configs/main/e01_dqn_orig_fixed.yaml --dry-run
```

Regenerate `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` from `docs/DRAFT_REPORT.md`:

```bash
.venv/bin/python -m src.utils.export_draft --input docs/DRAFT_REPORT.md --template docs/DRAFT_REPORT_ORIGINAL.docx --docx docs/DRAFT_REPORT.docx --pdf
```

Run Phase 5 HPO studies, fixed/retrained runs, behavior/PBRS audits, standalone unshaped evaluation, or summary aggregation:

```bash
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m src.hpo --config configs/main/hpo_e03_dqn_orig.yaml
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m src.train --config configs/main/e01_dqn_orig_fixed.yaml --seed 1000
.venv/bin/python -m src.evaluation.behavior --config configs/pilot/p5_dqn_highway_fast_v0.yaml --checkpoint experiments/pilot/P5_DQN_Original_HighwayFastV0/seed_100/checkpoints/final
.venv/bin/python -m src.rewards.diagnostics --config configs/pilot/p3_dqn_pbrs.yaml --run-dir experiments/pilot/P3_DQN_PBRS_Candidate/seed_100
.venv/bin/python -m src.evaluate --config configs/pilot/p6_e01_dqn_orig_fixed.yaml --checkpoint experiments/pilot/p6/P6_E01_DQN_Original_Fixed/seed_103/checkpoints/final --train-seed 103
.venv/bin/python -m src.analyze --experiments-dir experiments/pilot/p6 --out-dir results/processed/pilot/p6
```

## Evidence and version-control policy

Version-control source code, configuration, dependency specifications/lockfiles, experiment metadata, logs required to reproduce the analysis, raw and processed result tables, figures, and thesis documents. Do not ignore research evidence merely because it is generated.

Exclude regenerable caches, virtual environments, temporary files, and bulky transient artifacts. Inspect file sizes before deciding how to handle model checkpoints. Use Git LFS only if repository hosting limits require it and the team explicitly chooses it.

Never copy a virtual environment between Linux and Windows or between machines. Recreate it from the project's dependency specification on each machine.

## Important status distinction

- **Confirmed:** explicitly decided or verified.
- **Provisional:** current working choice, still subject to pilot evidence.
- **Open:** not decided.
- **Historical:** belongs to an earlier experiment or draft and must not be silently treated as current evidence.

The milestone and changelog are living project records. Update them when evidence changes a decision.
