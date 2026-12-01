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

## 2026-12-01 11:08 +07:00: Phase 4 (Stages 4.1-4.6) pilot execution, `highway-fast-v0` lock, P6 eval-parity fix, and Phase 5 freeze

### 1. What changed
- **Completed Phase 4 Pilots P1 to P6 on RTX 3050 home PC:**
  - Executed Pilot P1 default baselines (`P1_DQN_Original_Default`, `P1_PPO_Original_Default`) and random baselines (`results/processed/pilot/p1/`).
  - Executed Pilot P2 manual trials (`P2_DQN_T1..T3`, `P2_PPO_T1..T3`) and froze `configs/algorithms/dqn_fixed.yaml` (`P2_DQN_T3`) and `configs/algorithms/ppo_fixed.yaml` (`P2_PPO_T2`), maintaining `E01 == E02` and `E05 == E06` parity.
  - Executed Pilot P3 PBRS diagnostics (`P3_DQN_PBRS_Candidate`, `P3_PPO_PBRS_Candidate`) using `src/rewards/diagnostics.py` and `src/evaluation/behavior.py`, confirming `r_train == r_env + f_shaping` (`<= 2.84e-14`), `terminated` $\Phi=0$, low `4`-neighbor occlusion error (`0.00028-0.00043`), and non-dominating shaping scale (`2.93%-4.44%`), freezing `speed_headway_exp` (`alpha=0.5, bias=0.0`).
  - Implemented and validated Pilot P4 Optuna HPO (`src/hpo.py`, `tests/test_hpo.py`, `4` studies x `5` trials x `12k` steps, `0` NaN failures) and retained `option_a_raw_return`.
  - Executed Pilot P5 environment comparison (`10k` steps, `n_envs=4`, seeds `100, 101` on `highway-fast-v0` vs `highway-v0`), measuring `10.35x` (DQN) and `11.16x` (PPO) speedup and freezing **`highway-fast-v0`**.
  - Executed Pilot P6 8-condition end-to-end mini-run (`P6_E01..P6_E08`, `seed=103`, `4,000` steps), diagnosed and fixed an SB3 callback-before-final-`train()` evaluation mismatch in `src/train.py` and `src/hpo.py`, added a parity regression test in `tests/test_reproducibility.py`, updated stale pre-pilot dry-run assertion in `tests/test_environment.py:273`, and cleanly re-ran P6 to `0.00e+00` standalone evaluation parity across all 8 conditions.
- **Frozen Phase 5 protocol:** Locked `configs/experiments/experiment_matrix.yaml` and created `12` configs in `configs/main/` (`T_train=100,000`, `N=10` `{1000..1009}` in Batch 1/2, `eval_freq=10,000`, `checkpoint_freq=25,000`, `K_eval=20/30`, `tau_R=20.0`, `tau_c=0.10`, `HPO=20x25k`, `K_val=20` `{300..319}`).

