# Thesis Project

Research project investigating the effect of Potential-Based Reward Shaping (PBRS) on DQN and PPO in a highway-driving reinforcement-learning environment, including the contribution of hyperparameter optimization.

> **Project status:** Phases 0 to 3 approved by Axel (`2026-11-30`, `38/38` pytest tests passing across PC and laptop); Phase 6 Chapters I-II drafted (`docs/DRAFT_REPORT.{md,docx,pdf}`); Phase 4 pilots scheduled on home PC
> **Researcher:** Axel  
> **Submission deadline currently stated:** 4 December 2026, 23:59 WIB  
> **Important:** The deadline is a project constraint, not evidence that all experiments can be completed by then.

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
│   ├── DRAFT_REPORT.md                   # Active revised thesis manuscript draft (Chapters I-II, simplified high-level prose)
│   ├── DRAFT_REPORT.docx                 # Generated DOCX matching original template & margins
│   ├── DRAFT_REPORT.pdf                  # Generated A4 PDF from DRAFT_REPORT.docx
│   ├── DRAFT_REPORT_ORIGINAL.md          # Preserved historical draft (not authoritative)
│   ├── HIGHWAY_ENV.md                    # Reference background (superseded on minor 1.12.1 defaults)
│   ├── HYPERPARAMETER.md                 # Reference background (superseded on SB3 2.9.2 DQN defaults)
│   └── THESIS_GUIDE_2025.md              # Institutional STMIK LIKMI formatting & guide
├── papers/                               # 98 verified PDF files
├── configs/
│   ├── environments/
│   │   ├── highway_v0.yaml               # Candidate highway-v0 spec (pending Pilot P5)
│   │   └── highway_fast_v0.yaml          # Candidate highway-fast-v0 spec (pending Pilot P5)
│   ├── algorithms/
│   │   ├── dqn_sb3_default.yaml          # SB3 2.9.2 DQN Pilot P1 baseline
│   │   └── ppo_sb3_default.yaml          # SB3 2.9.2 PPO Pilot P1 baseline
│   └── experiments/
│       ├── pbrs_speed_headway_exp.yaml   # Approved candidate PBRS configuration
│       ├── experiment_matrix.yaml        # E01-E08 registry & disjoint seed partitions
│       └── pilot_template.yaml           # Runnable pilot experiment template
├── src/
│   ├── __init__.py
│   ├── environments/                     # Factory and Stage 3.3 verification CLI
│   ├── algorithms/                       # SB3 DQN and PPO factory
│   ├── rewards/                          # Stationary episodic PBRS wrapper
│   ├── evaluation/                       # Strict unshaped evaluator and statistical helpers
│   ├── utils/                            # Config, seeding, metadata, CSV schemas, checkpoints, draft export
│   ├── train.py                          # Training and dry-run CLI entry point
│   ├── evaluate.py                       # Standalone unshaped evaluation CLI entry point
│   └── analyze.py                        # Run aggregation and summary CLI entry point
└── tests/
    ├── test_environment.py               # Stage 3.3 environment and CLI smoke tests
    ├── test_algorithms.py                # Stage 3.4 DQN/PPO instantiation, smoke, and eval tests
    ├── test_pbrs.py                      # Stage 3.5 PBRS potential, terminal, and safety tests
    └── test_reproducibility.py           # Stage 3.6 run manifest, resume, and seed rerun tests
```

`experiments/`, `results/`, and `reports/` are created only when their phase runs begin so no empty placeholders sit in the repository.

## Environment setup (PC and laptop)

Recreate the Python `3.12` virtual environment on each machine from the repository dependency files; never copy `.venv/` between machines:

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements-lock.txt
.venv/bin/pip check
```

For clean high-level installs without host-specific lock pins, `.venv/bin/pip install -r requirements.txt` installs the exact 14 direct package versions validated in Stage 3.1.

## Run commands (Phase 3 verified)

Verify candidate environments (`highway-v0` and `highway-fast-v0`) and run the full Phase 3 verification suite:

```bash
.venv/bin/python -m src.environments.verify
.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py
```

Validate a pilot or experiment YAML configuration without starting training:

```bash
.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run
```

Regenerate `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` from `docs/DRAFT_REPORT.md`:

```bash
.venv/bin/python -m src.utils.export_draft --input docs/DRAFT_REPORT.md --template docs/DRAFT_REPORT_ORIGINAL.docx --docx docs/DRAFT_REPORT.docx --pdf
```

Run training, resume an interrupted run, restart into a numbered attempt directory, evaluate unshaped checkpoints, or aggregate run summaries (once Phase 4 pilots begin):

```bash
.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml
.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --seed 100 --resume-from experiments/pilot/P1_DQN_Original_Pilot/seed_100/checkpoints/interrupted
.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --seed 100 --allow-restart
.venv/bin/python -m src.evaluate --config configs/experiments/pilot_template.yaml --checkpoint experiments/pilot/P1_DQN_Original_Pilot/seed_100/checkpoints/final
.venv/bin/python -m src.analyze --experiments-dir experiments/pilot --out-dir results/processed/pilot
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
