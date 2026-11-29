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