### 2. Files created and modified
- **Created (`configs/`):** `configs/algorithms/{dqn,ppo}_fixed.yaml`, `24` pilot configs + `8` P6 configs under `configs/pilot/`, `12` main configs under `configs/main/`.
- **Created (`src/` & `tests/`):** `src/hpo.py`, `src/evaluation/behavior.py`, `src/rewards/diagnostics.py`, `tests/test_hpo.py`.
- **Modified (`configs/`, `src/`, `tests/`):** `configs/experiments/experiment_matrix.yaml`, `src/evaluation/__init__.py`, `src/rewards/__init__.py`, `src/train.py`, `src/utils/config.py`, `src/utils/seeding.py`, `tests/test_reproducibility.py`, `tests/test_environment.py`.
- **Generated (`experiments/` & `results/`):** `39` completed pilot seed runs and `4` Optuna studies under `experiments/pilot/`, plus aggregated CSV/JSON diagnostics under `results/processed/pilot/` (`leg_a`, `p1`, `p2`, `p3`, `p4`, `p5`, `p6`, `all`).
- **Updated (`docs/` & `README.md`):** `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** `papers/` (`98` PDFs), `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/LITERATURE.md`, historical `docs/CHANGELOG.md` entries, and `docs/MILESTONES.md` lines `10-17`.

### 3. Evidence and verification performed (2026-12-01, WIB +07:00)
- **Pilot P1-P5 execution (`07:44-10:41 WIB`):** All `31` P1-P5 seed runs (`experiments/pilot/P1_*..P5_*`) and `4` P4 studies (`experiments/pilot/hpo/P4_*`) completed with `run_status="completed"` and `0` NaN failures; `p4_hpo_summary.json` and `p5_comparison_summary.json` exported (`task-63`, `task-68`).
- **Post-fix regression & Pilot P6 clean rerun (`10:50-10:58 WIB`):** Targeted pytest (`26 passed in 100.40s`, `task-134`); clean P6 8-condition rerun (`59.99-75.29 s`, `task-139`); standalone `src.evaluate` + `src.analyze` (`task-143`, `8` P6 runs + `39` pilot runs); `results/processed/pilot/p6/p6_audit.json` (`all_checks_passed=True`, `max_eval_parity_diff=0.00e+00` across all 8 conditions, `55` pilot files reloaded, `255M` `experiments/pilot`).
- **Phase 5 config validation & full pytest (`10:59-11:04 WIB`):** `.venv/bin/pip check` (`No broken requirements found`), `.venv/bin/python -m src.environments.verify` (`[PASS]` both variants), `4` main fixed `--dry-run` + `load_experiment_matrix()` + `4` `load_hpo_config()` + `4` Optuna template YAML checks (`task-165`), and full 5-file `.venv/bin/pytest -v` (`47 passed in 115.25s`, `task-184`).

### 4. Decisions made vs still open
- **Made and frozen (under Axel's 2026-12-01 Phase 4 execution authorization):** Selected `highway-fast-v0` (rejected `highway-v0`); froze `dqn_fixed.yaml` (`P2_DQN_T3`) and `ppo_fixed.yaml` (`P2_PPO_T2`); froze `speed_headway_exp` (`alpha=0.5, bias=0.0`); retained Optuna `option_a_raw_return` with `N_trials=20`, `T_trial=25k`, `K_val=20` `{300..319}`, and PPO `n_steps` `{128,256,512,1024}`; froze `T_train=100,000`, `N=10` `{1000..1009}` (Batch 1/2), `eval_freq=10,000`, `checkpoint_freq=25,000`, `K_eval=20/30`, `tau_R=20.0`, `tau_c=0.10`, and Tier 1 + Tier 2 stats.
- **Still open:** Physical laptop `git pull` read-back check (`Stage 4.6` marked `[-]`), Git ignore/tracking policy for `**/replay_buffer.pkl` before Stage 5.1 commit/push, Phase 5 HPO + `E01`-`E08` execution, and Phase 6 Chapters III-V + advisor confirmations.

### 5. Risks and limitations
- Serialized DQN `replay_buffer.pkl` files are `~11.0 MB` (`buffer_size=50k`) to `~44.0 MB` (`buffer_size=200k`) each (`4` checkpoints/run across `40` DQN runs projects `~1.76-7.04 GB` local disk, safe under `54 GB` free `/home`, yet pushing binary `.pkl` buffers to GitHub exceeds typical repo bloat limits unless ignored or kept local).
- Pre-fix `P1`-`P5` `checkpoints/final` runs saved before the `src/train.py` fix can differ by `1` trailing `train()` step from their `eval_summary.csv` final row (observed directly on `P5_DQN` `behavior` vs `eval_summary`); post-fix `src/train.py`, `src/hpo.py`, and Pilot P6 guarantee exact parity going forward.
- `highway-fast-v0` results remain bounded to `5 Hz`, `3` lanes, `20` vehicles, `30 s` horizon, and `ego_spacing=1.5` (`RESEARCH.md` §5.3).

### 6. Exact next action
1. Decide whether `.gitignore` should exclude `**/replay_buffer.pkl` (keeping `model.zip`, `checkpoint_meta.json`, CSV logs, and `results/` tracked in Git while retaining replay buffers locally on PC).
2. Complete Stage 5.1 commit/tag on `main`, then launch Phase 5 HPO pairs (`hpo_e03 || hpo_e04`, `hpo_e07 || hpo_e08`, `~4.1-4.5 h`) followed by `E01`-`E08` Batch 1 `{1000..1004}` and Batch 2 `{1005..1009}` (`~17.1-19.4 h`).

### 7. Axel approval status
- Executed Phase 4 Stages 4.1-4.6 and froze Pilot-to-Main protocol under Axel's explicit 2026-12-01 instruction (`"implement phase 4 stage 4.1 to stage 4.6 ... Approve anything because i need to go outside, finish the run"`); paused cleanly prior to Stage 5.1 commit and Phase 5 training runs.

---

## 2026-11-30 20:44 +07:00: Pre-Phase-4 verification, doc sync, commit, and push to `origin/main`

**Done:**
- Ran full laptop verification suite prior to committing and pushing Phase 3 (Stages 3.3-3.6) + Phase 6 (Stages 6.1-6.2) work:
  1. **~20:42 WIB | Dependency & Environment Verification:** `.venv/bin/pip check` (`No broken requirements found`), `.venv/bin/python -m src.environments.verify` (`[PASS] highway-v0`, `[PASS] highway-fast-v0`, `24` shared keys, `5` differing keys).
  2. **~20:42 WIB | Dry-Run CLI Check:** `.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run` (exit `0`, valid JSON for `P1_DQN_Original_Pilot` on `highway-fast-v0`).
  3. **~20:42-20:43 WIB | Full Test Suite:** `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py` (`38 passed in 56.57s`).
- Synced `docs/CHANGELOG.md` and `docs/MILESTONES.md` (`## Current handoff` + execution run log), committed all Phase 3 (Stages 3.3-3.6) and Phase 6 (Stages 6.1-6.2) changes, and pushed `main` to `origin/main`.

