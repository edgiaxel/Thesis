# Project Changelog and Session Handoffs

This is an append-only decision and handoff record. Add newest entries at the top. Do not silently rewrite historical entries; if an entry was wrong, add a correction entry that references it.

For each meaningful session, record:
- Date/time and agent/session identifier if useful.
- Phase/stage.
- Work performed.
- Files changed.
- Evidence/verification.
- Decisions made or changed.
- Open questions/blockers.
- Next exact action.
- Whether Axel approved the change.

---

## 2026-11-30 03:20 +07:00: Phase 0-2 approvals and Phase 3 (Stages 3.1-3.3) software inventory, code architecture, and environment verification

### 1. Summary of work done
- **Phase 0-2 Exit Gate approvals:** Recorded Axel's approval of `docs/RESEARCH.md` §10, `docs/EXPERIMENT.md` Stages 2.1-2.5 and Pilot-to-Main freeze criteria, and Phase 0-2 Exit Gates in `docs/MILESTONES.md`, keeping all 98 PDFs in `papers/` intact and keeping advisor sign-off on final title / `THESIS_GUIDE_2025.md` tracked prior to manuscript submission.
- **Stage 3.1 (Software and hardware inventory):** Documented complete workstation OS/kernel (`Ubuntu 26.04.1 LTS`, `Linux 7.0.0-44-generic x86_64`), CPU/RAM (`AMD Ryzen 3 3100`, `8` threads, `31.26 GiB`), GPU/CUDA (`NVIDIA GeForce RTX 3050`, `6144 MiB`, driver `595.99.02`, CUDA `13.2`, cuDNN `9.26.0.51`), and exact Python `3.12.16` library versions in `docs/EXPERIMENT.md` §2.1. Created `pyproject.toml`, `requirements.txt` (14 direct pins), and `requirements-lock.txt` (67 clean freeze pins), and verified clean installation in `/tmp/thesis-clean-venv-test`.
- **Stage 3.2 (Modular code architecture):** Implemented explicit YAML configurations under `configs/` (`environments/`, `algorithms/`, `experiments/`) and modular Python modules under `src/` (`utils/`, `rewards/`, `environments/`, `algorithms/`, `evaluation/`, `train.py`, `evaluate.py`, `analyze.py`), plus updated `README.md` with laptop/PC setup and CLI commands.
- **Stage 3.3 (Environment verification):** Implemented `src/environments/verify.py` and `tests/test_environment.py`, validating registration (`max_episode_steps=None`), `(5, 5) float32` normalized kinematics, `Discrete(5)` meta-actions, 24-shared/5-diff config alignment, `terminated` vs `truncated` flags, headless stepping (`DISPLAY=""`, `SDL_VIDEODRIVER="dummy"`), fixed-seed determinism, and `src.train --dry-run` on both `highway-v0` and `highway-fast-v0`.

### 2. Every execution and verification run performed (2026-11-30, WIB +07:00)
1. **~03:07-03:10 WIB | Hardware, OS, `.venv` freeze & `HighwayEnv` termination probe:** Recorded CPU/RAM/GPU/CUDA metadata, ran `.venv/bin/pip freeze` and `.venv/bin/pip check` (`No broken requirements found`), verified `git ls-remote origin`, and confirmed deterministic stepping plus `terminated`/`truncated` behavior across `highway-v0` and `highway-fast-v0`.
2. **~03:13-03:15 WIB | Clean Python 3.12 venv installation & lockfile:** Ran `python3.12 -m venv /tmp/thesis-clean-venv-test && /tmp/thesis-clean-venv-test/bin/pip install -r requirements.txt && /tmp/thesis-clean-venv-test/bin/pip check`, verified all 14 pinned package versions plus `torch.cuda.is_available() == True`, and froze 67 packages to `requirements-lock.txt`.
3. **~03:17-03:18 WIB | Stage 3.3 verification CLI, dual-venv pytest, & dry-run:**
   - `.venv/bin/python -m src.environments.verify`: `[PASS] highway-v0`, `[PASS] highway-fast-v0`, `24 shared keys, 5 differing keys`.
   - `.venv/bin/pytest -v tests/test_environment.py`: `12 passed in 13.68s`.
   - `/tmp/thesis-clean-venv-test/bin/pytest -v tests/test_environment.py`: `12 passed in 14.21s`.
   - `/tmp/thesis-clean-venv-test/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run`: exit 0 JSON output (`dry_run=true`, `experiment_id="P1_DQN_Original_Pilot"`, `env_id="highway-fast-v0"`); removed `/tmp/thesis-clean-venv-test`.
