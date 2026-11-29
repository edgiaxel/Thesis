# Thesis Project

Research project investigating the effect of Potential-Based Reward Shaping (PBRS) on DQN and PPO in a highway-driving reinforcement-learning environment, including the contribution of hyperparameter optimization.

> **Project status:** Phases 0 (0.1-0.5), 1 (1.1-1.4), and 2 (2.1-2.5) methodology specifications completed on disk; awaiting Axel's Exit Gate reviews before Phase 3 technical implementation and Phase 4 pilots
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

1. Read `AGENTS.md` before modifying project files or running experiments.
2. Read `docs/MILESTONES.md` for the current phase, task checklist, gates, and unresolved decisions.
3. Read `docs/RESEARCH.md` for the current research question, scope, hypotheses, and research decisions.
4. Read `docs/EXPERIMENT.md` before changing the experimental protocol or code.
5. Read `docs/LITERATURE.md` for bibliography status and evidence synthesis.
6. Read `docs/CHANGELOG.md` for the latest handoff and decision history.
7. For thesis prose, follow `docs/AUTHOR_WRITING_STYLE.md` and `docs/THESIS_GUIDE_2025.md`.

## Repository map

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── .gitattributes
├── agents/
│   ├── PERSONA.md
│   └── BEHAVIOR.md
├── docs/
│   ├── CHANGELOG.md                  # Authoritative append-only session & decision log
│   ├── MILESTONES.md                 # Authoritative roadmap, gate checklists & D01-D20
│   ├── RESEARCH.md                   # Authoritative RQs, hypotheses, scope & PBRS math
│   ├── LITERATURE.md                 # Authoritative 103->98 audit, bibliography & synthesis
│   ├── EXPERIMENT.md                 # Authoritative E01-E08 matrix & verified env/SB3 specs
│   ├── ALGORITHMS.md                 # Reference background document
│   ├── AUTHOR_WRITING_STYLE.md       # Authoritative manuscript voice guide
│   ├── DRAFT_REPORT_ORIGINAL.md      # Preserved historical draft (not authoritative)
│   ├── HIGHWAY_ENV.md                # Reference background (superseded on minor 1.12.1 defaults)
│   ├── HYPERPARAMETER.md             # Reference background (superseded on SB3 2.9.2 DQN defaults)
│   └── THESIS_GUIDE_2025.md          # Institutional STMIK LIKMI formatting & guide
├── papers/
├── src/
│   ├── environments/
│   ├── algorithms/
│   ├── rewards/
│   ├── evaluation/
│   └── utils/
├── configs/
│   ├── environments/
│   ├── algorithms/
│   └── experiments/
├── experiments/
│   ├── pilot/
│   └── main/
├── results/
│   ├── raw/
│   ├── processed/
│   ├── figures/
│   └── tables/
├── reports/
│   ├── chapters/
│   └── final/
└── requirements.txt
```

Directories may be created when their phase begins. Do not create empty placeholder files merely to make the tree look complete.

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