**Not done:**
- Phase 4 Pilots P1-P6 on RTX 3050 home PC (`highway-v0` vs `highway-fast-v0` lock, Fixed HP freeze, Optuna budget freeze, `N`, `T_train`, numeric `checkpoint_freq`, and `tau_R`/`tau_c`).
- Phase 5 main `E01`-`E08` experiments & statistical tests, and Phase 6 Stages 6.3-6.5 (Chapters III-V & front-matter finalization) plus thesis-advisor confirmation on title, Bab III/IV headings, and `[VERIFY]` bibliographic publisher fields in `docs/LITERATURE.md`.

**Expected next phase:** Pull `origin/main` on the RTX 3050 home PC, verify `.venv`, and start **Phase 4 Pilot P1 (Stage 4.1)**.

---

## 2026-11-30 16:32 +07:00: Simplified Phase 6 Chapter I & II manuscript (`docs/DRAFT_REPORT.{md,docx,pdf}`), visual fix, and doc sync

**Done:**
- Revised `docs/DRAFT_REPORT.md` to plain, high-level Indonesian prose: kept only the two canonical PBRS equations in Section 2.2.7 (`F(s, s') = \gamma \Phi(s') - \Phi(s)` and `R'(s, a, s') = R(s, a, s') + F(s, s')`) plus plain-word terminal zero potential; removed all other equations, mathematical symbols, notation/related-work tables, and internal project IDs (`E01`-`E08`, `P1`-`P6`, `RQ0`-`RQ4`, `RO1`-`RO6`, repo filenames); replaced `×` with `X`; aligned 4 numbered `Rumusan Masalah` 1-to-1 with 4 numbered `Tujuan Penelitian`; and updated `DAFTAR TABEL`/`DAFTAR SIMBOL` `[TBD]` placeholders.
- Exported `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` (`44` A4 pages, `4.00 cm` left / `3.00 cm` margins, Arial 10 pt 2.0 spacing, `image1.png` cover logo, bottom-center Arabic page numbers starting at Chapter I, `0` tables in body), visually caught and fixed 4 nested bold-italic spans (`*` inside `**...**`), rebuilt, and re-verified rendered pages (`b14-13.png`, `f192-28.png`, `hyp-33.png`) plus `65/65` 1-to-1 verified APA 7th citations against `docs/LITERATURE.md` §§2.1 & 2.4.
- Synced `docs/RESEARCH.md` §8 outlines, `docs/MILESTONES.md` Stages 6.1-6.2 / `## Current handoff` / Phase 6 log (without altering `lines 10-18` or `docs/DRAFT_REPORT_ORIGINAL.*`), and `README.md`.