4. **~03:20-03:22 WIB | Documentation sync, automated gate, signed commit & push:** Synced `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `README.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md`, verified preservation/antislop/pytest gate, created signed commit on `main`, and pushed `origin main`.

### 3. Files created, modified, and preserved
- **Created:** `pyproject.toml`, `requirements.txt`, `requirements-lock.txt`, `configs/environments/highway_v0.yaml`, `configs/environments/highway_fast_v0.yaml`, `configs/algorithms/dqn_sb3_default.yaml`, `configs/algorithms/ppo_sb3_default.yaml`, `configs/experiments/pbrs_speed_headway_exp.yaml`, `configs/experiments/experiment_matrix.yaml`, `configs/experiments/pilot_template.yaml`, `src/__init__.py`, `src/train.py`, `src/evaluate.py`, `src/analyze.py`, `src/utils/__init__.py`, `src/utils/config.py`, `src/utils/seeding.py`, `src/utils/metadata.py`, `src/utils/logging_schema.py`, `src/utils/checkpoints.py`, `src/rewards/__init__.py`, `src/rewards/pbrs.py`, `src/environments/__init__.py`, `src/environments/factory.py`, `src/environments/verify.py`, `src/algorithms/__init__.py`, `src/algorithms/factory.py`, `src/evaluation/__init__.py`, `src/evaluation/evaluator.py`, `src/evaluation/analysis.py`, `tests/test_environment.py`.
- **Modified:** `README.md`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** Zero premature `experiments/`, `results/`, or `reports/` dirs created; all 98 PDFs in `papers/`, `docs/LITERATURE.md`, historical `docs/CHANGELOG.md` entries, `docs/DRAFT_REPORT_ORIGINAL.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/ALGORITHMS.md`, `docs/HIGHWAY_ENV.md`, `docs/HYPERPARAMETER.md`, `docs/THESIS_GUIDE_2025.md`, `agents/*`, and `docs/MILESTONES.md` lines 10-15 preserved verbatim.

### 4. Decisions approved vs open / what has not been done
- **Approved by Axel (2026-11-30):** Phase 0-2 Exit Gates, `RESEARCH.md` §10, `EXPERIMENT.md` Stages 2.1-2.5 (Option A primary / Option B fallback HPO objective, candidate `speed_headway_exp` PBRS equation, Holm-Bonferroni + ART ANOVA stats), and Pilot-to-Main freeze criteria.
- **Not done / Open (`[-]` & `[ ]`):** Laptop `git pull` and `.venv` recreation verification (`Stage 0.1`, `Stage 3.1`); Phase 3 Stages 3.4 (algorithm smoke tests), 3.5 (PBRS unit test suite), and 3.6 (resumability/reproducibility rerun tests); Phase 4 Pilots P1-P6 & empirical freezes (`highway-v0` vs `highway-fast-v0`, Fixed HPs, Optuna budgets, `N=5` vs `N=10`, `T_train`, `tau_R`, `tau_c`); Phase 5 `E01`-`E08` main experiments & stats; Phase 6 thesis manuscript.

### 5. Risks & limitations
- Laptop hardware/OS/CUDA differences may require CPU/driver adjustments if `torch==2.15.0` CUDA wheels differ on the laptop; `requirements.txt` and `requirements-lock.txt` assume Python `3.12.x` on Linux `x86_64` with CUDA `13.2` runtime packages.
- Algorithm smoke tests (Stage 3.4), PBRS wrapper unit tests (Stage 3.5), and replay-buffer resumability checks (Stage 3.6) are implemented in `src/` architecture but intentionally not yet unit-tested or executed per Stage 3.1-3.3 scope boundary.

### 6. Expected next phase & exact next action
- **Expected next phase:** Continue **Phase 3 Stages 3.4 to 3.6** (algorithm verification, PBRS unit tests, and resumability/reproducibility tests) on Axel's laptop, followed by Phase 4 Pilots P1-P6.
- **Immediate next action:** On laptop, run `git pull origin main`, create clean Python `3.12` venv (`python3.12 -m venv .venv && .venv/bin/pip install -r requirements-lock.txt && .venv/bin/pip check`), run `.venv/bin/pytest -v tests/test_environment.py`, and implement/execute Stages 3.4 to 3.6.

---

## 2026-11-30 01:56 +07:00: Phase 2 (Stages 2.1-2.5) execution: Factorial protocol, HPO fairness, env benchmarks, candidate PBRS math, and statistical plan

### 1. Summary of work done
- **Stage 2.1 (Main factorial design):** Formalized permanent `E01`-`E08` factorial matrix, explicit IV/DV/CV table, independent trained `seed` unit of analysis (nested evaluation episodes averaged per seed first), interaction contrasts (`R x H`, `A x R`, `A x H`, `A x R x H`), and exclusion of environment variant as a fourth factorial factor in `docs/EXPERIMENT.md` §1.
- **Stage 2.2 (Fairness & hyperparameter strategy):** Codified `SB3 2.9.2` defaults as Pilot P1 reference baselines (`§4`), Pilot P2 manual fixed tuning protocol with strict `E01==E02` and `E05==E06` parity (`§5.1`), independent Optuna HPO across `E03, E04, E07, E08` with equal per-algorithm budgets, justified DQN/PPO candidate search spaces, unshaped `mean_R_env` validation objective (posing Option A primary vs Option B safety fallback for Axel), seeded `TPESampler` + `>=40%` warmup `MedianPruner`, frozen PBRS coefficients outside HPO, disjoint evaluation-seed retraining (`§§5.2-5.3`).
- **Stage 2.3 (Environment selection protocol):** Verified local hardware (`8` CPU cores, `NVIDIA GeForce RTX 3050`), inspected Gymnasium `highway-v0` (`HighwayEnv`) vs `highway-fast-v0` (`HighwayEnvFast`) registration (`max_episode_steps=None`), compared all `29` config keys & semantic impacts across the 5 differences, measured pre-pilot env-only throughput (`11.53x` ratio: `3.26`/`3.27` vs `37.59`/`37.58 steps/s`), and specified the Pilot P5 selection protocol (`§2`).
- **Stage 2.4 (PBRS methodological specification):** Specified an explicit candidate proposal for `speed_headway_exp` over `(5, 5)` normalized `Kinematics` observations (Gaussian speed alignment + exponential headway clearance + clear-lane continuity fallback), analyzed Markov sufficiency vs 4-neighbor occlusion boundary, derived `[0, alpha]` / `[-alpha, gamma*alpha]` bounds, enforced `gamma_shaping == gamma_algo`, specified `terminated` ($\Phi=0$) vs `truncated` continuation branches, and defined `info["pbrs"]` + episode separation logging and unit-test contracts (`§3`).
- **Stage 2.5 (Evaluation & statistical plan):** Allocated disjoint seed ranges (`100-109` pilot, `200-209` Optuna, `1000-1009` main `N=5`/`N=10`, `5000-5029` eval), candidate `200k` training horizon & replay-buffer resumability rule (`§6`), exact unshaped return / mutually exclusive outcome rates (`collision + offroad + success == 1.0`) / step-weighted mean speed / pre-registered dual-criterion `T_thresh` / `IQM` & `B=10,000` bootstrap 95% CIs (`§7`), Holm-Bonferroni permutation/bootstrap contrasts + secondary 3-way/ART ANOVA + `N=5` power disclaimer + `failed_infra`/`failed_nan` missing-data policy (`§8`).

### 2. Every execution and verification run performed (2026-11-30, WIB +07:00)
1. **~01:49-01:50 WIB | `highway-env 1.12.1` registration, `KinematicObservation`, & hardware check:** Verified `gym.spec` (`max_episode_steps=None` on both candidates), all 29 resolved config keys, `(5, 5) float32` normalized observations, `info` keys (`speed`, `crashed`, `action`, `rewards`), `Vehicle.MAX_SPEED=40.0`, `AbstractLane.DEFAULT_WIDTH=4`, `AbstractEnv.PERCEPTION_DISTANCE=200.0`, `features_range` (`y` `[-16,16]` vs `[-12,12]`), and `8` CPU cores + `NVIDIA GeForce RTX 3050` CUDA GPU.
2. **~01:50-01:51 WIB | Pre-pilot env-only wall-clock stepping benchmarks (`seed=42`, `IDLE` action):**
   - `100`-step benchmark: `highway-v0` ran in `30.669 s` (`3.26 steps/s`, `term=4, trunc=0`); `highway-fast-v0` ran in `2.660 s` (`37.59 steps/s`, `term=5, trunc=1`).
   - `40`-step replication + reset timing: `highway-v0` reset `0.014 s`, stepped in `12.245 s` (`3.27 steps/s`, `term=2, trunc=0`); `highway-fast-v0` reset `0.007 s`, stepped in `1.064 s` (`37.58 steps/s`, `term=1, trunc=1`), establishing `11.53x` raw simulator speedup before training overhead.
3. **~01:54-01:56 WIB | Phase 2 specification & documentation sync:** Rewrote `docs/EXPERIMENT.md` (§§1-10), cross-linked `docs/RESEARCH.md` (§§7.8, 10), updated `README.md`, and synchronized `docs/MILESTONES.md` and `docs/CHANGELOG.md` (followed immediately by post-edit automated verification gate and local signed commit on `main`).

### 3. Files modified and preserved
- **Modified:** `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** Zero new `.md` files created; no premature `src/`, `configs/`, `experiments/`, `results/`, or `reports/` directories created; `papers/` (`98` PDFs), `docs/LITERATURE.md`, historical `CHANGELOG.md` entries, `DRAFT_REPORT_ORIGINAL.md`, `AUTHOR_WRITING_STYLE.md`, `ALGORITHMS.md`, `HIGHWAY_ENV.md`, `HYPERPARAMETER.md`, `THESIS_GUIDE_2025.md`, `agents/PERSONA.md`, `agents/BEHAVIOR.md`, and `MILESTONES.md` lines 10-15 preserved verbatim.

### 4. Decisions proposed vs open / what has not been done
- **Proposed in spec (unfrozen pending Axel approval):** Two-sided HPO safety Option A vs B (`§5.2`), candidate `speed_headway_exp` equation & defaults (`§3.2`), disjoint seed partition numbering (`§6.1`), and two-tier Holm-Bonferroni + ART ANOVA analysis framework (`§8.1`).
- **Not done / Open (`[-]` & `[!]`):** Phase 0-2 Exit Gate approvals; empirical Pilot P5 RL environment comparison & selection (`[-]`, awaits Phase 3 implementation); Phase 3 software implementation (`src/`, unit tests, smoke tests); Phase 4 Pilots P1-P6 & parameter freeze (`tau_R`, `tau_c`, Fixed HPs, Optuna trial count/horizon, `N=5` vs `N=10`, `T_train`); Phase 5 `E01`-`E08` execution & statistical tests; Phase 6 Indonesian thesis manuscript.

### 5. Risks & limitations
- Single-env `highway-v0` physics (`3.26 steps/s`) projects `~682 h` for `40 x 200k` steps before backprop overhead, signaling probable infeasibility vs `highway-fast-v0` (`~59 h` lower bound) unless vectorized throughput justifies it in Pilot P5.
- If workstation compute caps final seed count at `N=5` per cell, factorial power is restricted to large effect sizes (`Colas et al., 2018`).
- `KinematicObservation` 4-neighbor truncation can shift `d_front` to clear-lane (`1.0`) in dense multi-lane clusters; Pilot P3 must monitor boundary frequency.

### 6. Expected next phase & exact next action
- **Expected next phase:** Axel reviews and approves Phase 0-2 Exit Gates, then **Phase 3 (Technical architecture, `src/` pipeline, Gymnasium PBRS wrapper + unit/smoke tests)** leading into **Phase 4 (Pilots P1-P6 and freeze)**.
- **Immediate next action:** Axel reviews [`docs/EXPERIMENT.md`](EXPERIMENT.md) (§§1-10) and [`docs/MILESTONES.md`](MILESTONES.md) Phase 0-2 Exit Gates, confirms `speed_headway_exp` candidate equation and HPO Objective Option A vs B, and authorizes Phase 3 implementation.

---

## 2026-11-30 01:28 +07:00: Phase 1 (Stages 1.1-1.4) execution: Problem audit, Chapter II theory, research gap, aligned RQs/H1-H4, and outlines

### 1. Summary of work done
- **Stage 1.1 (Research problem & Chapter I audit):** Audited every major claim and citation in `docs/DRAFT_REPORT_ORIGINAL.md` (lines 1-226) against `docs/LITERATURE.md` and `.venv` package inspections in `docs/RESEARCH.md` §2.1, authored a neutral background narrative and explicit `Known vs Uncertain` breakdown in §2.2 without assuming PBRS improvement ahead of data.
- **Stage 1.2 (Chapter II theoretical foundation):** Built `docs/RESEARCH.md` §§7.1-7.12 featuring a Unified Symbol & Notation Table (separating DQN exploration $\epsilon$ from PPO clip threshold $\varepsilon_{\text{clip}}$), formal MDP and Gymnasium `terminated`/`truncated` semantics, verified `stable-baselines3 2.9.2` DQN Huber-loss and PPO clipped-surrogate + `GAE(lambda)` equations, `Ng et al. (1999)` + `Grześ (2017)` $\Phi(s_{\text{terminal}})=0$ + `Wiewiora (2003)` + `Müller & Kudenko (2025)` + `Gupta et al. (2023)` PBRS theory, HPO and Optuna concepts, verified `highway-env 1.12.1` reward/kinematics mechanics, and evaluation/statistical foundations.
- **Stage 1.3 (Research gap & contribution):** Built a 15-study PBRS comparative matrix (`§6.1`), a 14-study autonomous-driving DQN/PPO and HPO comparative matrix (`§6.2`), a mechanistic two-factor gap argument rejecting novelty-by-rarity (`§6.3`), and bounded contribution/non-claim statements (`§6.4`) marked candidate pending Axel's sign-off.
- **Stage 1.4 (RQs, objectives, hypotheses, scope & chapter outlines):** Formulated main question `RQ0`, sub-questions `RQ1`-`RQ4`, objectives `RO1`-`RO6`, two-sided working hypotheses `H1`-`H4` with justification (`§§4.1-4.4`), a 1-to-1 Alignment Matrix (`§4.5`, cross-linked in `EXPERIMENT.md` §1), refined scope/exclusions with qualified `Huang et al. (2022)` A2C rationale (`§5`), and Bahasa Indonesia Bab I/II manuscript outlines aligned with `AUTHOR_WRITING_STYLE.md` and `THESIS_GUIDE_2025.md` §1.4 Form 4 (`§8`).

### 2. Every execution and verification run performed (2026-11-30, WIB +07:00)
1. **~01:22-01:24 WIB | Phase 1 documentation & runtime code inspection:** Read `MILESTONES.md`, `RESEARCH.md`, `EXPERIMENT.md`, `DRAFT_REPORT_ORIGINAL.md`, `THESIS_GUIDE_2025.md`, `AUTHOR_WRITING_STYLE.md`, `ALGORITHMS.md`, and `HIGHWAY_ENV.md`; executed `.venv` inspection of `SB3 2.9.2` (`DQN.train`, `PPO.train`, `RolloutBuffer.compute_returns_and_advantage`) and `highway-env 1.12.1` (`HighwayEnv._rewards`, `HighwayEnv._reward`, `KinematicObservation` shape `(5, 5)` features `['presence', 'x', 'y', 'vx', 'vy']`, `DiscreteMetaAction.ACTIONS_ALL`). Outcome: verified exact loss functions, GAE formula, reward normalization, and `HIGHWAY_ENV.md` line discrepancies.
2. **~01:26-01:28 WIB | Authoritative doc authoring & tracker sync:** Wrote `docs/RESEARCH.md` §§1-10, updated cross-references in `docs/EXPERIMENT.md` §1 and `README.md`, and synchronized `docs/MILESTONES.md` (Phase 1 checkboxes `[x]` / `[!]`, handoff, and run log) and `docs/CHANGELOG.md` (with post-edit automated verification gate on citations, symbols, antislop rules, and preserved files + local signed commit executed immediately after).

### 3. Files modified and preserved
- **Modified:** `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Unchanged / Preserved:** No new unapproved `.md` files created (`AGENTS.md` §6); `papers/` (`98` PDFs) untouched; historical `CHANGELOG.md` entries untouched; `DRAFT_REPORT_ORIGINAL.md`, `AUTHOR_WRITING_STYLE.md`, `ALGORITHMS.md`, `HIGHWAY_ENV.md`, `HYPERPARAMETER.md`, `THESIS_GUIDE_2025.md`, `agents/PERSONA.md`, `agents/BEHAVIOR.md`, and `MILESTONES.md` lines 10-15 preserved verbatim.

### 4. Decisions made vs open / what has not been done
- **Made (specification wording, not method locks):** Adopted unified symbol convention (`epsilon` vs `varepsilon_clip`), neutral two-sided hypothesis framing `H1`-`H4`, Form 4 thesis framing bridge (`THESIS_GUIDE_2025.md` §1.4), and 1-to-1 `RQ -> RO -> H -> Variables -> Analysis` alignment structure in `docs/RESEARCH.md` awaiting researcher review.
- **Not done / Open (`[!]`):** All Phase 0 Exit Gate decisions (`Sutton_1998` deletion, 15 peripheral PDF pruning decision, optional `Engstrom et al., 2020` PDF, remote `git push` + second-machine clone/pull); all Phase 1 Exit Gate approvals (`RESEARCH.md` §10: title, gap, RQs/H1-H4, Chapter II framework, Bab I/II outlines, advisor confirmation on `THESIS_GUIDE_2025.md` Bab II/III/IV & APA vs Harvard Lampiran 5); all Phase 2-5 locks (`highway-v0` vs `highway-fast-v0` pilot, `speed_headway_exp` math & terminal clamping, Fixed HPs, Optuna search spaces & budgets, seed count, timestep budget, `src/` pipeline, experiments, analysis, manuscript).

### 5. Risks & limitations
- Hypotheses `H1`-`H4` remain two-sided exploratory hypotheses until Phase 2 locks and experimental data determine empirical effect signs and variance across `E01`-`E08`.
- `THESIS_GUIDE_2025.md` chapter structure (`2.1`/`2.3` and Bab III/IV) and Lampiran 5 citation formatting conflict with empirical ML conventions and require explicit thesis-advisor sign-off prior to Indonesian manuscript drafting.

### 6. Expected next phase & exact next action
- **Expected next phase:** Phase 0 & Phase 1 Exit Gate review by Axel, followed by **Phase 2 (Research design, `speed_headway_exp` PBRS mathematical specification, HPO protocol lock, and Phase 2 pilot plan)**.
- **Immediate next action:** Axel reviews [`docs/RESEARCH.md`](RESEARCH.md) (§§1-10) and [`docs/MILESTONES.md`](MILESTONES.md) Phase 0/1 Exit Gates, confirms title/scope/gap/PBRS direction and `THESIS_GUIDE_2025.md` advisor questions, and approves entry into Phase 2.

---

## 2026-11-30 01:08 +07:00: Phase 0 (Stages 0.1-0.5) execution: Git baseline, corpus cleanup, synthesis, and doc reconciliation

### 1. Summary of work done
- **Stage 0.1 (Repository preservation):** Created `.gitignore` and `.gitattributes`, verified `.venv/` exclusion, created signed baseline commit `439bad39a3b06b0c6200e9021dca3a18410b6694` and tag `backup/pre-phase0-cleanup` on `main`, audited parent workspace and `.venv` package environment, and assessed LFS need (~124 MB corpus, max file ~14.98 MB, no LFS needed in Phase 0).
- **Stage 0.2 (Corpus audit & deduplication):** Hashed and inspected all 103 initial PDFs in `papers/`, removed 5 verified duplicates (1 byte-identical copy of Henderson et al., 2018 misnamed as Engstrom et al., 2020; 4 Ghostscript re-encoded near-duplicates), renamed all 98 retained PDFs to portable ASCII `Author_Year_ShortTitle.pdf`, and logged the complete 103-row mapping and SHA-256 inventory in `docs/LITERATURE.md` §1.
- **Stages 0.3-0.4 (Bibliography & literature synthesis):** Populated `docs/LITERATURE.md` with 97 full APA 7th records (§2.1, sorted A-Z; unprinted fields tagged `[VERIFY]`), 1 incomplete excerpt flagged for deletion (`Sutton_1998_RLIntroductionIndexExcerpt.pdf` in §2.2), 1 missing source note (`Engstrom et al., 2020` in §2.3), 4 verified `.venv` software/documentation entries (§2.4), thematic synthesis across §§3.1-3.9 (`37 Core + 45 Supporting` prioritized, `15 Peripheral` retained pending approval), a 45-study synthesis matrix (§4), a 6-step candidate research-gap argument (§5), and APA 7th checks (§6).
- **Stage 0.5 (Document reconciliation):** Reconciled `docs/EXPERIMENT.md` (§§2-4), `docs/RESEARCH.md` (§§8, 13-14), and `README.md` using verified runtime inspection (`highway-env 1.12.1`, `stable-baselines3 2.9.2`, `gymnasium 1.4.0`, `optuna 5.1.0`) while leaving all preserved source/historical docs untouched.

### 2. Every execution and verification run performed (2026-11-30, WIB +07:00)
1. **~00:37-00:46 WIB | Git, parent workspace, Python `.venv`, `highway-env`, and `SB3` source inspection:** Inspected `.venv/bin/python` (`Python 3.12.16`, `torch 2.15.0+cu132` with CUDA True, `gymnasium 1.4.0`, `highway-env 1.12.1`, `stable-baselines3 2.9.2`, `optuna 5.1.0`, `numpy 2.5.4`, `pandas 3.1.1`, `scipy 1.18.1`), `HighwayEnv` vs `HighwayEnvFast` source code (`default_config`, `_rewards`, `_reward`, `_is_terminated`, `_is_truncated`), and `SB3 2.9.2` `DQN`/`PPO` `__init__` signatures. Outcome: identified conflicts vs `HIGHWAY_ENV.md` and `HYPERPARAMETER.md`.
2. **~00:50 WIB | Baseline Git setup & signed root commit:** Created `.gitignore` and `.gitattributes`, checked `git status --ignored -s` (`!! .venv/`), committed baseline `439bad39a3b06b0c6200e9021dca3a18410b6694`, tagged `backup/pre-phase0-cleanup`, verified `git log -n 1 --show-signature` (`Good "git" signature` ED25519).
3. **~00:50 WIB | Phase 0.2 deduplication & portable renaming script:** Hashed all 103 PDFs, deleted 5 verified duplicates, renamed 98 PDFs to `Author_Year_ShortTitle.pdf`, saved scratch manifest `papers_manifest_103.json`, and ran `pdfinfo` on all 98 files -> `STAGE_0_2_PASS: 103 -> 5 duplicates removed -> 98 portable PDFs verified with pdfinfo.`
4. **~00:52-00:58 WIB | Corpus extraction & targeted source checks:** Built `corpus_extract.txt` (622 lines across 98 PDFs), visually verified all 10 rendered pages of `Ng_1999_PolicyInvarianceRewardShaping.pdf`, ran `pip show` / `importlib.metadata` checks, and ran `pdftotext` targeted extractions on `Ibrahim_2024`, `Setiawan_2024`, `Behboudian_2022`, `Henderson_2018`, `Andrychowicz_2021`, `Huang_2022`, `Falkner_2018`, `Jordan_2020`, `Lazzaroni_2024`, `Forneris_2024`, `Ghasemi_2025` (§3.6 pp. 140-142), `Liu_2026` (§§6.1-8.2), `Muller_2025` (§5), `Ito_2026`, `Ozkaya_2026`, `Ye_2026`, and `Pineau_2020`.
5. **~00:54-01:08 WIB | Authoritative doc generation, sync & verification gate:** Wrote `docs/LITERATURE.md` (§§1-6), reconciled `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, and `README.md`, synchronized `docs/MILESTONES.md` and `docs/CHANGELOG.md`, and executed the final automated verification gate (all 98 PDFs + SHA-256 + `pdfinfo` + tier sums + citation matching + zero em dashes/buzzwords + preservation diff against `backup/pre-phase0-cleanup`) followed by local signed commit on `main` without pushing.

### 3. Files created, modified, renamed, or deleted
- **Created:** `.gitignore`, `.gitattributes`.
- **Modified:** `docs/LITERATURE.md`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Papers deleted (5 duplicates):** `Implementation Matters in Deep Policy Gradients.pdf` (exact copy of Henderson et al., 2018); Ghostscript copies `Automated Parking in CARLA_ a Deep Reinforcement Learning-based Approach.pdf`, `RLRom_ Monitoring and Training Reinforcement Learning Agents using Signal Temporal Logic.pdf`, `Uncertainity and Noise Aware Decision Making for Autonomous Vehicles - A Bayesian Approach.pdf`, `VIRAL_ VISION-GROUNDED INTEGRATION FOR REWARD DESIGN AND LEARNING.pdf`.
- **Papers renamed:** All 98 remaining files in `papers/` renamed to portable `Author_Year_ShortTitle.pdf` per `docs/LITERATURE.md` §1.3.
- **Preserved untouched:** `docs/DRAFT_REPORT_ORIGINAL.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/ALGORITHMS.md`, `docs/HIGHWAY_ENV.md`, `docs/HYPERPARAMETER.md`, `docs/THESIS_GUIDE_2025.md`, `agents/PERSONA.md`, `agents/BEHAVIOR.md`, historical baseline `CHANGELOG.md` entry, `MILESTONES.md` researcher template block (lines 10-15).

### 4. Decisions made vs still open
- **Made:** Baseline Git commit/tag scheme; `.venv/` excluded from Git; Phase 0 Git LFS omitted (`~124 MB`, max ~`14.98 MB`); corrected `SB3 2.9.2` (`learning_starts=100`, `n_steps=1`) and `highway-env 1.12.1` (`offscreen_rendering: True`, `neighbour_vehicles_connected_lanes: False`) recorded; `Huang et al. (2022)` nuance refined for A2C exclusion; full document authority map established in `docs/RESEARCH.md` §13.
- **Still open (`[!]`) / What has not been done:** Axel's approval of Phase 0 Exit Gate, deletion of incomplete `Sutton_1998_RLIntroductionIndexExcerpt.pdf`, pruning vs retention of 15 peripheral papers, optional acquisition of missing `Engstrom et al. (2020)` PDF, external `[VERIFY]` lookup for unprinted venue pages/DOIs, advisor confirmation on `THESIS_GUIDE_2025.md` Bab III/IV & APA style, remote `git push origin main` + second-machine clone/pull test, and all Phase 1-5 experimental locks (`highway-v0` vs `highway-fast-v0`, `speed_headway_exp` / PBRS formula, fixed HPs, Optuna search space, seeds, timesteps).

### 5. Risks & limitations
- Some journal pagination/DOI values not printed inside downloaded PDFs remain marked `[VERIFY]` rather than inferred.
- Several corpus results rely on non-peer-reviewed preprints (`Ma_2025`, `Sachdeva_2024`) or student theses (`Ghasemi_2025`, `Liu_2026`); both are explicitly labeled.
- Second-machine clone/pull verification (`Stage 0.1`) could not run locally without pushing to `origin`.

### 6. Expected next phase & exact next action
- **Expected next phase:** Phase 0 Exit Gate review by Axel, then **Phase 1 (Research discovery, methodology lock, and Phase 1 pilot setup)**.
- **Immediate next action:** Axel reviews `docs/LITERATURE.md` §§1-6, `docs/RESEARCH.md` §13, `docs/EXPERIMENT.md` §§2-4, and approves `Sutton_1998` deletion + peripheral triage + Phase 0 Exit Gate (`push` to `origin` and test clone/pull on second machine when ready).

---

## 2026-11-30 — Initial project workflow reset and planning baseline

**Phase:** Phase 0 planning / milestone definition  
**Status:** Planning baseline drafted; not yet validated against the actual repository contents.

### Context
Axel is reorganizing an existing thesis repository rather than starting research from zero. Earlier code and experimental results exist, but the active implementation and workflow are to be rebuilt in a cleaner repository. Historical evidence should be preserved where useful rather than automatically deleted.

### Decisions recorded
- Main experiment is a \(2 \times 2 \times 2\) design: DQN/PPO × Original/PBRS × Fixed/Optuna = eight configurations.
- Highway-v0 versus Highway-fast-v0 is a pilot environment-selection question, not automatically a fourth main factor.
- Fixed settings are to be manually investigated, justified, and frozen; SB3 defaults remain a starting/reference baseline rather than being assumed optimal.
- Optuna is intended to optimize Original and PBRS conditions independently for each algorithm, subject to feasible and fair budgets.
- PBRS potential parameters are initially kept outside Optuna.
- PBRS adds a potential-based shaping term; the original environment reward remains intact.
- `speed_headway_exp` is a candidate potential only. Its exact equation and implementation are unresolved.
- Five independent seeds is the initial planning target; final seed count is open.
- 200,000 timesteps was previously considered; final training budget is pilot-dependent.
- Pilot evaluation starts around 10 episodes; main evaluation target is 20–30 if feasible.
- Final evaluation uses original unshaped reward.
- Evaluation includes performance, safety, learning efficiency, stability, and training cost.
- A factorial analysis is intended if data and assumptions support it.
- `AUTHOR_WRITING_STYLE.md` remains the writing-style authority.
- `PERSONA.md` and `BEHAVIOR.md` define conversational mode; they do not replace execution instructions.
- `MILESTONES.md` is the living tracker. This changelog records handoffs and decision history.

### Files in this starter baseline
- `README.md`
- `AGENTS.md`
- `docs/MILESTONES.md`
- `docs/RESEARCH.md`
- `docs/LITERATURE.md`
- `docs/EXPERIMENT.md`
- `docs/CHANGELOG.md`

### Not yet done
- Existing repository has not been audited by this starter-document generation.
- Existing PDFs have not been inventoried, deduplicated, or renamed.
- Existing source documents have not been inspected or reconciled.
- Bibliographic records have not been extracted or verified.
- Research questions/hypotheses are working drafts.
- PBRS potential equation is not finalized.
- Environment, dependencies, hyperparameters, HPO budget, seeds, and training budget are not frozen.
- No experiment is claimed to have been run or verified by this entry.

### Next action
Inspect the actual repository and existing six source documents; preserve historical work; then inventory/hash PDFs and create a verified paper bibliography.

**Researcher approval:** Workflow direction discussed and accepted in principle; individual open methodological decisions remain subject to approval.