**Not done:**
- Phase 4 Pilots P1-P6 on RTX 3050 home PC, Phase 5 main `E01`-`E08` experiments, and Phase 6 Stages 6.3-6.5 (Chapters III-V & front-matter finalization) plus thesis-advisor confirmation.

**Expected next phase:** Review `docs/DRAFT_REPORT.pdf` / `.docx` (and consult advisor if needed), commit and push from laptop, then pull onto home PC for **Phase 4 Pilot P1 (Stage 4.1)**.

---

## 2026-11-30 11:52 +07:00: Phase 6 Chapter I & II manuscript draft (`docs/DRAFT_REPORT.{md,docx,pdf}`) and OOXML/PDF exporter

### 1. Summary of work done
- **Authored revised manuscript (`docs/DRAFT_REPORT.md`):** Drafted Front Matter summary, Chapter I (`1.1`-`1.6` aligned with `RESEARCH.md` §§2, 4, 5, leaving Pilot P5 env choice marked `[TBD]`), complete Chapter II (`2.1`-`2.3`, Tabel 2.1 notation table, Tabel 2.2 synthesis table, 2-mechanism research gap, `H1`-`H4`, verified `highway-env 1.12.1` / `stable-baselines3 2.9.2` / `optuna 5.1.0` software sections), Chapters III-V/Lampiran placeholders, and 64 verified APA 7th references from `docs/LITERATURE.md` (excluding all unverified/absent citations from `DRAFT_REPORT_ORIGINAL.md`).
- **Implemented reproducible OOXML/PDF exporter (`src/utils/export_draft.py`):** Clones `docs/DRAFT_REPORT_ORIGINAL.docx` front matter (`B000`-`B169`) and STMIK LIKMI logo (`word/media/image1.png`) untouched, sets exact integer A4 margins (`4.00 cm` left, `3.00 cm` top/right/bottom), adds bottom-center Arabic page numbering starting at `1` on Chapter I (`word/footer1.xml`), formats Arial 10 pt double-spaced body prose, Arial 14 pt bold centered chapter headings, Unicode/superscript/subscript math runs, single-spaced tables (`Tabel 2.1`, `Tabel 2.2`), and single-spaced hanging-indent `DAFTAR PUSTAKA`, and converts to PDF via LibreOffice.
- **Generated and verified outputs:** Produced `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` (`45` pages A4, `0` raw LaTeX/Markdown/em-dash/`dimana`, `64/64` citation bijection) while keeping `docs/DRAFT_REPORT_ORIGINAL.{md,docx,pdf}` untouched.

### 2. Every execution and verification run performed (2026-11-30, WIB +07:00)
1. **~11:37-11:39 WIB | Original DOCX/PDF Inspection & Reference Audit:** Inspected OOXML `sectPr`, styles, numbering, `image1.png`, and `DRAFT_REPORT_ORIGINAL.pdf` (40 pages), and extracted verified APA 7th records from `docs/LITERATURE.md`.
2. **~11:45-11:49 WIB | Initial Build & LibreOffice/Citation Audit:** Fixed stdlib `re.sub` `\u0302` escape and preserved default `[Content_Types].xml` / `.rels` XML namespaces so `soffice --headless --convert-to pdf` rendered `docs/DRAFT_REPORT.pdf` cleanly (`45` pages); verified `64/64` in-text-to-reference citation parity; rendered 6 PNGs (`pages 1, 8, 19, 25, 33, 41`) and caught minor `di mana` conjunction + `\{`/`\}` + `\theta^-` + `\widetilde` glyph defects.
3. **~11:50-11:51 WIB | Polished Rebuild, Visual Re-check & Pytest (`task-225`):** Rebuilt `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` (`45` pages, `DOCX`/`PDF` checks: `latex=0, md=0, em_dash=0, dimana=[]`), visually re-verified `page-19.png` (`Tabel 2.1`) and `page-25.png`, removed `/tmp/draft_verify`, and ran `.venv/bin/pytest -v tests/test_environment.py` (`12 passed in 16.13s`).

### 3. Files created, modified, and preserved
- **Created:** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `src/utils/export_draft.py`.
- **Modified:** `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Preserved untouched:** `docs/DRAFT_REPORT_ORIGINAL.md`, `docs/DRAFT_REPORT_ORIGINAL.docx`, `docs/DRAFT_REPORT_ORIGINAL.pdf`, `papers/` (98 PDFs), `docs/LITERATURE.md`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/THESIS_GUIDE_2025.md`, `docs/MILESTONES.md` lines 10-17.

### 4. Decisions made vs open / what has not been done
- **Done:** Stage 6.2 Chapter II draft and Stage 6.1 Chapter I draft (`1.1`-`1.3`, `1.5`, with `1.4` env `[TBD]` and `1.6` pending final locks).
- **Open:** Thesis-advisor confirmation on final Indonesian/English title, Bab III/IV heading structure (`THESIS_GUIDE_2025.md`), and remaining `[VERIFY]` publisher fields in `docs/LITERATURE.md`; Phase 4 Pilots P1-P6 on the RTX 3050 PC; Phase 5 `E01`-`E08`; Phase 6 Chapters III-V.

### 5. Risks & limitations
- `DAFTAR PUSTAKA` intentionally omits `[VERIFY]` tags from manuscript prose; incomplete publisher pagination/DOIs remain flagged in `docs/LITERATURE.md` and must be resolved before final binding/submission.
- Chapter I §1.4 and §1.6 retain `[TBD]` scope placeholders until Pilot P5 selects `highway-v0` vs `highway-fast-v0` on the PC.

### 6. Expected next phase & exact next action
- **Expected next phase:** Review `docs/DRAFT_REPORT.pdf` / `.docx` and prepare for **Phase 4 Pilot P1 (Stage 4.1)** on the home PC.
- **Immediate next action:** Commit and push repository changes on laptop, pull on home PC, and start Pilot P1.

---

## 2026-11-30 11:27 +07:00: Phase 3 Exit Gate approval, side-by-side PC/laptop spec table, and laptop writing handoff

### 1. Summary of work done
- **Phase 3 Exit Gate approved:** Recorded Axel's approval of the Phase 3 Exit Gate in `docs/MILESTONES.md`, `docs/EXPERIMENT.md`, and `README.md` (keeping numeric `checkpoint_freq` deferred to Pilot P5/P6 runtime measurements per D13).
- **Hardware inventory updated:** Converted `docs/EXPERIMENT.md` §2.1 into a side-by-side table pairing the home PC training workstation (`Ryzen 3 3100`, `31.26 GiB`, `RTX 3050`) with the laptop verification/writing host (`i5-1235U`, `15 GiB`, CPU-only).
- **Execution split decided:** Phase 4 pilot runs deferred to the home PC; laptop session pivots to planning and drafting **Phase 6 Chapter II (Stage 6.2)** and **Chapter I (Stage 6.1)**.

### 2. Files modified
- `docs/EXPERIMENT.md`, `docs/MILESTONES.md`, `README.md`, `docs/CHANGELOG.md`.

### 3. Next exact action
- Plan the Chapter II and Chapter I manuscript workflow (output file location, `THESIS_GUIDE_2025.md` / `AUTHOR_WRITING_STYLE.md` formatting alignment, and advisor-open items) before drafting Chapter II first.

---

## 2026-11-30 11:15 +07:00: Phase 3 Stages 3.3-3.6 verification, resumability/run-management hardening, and laptop sync

### 1. Summary of work done
- **Laptop environment and repo handoff verified (`Stage 0.1`, `Stage 3.1`, `Stage 3.3`):** Confirmed `main...origin/main` pulled cleanly onto laptop (`Debian GNU/Linux 13 (trixie)`, `Linux 6.12.107+deb13-amd64 x86_64`, `12th Gen Intel(R) Core(TM) i5-1235U`, `12` logical threads, `15 GiB` RAM, CPU-only `cuda_available=False`), verified `.venv` Python `3.12.16` from `requirements-lock.txt` (`pip check` clean), and re-verified Stage 3.3 (`12/12` in `tests/test_environment.py` and `src.environments.verify`).
- **Hardened `src/` for Stages 3.4 to 3.6:**
  - `src/utils/logging_schema.py`: Added canonical artifact filename constants (`RESOLVED_CONFIG_FILENAME`, `RUN_METADATA_FILENAME`, `TRAIN_EPISODES_FILENAME`, `EVAL_EPISODES_FILENAME`, `EVAL_SUMMARY_FILENAME`, `RAW_RUN_ARTIFACTS`).
  - `src/utils/config.py`: Added `EXPECTED_MAIN_EXPERIMENT_IDS` and `load_experiment_matrix()` validating `E01`-`E08` factorial coverage and disjoint `SEED_PARTITIONS`.
  - `src/utils/metadata.py` and `src/evaluation/analysis.py`: Added `generate_run_id()`, `compute_config_sha256()`, `read_run_metadata()`, `RunManifest` attempt/resumption fields (`run_id`, `attempt_index`, `config_sha256`, `resumed_from`, `restarted_from`, `attempt_history`, `raw_artifacts`), and corresponding summary columns in `aggregate_experiment_runs()`.
  - `src/utils/checkpoints.py`: Replaced `exact_resumable` with factual fields (`weights_and_optimizer_saved`, `replay_buffer_saved`, `env_and_rng_state_saved: false`, `resumability_level`, `model_num_timesteps`, `model_n_updates`) and fixed `latest_checkpoint()` to sort by `(timesteps, saved_at, path.name)`.
  - `src/rewards/pbrs.py`: Added non-finite observation rejection, strict `gamma_shaping` validation when `enabled=True`, and pre-reset `step()` guard.
  - `src/train.py` and `src/evaluate.py`: Added `create_planned_manifest()`, `resolve_run_dir()`, `--allow-restart` numbered attempt dirs, `FileExistsError` protection against silent overwrites, emergency `checkpoints/interrupted/` save on `KeyboardInterrupt`, capped `--resume-from` remaining timesteps (`total_timesteps - model.num_timesteps`), monotonic resumed episode counters, multi-env safe eval/ckpt step scheduling, and `info["rewards"]["on_road_reward"]` logging.
- **Authored and ran Stage 3.4-3.6 test suites:** Created `tests/test_algorithms.py` (`9` tests), `tests/test_pbrs.py` (`9` tests), and `tests/test_reproducibility.py` (`8` tests).

### 2. Every execution and verification run performed (2026-11-30, WIB +07:00)
1. **~11:01-11:03 WIB | Laptop Host, Git, `.venv`, SB3 State Inspection & Stage 3.3 Check:** Verified laptop CPU/RAM/OS, `pip check` clean, SB3 `_excluded_save_params` and `_setup_learn` behavior, and `.venv/bin/pytest -v tests/test_environment.py` (`12 passed in 15.08s`).
2. **~11:10-11:11 WIB | Initial Full Verification Run (`task-89`):** `.venv/bin/pip check` (`No broken requirements found`), `src.environments.verify` (`PASS`), and `pytest -v` across all 4 suites (`34 passed, 4 failed in 83.50s`: `learning_starts` passed to PPO in test helper, `completed["git"]` path typo in test, and `latest_checkpoint` tie-break at step 20/16).
3. **~11:12-11:14 WIB | Post-Fix Full Verification Suite (`task-100`):**
   - `.venv/bin/pip check`: `No broken requirements found`.
   - `.venv/bin/python -m src.environments.verify`: `[PASS] highway-v0`, `[PASS] highway-fast-v0`, `24 shared keys, 5 differing keys`.
   - `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py`: `38 passed in 100.82s`.
   - `.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run`: exit 0 JSON (`dry_run=true`).
   - Verified `experiments/`, `results/`, and `reports/` do not exist at repository root.

### 3. Files created, modified, and preserved
- **Created:** `tests/test_algorithms.py`, `tests/test_pbrs.py`, `tests/test_reproducibility.py`.
- **Modified:** `src/utils/logging_schema.py`, `src/utils/config.py`, `src/utils/metadata.py`, `src/utils/checkpoints.py`, `src/rewards/pbrs.py`, `src/train.py`, `src/evaluate.py`, `src/evaluation/analysis.py`, `docs/EXPERIMENT.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** All 98 PDFs in `papers/`, `docs/LITERATURE.md`, `docs/RESEARCH.md`, historical `docs/CHANGELOG.md` entries, `docs/DRAFT_REPORT_ORIGINAL.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/ALGORITHMS.md`, `docs/HIGHWAY_ENV.md`, `docs/HYPERPARAMETER.md`, `docs/THESIS_GUIDE_2025.md`, `agents/*`, `configs/*`, `tests/test_environment.py`, and `docs/MILESTONES.md` lines 10-17.

### 4. Decisions made vs open / what has not been done
- **Verified and ready for gate:** Phase 3 Stages 3.1 to 3.6 engineering work and verification (`38/38` tests passing). Phase 3 Exit Gate marked `[!]` for Axel's approval.
- **Open (`[-]` & `[ ]`):** Pilot-dependent numeric `checkpoint_freq` freeze (`Stage 3.6`, deferred to Pilot P5/P6 runtime measurements per D13); Phase 4 Pilots P1 to P6 (including Pilot P5 `highway-v0` vs `highway-fast-v0` selection on PC); Phase 5 main `E01`-`E08` experiments; Phase 6 thesis manuscript.

### 5. Risks & limitations
- Resuming via `--resume-from` restores SB3 network weights, optimizer state, step counters, and DQN's replay buffer, but does not serialize Gymnasium environment state or global RNG streams (`env_and_rng_state_saved=False`); resumed runs are valid continuations rather than bit-identical replays of an uninterrupted run.
- Laptop testing ran CPU-only (`cuda_available=False`); CUDA runtime throughput on the RTX 3050 PC will be measured during Phase 4 Pilot P1/P5.

### 6. Expected next phase & exact next action
- **Expected next phase:** Axel approves the **Phase 3 Exit Gate**, then starts **Phase 4 Pilot P1 (Stage 4.1)** on the PC (or begins drafting Chapters I and II on laptop).
- **Immediate next action:** Review changes and test results, sign off the Phase 3 Exit Gate, commit/push when ready, and pull onto the PC for Pilot P1.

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
