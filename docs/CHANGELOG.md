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

## 2026-12-10 15:28 +07:00: Thesis defense demonstration suite (`demo/` + `DEMO_GUIDE.md`)

### 1. What changed
- Created isolated thesis-defense demonstration materials without modifying `src/`, `configs/`, `tests/`, `experiments/`, `results/`, or historical manuscripts:
  - **Part 1 (`demo/evaluation_visualization/`):** Added `generate_dummy_data.py`, `plot_dashboard.py`, `README.md`, synthetic CSVs (`synthetic_eval_results.csv`, `synthetic_learning_curves.csv`, `synthetic_condition_summary.csv`), and `8` labeled dummy plots (`00_overview_dashboard.png` through `07_bootstrap_ci_demo.png`) reusing `src/evaluation/analysis.py`.
  - **Part 2 (`demo/pbrs_walkthrough/`):** Added `PBRS_CODE_WALKTHROUGH.md` (mapping exact line ranges in `src/rewards/pbrs.py`, `src/environments/factory.py`, `src/utils/config.py`, and `configs/experiments/pbrs_speed_headway_exp.yaml`), `run_pbrs_demo.py`, and `README.md`.
  - **Part 3 (`demo/highway_interactive/`):** Added `common_manual_drive.py`, `manual_drive_highway_v0.py`, `manual_drive_highway_fast_v0.py`, `fallback_render_demo.py`, `fallback_comparison.png`, and `README.md` using `highway-env 1.12.1` `render_mode="human"`, `manual_control=True`, `real_time_rendering=True`.
  - **Part 4 (`DEMO_GUIDE.md`):** Created Indonesian presentation guide covering commands, expected visuals, talking points, technical emphasis, limitations, fallbacks, and a `6.5`-minute sequence.

### 2. Files created and modified
- Created: `DEMO_GUIDE.md`, `demo/evaluation_visualization/{generate_dummy_data.py,plot_dashboard.py,README.md,synthetic_eval_results.csv,synthetic_learning_curves.csv,synthetic_condition_summary.csv,plots/*.png}`, `demo/pbrs_walkthrough/{PBRS_CODE_WALKTHROUGH.md,run_pbrs_demo.py,README.md}`, `demo/highway_interactive/{common_manual_drive.py,manual_drive_highway_v0.py,manual_drive_highway_fast_v0.py,fallback_render_demo.py,fallback_comparison.png,README.md}`.
- Modified: `docs/CHANGELOG.md`.
- Untouched: `src/`, `configs/`, `tests/`, `experiments/`, `results/`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `docs/DRAFT_REPORT.*`, `docs/UAS_Edgi Axel_2023130007*.docx`.

### 3. Evidence and verification performed
- Executed `.venv/bin/python demo/evaluation_visualization/generate_dummy_data.py` (`160` eval rows, `1,600` curve rows) and `.venv/bin/python demo/evaluation_visualization/plot_dashboard.py` (`8` PNGs + summary CSV), and visually inspected generated PNGs.
- Executed `.venv/bin/python demo/pbrs_walkthrough/run_pbrs_demo.py` verifying live `highway-fast-v0` step breakdown and `terminated=True` (`Phi'=0.0`) vs `truncated=True` (`Phi'=0.4795`) fixture output.
- Executed `.venv/bin/python demo/highway_interactive/manual_drive_highway_fast_v0.py --max-steps 5`, `.venv/bin/python demo/highway_interactive/manual_drive_highway_v0.py --max-steps 5`, and `.venv/bin/python demo/highway_interactive/fallback_render_demo.py` (all exited `0`), and visually inspected `fallback_comparison.png`.

### 4. Decisions made vs still open
- All evaluation plots use explicitly labeled synthetic dummy data; main experiment (`E01`-`E08`) and `pilot_v2/` remain unexecuted.

### 5. Risks and limitations
- Interactive `render_mode="human"` requires an active local X11/Wayland display; if screen-sharing or display drivers interfere during the defense, use `fallback_render_demo.py` or pre-rendered `fallback_comparison.png`.

### 6. Exact next action
- Follow `DEMO_GUIDE.md` during the thesis defense presentation (~6.5-minute demo sequence).

### 7. Approval status
- Created per Axel's explicit thesis-defense demonstration request without modifying the research design or experimental pipeline.

---

## 2026-12-07 13:16 +07:00: Pass 5 Canva AI prompt addition & Pass 6 3-track interactive defense trainer revision (`8 December 2026` defense prep)

### 1. What changed
- **Pass 5 (`docs/PRESENTATION_OUTLINE.md`):** Preserved the `14`-slide Canva template mapping (`Slides 1-14` + Backup `B1-B2`), corrected Slide 11 title to exact `HASIL STUDI PENDAHULUAN [PILOT P1-P3]` alongside Slides 8, 12, and 13, updated dates to `8 Desember 2026` and status metadata to include the `7 Desember 2026` Pass 1-3 `DRAFT_REPORT` sync and live `53/53` pytest verification, reinforced the `(5, 5)` observation vs `2 X 2 X 2` factorial separation, and added **`§6. Prompt Siap Pakai untuk Canva AI`** with global template-preservation instructions, exact slide-by-slide placement text, visual specs, speaker notes, and Backup B1-B2 recommendations.
- **Pass 6 (`docs/thesis_defense_trainer.html`):** Preserved offline single-file HTML architecture and WCAG AA Light/Dark palette while reorganizing the curriculum into **3 clearly separated tracks** (`14` views):
  - **Track 1 (`Mulai di Sini`):** `1.1` Gambaran/Tujuan/Kontribusi/Batasan, `1.2` Alur Kerja Bentuk 4 & `(5, 5)` vs `2 X 2 X 2`, `1.3` Peta Alur Presentasi 14 Slide.
  - **Track 2 (`Pahami Metodologi A-F`):** `A` RL/MDP & `terminated` vs `truncated` simulator, `B` DQN vs PPO & `Huang et al. (2022)` A2C exclusion, `C` Reward Asli calculator & PBRS 3-lane SVG simulator, `D` HighwayEnv `(5, 5)` matrix inspector & `highway-fast-v0` selection, `E` `2 X 2 X 2` `E01`-`E08` explorer + Fixed/Optuna + Pilot `P1`-`P6` (`P2` parity toggle & `P5` SVG bar chart + pending `pilot_v2/`) + 5 seed partitions + IQM/bootstrap, `F` Code architecture, `device="cpu"` vs RTX 3050, honest checkpointing, live-verified `53/53` pytest (`2026-12-07`), and Pass 1-3 audit accordions.
  - Standardized all `9` Track 1-2 topics on the **5-part rhythm** (`1. PAHAMI`, `2. LIHAT CONTOHNYA`, `3. HUBUNGKAN KE SKRIPSI`, `4. PERTAHANKAN DI SIDANG`, `5. UJI DIRI` with `18` inline MCQs).
  - **Track 3 (`Latihan Sidang`):** `3.1` **Mode Presentasi 14 Slide** synced 1-to-1 to `docs/PRESENTATION_OUTLINE.md` (with `6` interruptions per slide = `84` total, zero slide-deferrals, follow-up question + explicit Resume Cues, plus Backup `B1`/`B2`), `3.2` **Mode Referensi Cepat** for online presenting, `3.3` **Bank Penguji `27` Kategori (`54` soal)** across all `8` styles with evidence warnings, `3.4` **Simulasi Sidang 90s timer + rubric**, `3.5` `24` flashcards + `15`-MCQ quiz, and **grouped global search** across all 4 scopes.
- **Project tracking (`docs/MILESTONES.md`, `README.md`, `docs/CHANGELOG.md`):** Updated Pass 5/6 status, `Current handoff`, execution run log, and README defense date/trainer summary.

### 2. Files created and modified
- Modified: `docs/PRESENTATION_OUTLINE.md`, `docs/thesis_defense_trainer.html`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- Scratch builders/verifiers kept outside repo in `/home/axel/.t3/userdata/.../scratch/`.
- Untouched (`SHA-256` verified): `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `src/`, `configs/`, `tests/`, `experiments/`, `results/`, `papers/`.

### 3. Evidence and verification performed
- **Test suite:** `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py tests/test_hpo.py` -> **`53 passed in 154.55s (0:02:34)`**.
- **Static, JS, Offline & Antislop Gate:** Extracted `<script>` -> `node --check` exited `0`; verified `0` external URLs, `0` `100vh`/`100dvh`, `0` em/en dashes, spaced double hyphens, emojis, conjunction slips, or antislop buzzwords; verified `14` slides X `6` interruptions (`84`), `27` categories (`54` Qs, `8` styles), and `9` X `5`-part learning topics (`18` inline checks).
- **Contrast & Visual Renders:** `24/24` Light and Dark token pairs passed WCAG AA (`>= 5.78:1` normal text) via `contrast-check.py`; `html_preview` visually inspected cleanly across `1280` Light, `1280` Dark, `768`, and `390` (`consoleMessages: []`).
- **Live Headless Chrome CDP:** Executed `/usr/bin/google-chrome` CDP click-through across all 12 checks (`CDP_ALL_12_CHECKS_PASS`, `0` console errors/exceptions, `0` horizontal overflow on desktop & `390px` mobile, `44px` min mobile tap target, `localStorage` & legacy JSON migration + malformed import error handling + Reset modal + 90s timer + keyboard ArrowRight/Escape verified).

### 4. Decisions made vs still open
- Kept the 14-slide Canva template intact (note: `docs/THESIS - FINAL TERM.pdf` is no longer present in `docs/`, so slot mappings come directly from the verified `PRESENTATION_OUTLINE.md` baseline).
- Still open: Axel's manual Canva slide assembly from `§6` before tomorrow (`8 December 2026`), Pass 4 desktop reruns (`R4-01`, `R4-02`, optional `R4-03` into `pilot_v2/`), and Phase 5 execution (`160` models `E01`-`E08`).

### 5. Risks and limitations
- Experiment outputs remain preliminary (`Pilot P1`-`P6` only); `pilot_v2/` and `E01`-`E08` have not executed yet and are explicitly flagged across both the deck outline and HTML trainer.

### 6. Exact next action
- Use `docs/PRESENTATION_OUTLINE.md` (`§6` Canva AI Prompt) to finish Canva slides, study tonight using `docs/thesis_defense_trainer.html` Track 1 -> Track 2 -> Track 3, and keep Track 3 `3.2 Referensi Cepat` open beside the online defense tomorrow (`8 Desember 2026`).

### 7. Approval status
- Executed under Axel's explicit revision request for the `8 December 2026` thesis defense while maintaining strict research-design freeze (`AGENTS.md` §4) and immutable file preservation.

---

### 1. What changed
- Applied all approved Pass 1 (`P1-01` to `P1-24` with Axel's `2026-12-06` overrides), Pass 2 (`M2-01` to `M2-07` and recalculated Option B runtimes), Pass 3 (`T3-01` to `T3-10`, `53` automated tests), and Pass 4 Part 1 `P2` checkpoint-parity updates (`P1-13`) to `docs/DRAFT_REPORT.md` (`132,023` bytes) and surgically to `docs/DRAFT_REPORT.docx` (`1,040,726` bytes) + rebuilt `77`-page `docs/DRAFT_REPORT.pdf` (`1,179,346` bytes) via two-pass LibreOffice Writer conversion without touching `docs/UAS_Edgi Axel_2023130007.docx`:
  - **`P1-01`, `P1-04`, `P1-05`:** Removed `CANONICAL` from `DRAFT_REPORT.md` title; locked `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` across `§1.6`, `DAFTAR ISI`, and Chapter III heading; removed formal `H1`-`H4` hypotheses from `§2.2.11` (`DRAFT_REPORT.md`), removed dangling `§2.2.11`/`Hipotesis 1`-`4` pointers in `§3.10` (both `.md` and `.docx`), and reframed `§1.6`, `§3.10`, and `§5.1` cleanly around `Rumusan Masalah 1`-`4`.
  - **`P1-07`, `P1-09`, `P1-13`, `P1-14`, `P1-15`, `P1-16`, `P1-21`, `P1-23`, `P1-24`:** Added `n_steps = 1` and `tau = 1,0` rows to `Tabel 16`; updated `Tabel 18` `alpha` bound wording to `(0,0; 0,5] saat non-terminal (0,0 saat terminasi)`; added `SD Return` as column 3 in `Tabel 8`-`9` of `DRAFT_REPORT.docx` plus `DQN T3` `SD = 3,73` spread and `P1-13` `checkpoints/final` parity explanation in `§3.4.2`; added `P5` nominal vs actual `10.240`-step PPO throughput note (`61,07`/`5,47` vs `62,53`/`5,60`) and equivalent `457,4 h` 2-parallel `highway-v0` comparison (`P1-22`); framed `P6` (`47` -> `53` tests) as end-to-end validation prior to brief post-audit pilot verification (`P1-16`); aligned `§2.3.1` to `PyTorch 2.15.0+cu132`; polished `§3.1` prose for `Gambar 1`'s two-level architecture; and fixed `Huang (2024 < 2022)` and `Mnih (2016 < 2013)` APA 7th ordering in `DRAFT_REPORT.md`.
  - **`M2-01` to `M2-07`, `T3-01` to `T3-08` (`§§1.4, 2.1.2, 2.2.10, 3.4.4, 3.8, 3.9, 3.10` & `Tabel 19`-`22`):** Updated Option B Optuna protocol to `30` trials, `2` training seeds (`200`-`201`), `60%` (`15k`) pruner warmup, DQN `gradient_steps = 1` + `train_freq {1; 2; 4}`, PPO `ent_coef [1e-3, 0,05]`, `hpo_study_id`/`best_trial_id` auto-inheritance, `--n-trials` accounting, disjoint `5000-5019` periodic vs `6000-6029` final evaluation seeds (`Tabel 21`), `22,0M` nominal / `22,11M` actual step budget (`43,8-51,0 h` `2`-parallel / `61,0-71,0 h` solo across `4` batches), `Normalized AUC` `90.000` span, active `tau_R >= 23,0` (`22,5` fallback), and `seed = 42` independent-group *percentile bootstrap* (removing `"stratified"` in `§2.1.2`).
- Synchronized `docs/MILESTONES.md` (`Document status`, `Authoritative document references`, `Stages 6.2-6.3`, `Current handoff`, and Pass 1-3 sync run log).

### 2. Files created and modified
- Modified: `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- Untouched (SHA-256 verified): `docs/UAS_Edgi Axel_2023130007.docx`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `docs/PRESENTATION_OUTLINE.md`, `docs/thesis_defense_trainer.html`, `src/`, `configs/`, `tests/`, `experiments/`, `results/`, `papers/`.

### 3. Evidence and verification performed
- **Immutable preservation check:** Verified identical `SHA-256` digests on all `6` untouched files (`docs/UAS_Edgi Axel_2023130007.docx`: `002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`).
- **Structural & TOC parity check:** Verified `22` tables intact, `0` `<w:shd>` shading tags, `4` media images, dynamic `PAGE` in `word/footer5.xml`, `iii`/`iv` Roman footers on PDF pages 4-5, and `50/50` TOC entries matching rendered `docs/DRAFT_REPORT.pdf` pages (`0` mismatches).
- **APA & content gate:** Verified `65/65` bidirectional citation coverage and strict APA 7th ordering in both `DRAFT_REPORT.md` and `DRAFT_REPORT.docx`, zero active stale Pass 1-3 tokens, and zero em dashes, en dashes, spaced double hyphens, emojis, conjunction slips, or antislop buzzwords across all edited files.
- **Visual PDF inspection:** Inspected rendered PNGs across key modified pages (`4, 5, 14, 35, 44, 45, 55, 59, 60, 61, 62, 64, 65, 66, 68, 69`), caught and resolved `Tabel 8`-`9` `SD Return` column-insert order and header column widths (`[1160, 1020, 960, 1180, 1580, 1300]`), re-verified `p-44.png` and `p-45.png` cleanly, and removed `/tmp/draft_sync_check/`.

### 4. Decisions made vs still open
- Completed interim Pass 1-3 sync of `docs/DRAFT_REPORT.{md,docx,pdf}` ahead of Pass 4 desktop reruns per Axel's explicit request, keeping `docs/UAS_Edgi Axel_2023130007.docx` untouched.
- Note on PDF page count: pre-edit `docs/DRAFT_REPORT.docx` (`2026-12-04 23:53`) already exports to `76` double-spaced A4 pages under LibreOffice Writer (`pPrDefault` `line="480"`), whereas `2026-12-04 23:38` `62`-page `DRAFT_REPORT.pdf` predated that edit; Pass 1-3 sync adds `+1` net page (`77` pages total).
- Still open: Pass 4 desktop runs (`R4-01` `P4v2`, `R4-02` `P6v2` + `src.analyze`, optional `R4-03` `100k` threshold probe) into isolated `pilot_v2/` directories, updating `Tabel 11`-`12`, `§3.4.6`, and Pass 6 `Module 09` with post-rerun numbers, repository hygiene cleanup, and Phase 5 execution.

### 5. Risks and limitations
- `Tabel 11`-`12` (`Pilot P4`) and `§3.4.6` (`Pilot P6`) inside `docs/DRAFT_REPORT.{md,docx,pdf}` intentionally retain initial `2026-12-01` pilot data until Pass 4 `pilot_v2/` reruns finish on the desktop PC (`Ryzen 3 3100`).

### 6. Exact next action
- Use [PRESENTATION_OUTLINE.md](docs/PRESENTATION_OUTLINE.md) and [thesis_defense_trainer.html](docs/thesis_defense_trainer.html) for the Chapter III methodology defense; when ready on the primary Ubuntu desktop PC, approve `[!] Pass 4 rerun-plan approval gate` in `docs/MILESTONES.md` to run `pilot_v2/` (`R4-01`, `R4-02`, and optional `R4-03`) and sync final pilot numbers into `DRAFT_REPORT.*` and Trainer `Module 09`.

### 7. Approval status
- Executed under Axel's explicit `2026-12-07` instruction (`"okay do the sync for pass 1-3 first to DRAFT REPORT, keep UAS intact for now"`), preserving methodology and immutable submitted files untouched.

---

## 2026-12-07 00:58 +07:00: Pass 5 Canva presentation outline & Q&A and Pass 6 interactive HTML defense trainer

### 1. What changed
- Completed **Pass 5 (`[x]`)** by creating `docs/PRESENTATION_OUTLINE.md` tailored to all `14` slides of Axel's Canva template (`docs/THESIS - FINAL TERM.pdf`) in Axel's Indonesian academic writing style (`docs/AUTHOR_WRITING_STYLE.md`): slide-by-slide paste-ready bullets, table/chart/figure assignments (`docs/figures/ch3_highway_fast_env.png`, `docs/figures/ch3_pbrs_architecture.png`, `docs/figures/variation_d_two_level_architecture.png`, verified `P1`-`P3`/`P5` data), speaker cues honoring `P1-01`/`P1-04`/`P1-05`/`P1-06`, Backup Slides B1-B2 (`speed_headway_exp` + `Pilot P3` step diagnostics + Pass 1-4 audit sync map), a 1-page decision rationale cheat-sheet, and `20` evidence-backed examiner Q&As.
- Completed **Pass 6 (`[x]`)** by building the self-contained single-file educational web application `docs/thesis_defense_trainer.html` (`0` external CDN dependencies) covering all `12` study modules (`01 Ringkasan & Kontribusi` through `12 Latihan Sidang`): interactive `terminated`/`truncated` MDP walkthrough, DQN vs PPO comparator, live Base Reward Calculator, interactive 3-lane SVG PBRS `speed_headway_exp` lab, clickable `(5, 5)` `KinematicObservation` matrix inspector, `2 X 2 X 2` `RQ1`-`RQ4` factorial lens explorer, Fixed vs Optuna / Pass 3 audit view, Pilot `P1`-`P6` explorer with `P2` parity toggle (`P1-13`) and `P5` runtime bar chart, 5-dimension evaluation/seed partition navigator, technical/checkpointing audit register, `24` flashcards, `15`-MCQ diagnostic quiz, `20` mock examiner prompts with 90s timer and rubric, Light/Dark theme switcher, global search with empty state, and `localStorage` JSON progress export/import/reset.
- Synchronized `docs/MILESTONES.md` (marking Passes 5 and 6 `[x]`, updating `Document status`, `Current handoff`, and appending the Pass 5-6 execution run log while keeping Pass 4 `pilot_v2/` desktop reruns at `[-]`) and `README.md` (`Project status`, `docs/` map, and `53-test` command summary).

### 2. Files created and modified
- Created: `docs/PRESENTATION_OUTLINE.md`, `docs/thesis_defense_trainer.html`.
- Modified: `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- Untouched (SHA-256 verified): `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `src/`, `configs/`, `tests/`, `experiments/pilot/`, `results/processed/pilot/`, `papers/`.

### 3. Evidence and verification performed
- Canva template & data verification: extracted and visually inspected all `14` rendered slides of `docs/THESIS - FINAL TERM.pdf` and cross-checked `P1`-`P6` metrics against `results/processed/pilot/` (`leg_a`, `p1`, `p2`, `p3`, `p4`, `p5`, `p6`).
- Contrast verification (`contrast-check.py`): verified `48` Light/Dark foreground, badge, and UI-border color pairings (normal text `>= 5.74:1`, UI borders `>= 4.20:1`).
- Visual preview (`html_preview`): inspected rendered PNGs at `1280` Light, `1280` Dark, `768` Tablet, and `390` Mobile with `consoleMessages: []` after removing `100dvh` locks, placing the mobile quickbar non-fixed under `<header>`, ordering nav groups `01`-`12`, and adding `[hidden] { display: none !important; }`.
- Live headless Chrome CDP verification (`/usr/bin/google-chrome`): passed `CDP_ALL_PASS` clicking through Modules `01`-`12`, Light/Dark toggle, sidebar collapse, global search empty state & reset, Base Reward Calculator, PBRS Lab, `(5, 5)` matrix inspector, `RQ3` DiD cell explorer, `P2` parity toggle, `P5` SVG chart, audit accordions, flashcard flip/mastery, 15-MCQ validation/submit/retry, 90s examiner timer tick/pause/reset, JSON export, invalid-JSON import error feedback, reset modal, `768`/`390` overflow checks, `44px` min mobile tap targets, and drawer Escape close (`0` console errors, `0` JS exceptions).
- Post-edit copywriting & hash gate: verified unchanged baseline `SHA-256` checksums on all `7` immutable reference files, intact `MILESTONES.md` lines `10-17` and `D01`-`D20`, `0` external URLs in HTML, and `0` em dashes, spaced double hyphens, emojis, conjunction slips, or antislop buzzwords across all new/edited artifacts.

### 4. Decisions made vs still open
- Completed on laptop (`AxelZeed`): Pass 5 Canva presentation outline (`docs/PRESENTATION_OUTLINE.md`) and Pass 6 standalone HTML defense trainer (`docs/thesis_defense_trainer.html`) ready for Axel's upcoming Chapter III oral presentation.
- Still open / deferred: Axel's manual Canva slide assembly/review; Pass 4 desktop execution (`R4-01`, `R4-02`, optional `R4-03` into `pilot_v2/` on primary Ubuntu RTX 3050 desktop PC `Ryzen 3 3100`) awaiting `[!] Pass 4 rerun-plan approval gate` in `docs/MILESTONES.md` before `DRAFT_REPORT.*` updates, Pass 6 `pilot_v2/` numeric refresh (if changed), repository hygiene cleanup, Phase 5 Stage 5.1 freeze, and Stage 6.4-6.5 completion.

### 5. Risks and limitations
- `docs/thesis_defense_trainer.html` currently reflects validated Pass 1-3 specs and historical `P1`-`P6` pilot numbers (`P4` and `P6` scheduled for desktop `pilot_v2/` rerun before Phase 5); once Pass 4 `R4-01` to `R4-03` finish on the desktop PC, `Module 09` and related quiz/flashcard pilot figures should receive a quick sync alongside `DRAFT_REPORT.*`.
- Canva AI output generated from `docs/PRESENTATION_OUTLINE.md` requires manual visual verification by Axel inside Canva to ensure placeholder ESG graphics are replaced and text fits slide boxes cleanly.

### 6. Exact next action
- Use `docs/PRESENTATION_OUTLINE.md` to populate the `14`-slide Canva deck (`docs/THESIS - FINAL TERM.pdf`) and practice oral defense with `docs/thesis_defense_trainer.html`; afterward, on the primary Ubuntu RTX 3050 desktop PC, review and approve `[!] Pass 4 rerun-plan approval gate` in `docs/MILESTONES.md` to run `pilot_v2/` before Phase 5 Stage 5.1.

### 7. Approval status
- Built under Axel's explicit session request (`"run pass 5 and 6 without running pass 4 here in laptop"`, `$antislop $antislop-copywriting`) without modifying research methodology, code, configs, tests, or historical pilot outputs; Pass 4 rerun execution remains paused awaiting Axel's sign-off on desktop.

---

## 2026-12-07 00:21 +07:00: Pass 3 closure and Pass 4 Part 1 pilot reassessment, classification, and minimum rerun plan (`R4-01` to `R4-03`)

### 1. What changed
- Closed **Pass 3 (`[x]`)** in `docs/MILESTONES.md` upon starting **Pass 4** on `2026-12-07`, and completed Pass 4 items 1 to 4 across all pilot stages `P1`-`P6` (`39` `run_metadata.json` runs, `4` HPO studies totaling `20` trials, `30` `configs/pilot/*.yaml` files, and `55` files under `results/processed/pilot/`).
- Built the pre-fix `eval_summary.csv` vs post-final-`train()` `checkpoints/final/model.zip` (`behavior_*.json`) parity matrix across all `31` non-P4/P6 pilot runs: verified `0.000` drift across `P1` (`4/4`), `P2_PPO` (`7/7`), `P3_PPO` (`2/2`), and `P5_PPO` (`4/4`), and quantified pre-/post-final-`train()` shifts in DQN runs (`P2_DQN_T2 s101` jumped from `16.768, 0.60` crash in `eval_summary.csv` to `21.409, 0.10` crash in `behavior_*.json`, giving 3-seed checkpoint means `P2_DQN_T2 = 20.324`, `SD = 2.022`, `0.233` crash, `1/3` zero-crash seeds vs `P2_DQN_T3 = 19.964`, `SD = 3.526`, `0.167` crash, `2/3` zero-crash seeds). Confirmed `p2_dqn_t3_algo.yaml == dqn_fixed.yaml` and `p2_ppo_t2_algo.yaml == ppo_fixed.yaml` match verbatim, resolving `P1-13` via reinterpretation without retraining `P2`.
- Classified `P1`, `P3` (`PBRSRewardWrapper` and `pbrs_speed_headway_exp.yaml` unchanged; `diag_*.json` confirms `max_step_additive_error = 0.0`, `terminated_phi_next_nonzero_count = 0`, shaping ratio `2.93%-4.44%`), and `P5` (`10.35x`/`11.16x` speedup) as reusable, `P2` as Fixed-config valid with `P1-13` reconciliation, and `P4` (`buffer_size`, `gradient_steps = 4`, `train_freq`, `ent_coef.low = 1e-5`, `train_seeds = [200]`, `warmup = 40%`, pre-`T3-06`/`T3-07`/`T3-08`), `P6` (built from old `P4`, missing `final_eval_seeds`, hardcoded `best_trial_id`), and `results/processed/pilot/{all,leg_a,p6}/per_*.csv` (pre-Pass-3 `analysis.py` schema and `seed = 0`) as outdated and scheduled for minimum reruns/regeneration.
- Verified `compute_timesteps_to_threshold(..., tau_c = 0.10, consecutive = 2)` across all `13` `20k` `P2`/`P3` runs (`0/13` cross `tau_R = 22.5` or `23.0` within `20k`; `max = 22.84`), motivating optional `R4-03` (`100k` Fixed DQN/PPO probe).
- Defined the isolated historical preservation layout (`configs/pilot/`, `experiments/pilot/`, and `results/processed/pilot/` remain untouched; Pass 4 reruns write only to `configs/pilot_v2/`, `experiments/pilot_v2/`, `results/processed/pilot_v2/` + `provenance_manifest.json`), post-rerun test checklist, and minimum rerun plan (`R4-01` `P4v2`, `R4-02` `P6v2` + `analyze` regeneration, optional `R4-03` `100k` Fixed threshold probe), pausing at `[!] Pass 4 rerun-plan approval gate`.

### 2. Files created and modified
- Modified: `docs/MILESTONES.md`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `docs/CHANGELOG.md`.
- Untouched: `src/`, `configs/`, `tests/`, `experiments/pilot/`, `results/processed/pilot/`, `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/LITERATURE.md`, `README.md`, `papers/`.

### 3. Evidence and verification performed
- Audited host context (`AxelZeed`, Debian 13 `Linux 6.12.107+deb13-amd64`, `Intel Core i5-1235U`, `10` cores / `12` logical CPUs), `git log -n 10` (`84e520d`), `39/39` `experiments/pilot/**/run_metadata.json` (`39/39` `checkpoints/final/model.zip` present), `4/4` `experiments/pilot/hpo/*` studies (`20` trials), `p6_audit.json` (`all_checks_passed: True`, `55` files), `P4` vs Pass 3 `main` YAML diffs, `P2` vs Fixed equality (`True`), `P3` `diag_*.json`, and `20k` `tau_R` curve checks.
- Passed `PASS_4_AUDIT_GATE_OK` confirming unchanged `SHA-256` checksums on all `10` baseline files, zero edits in `src/`/`configs/`/`tests/`/`experiments/pilot/`/`results/processed/pilot/`, intact `D01`-`D20`, `Pass 3 [x]`, `Pass 4 [-]` (`4/6 [x]`, `[!] Pass 4 rerun-plan approval gate`, `7`-row classification matrix, `3`-row rerun plan), `0 [x]` in Passes `5-6`, and zero forbidden dashes, emojis, or antislop buzzwords across all Pass 4 additions.

### 4. Decisions made vs still open
- Locked by this audit (`2026-12-07`): `P1`, `P3`, and `P5` need no rerun; `P2` needs checkpoint-parity reinterpretation rather than retraining; historical `pilot/` artifacts remain untouched when `pilot_v2/` executes.
- Open at `[!] Pass 4 rerun-plan approval gate`: Axel's approval of mandatory `R4-01` (`P4v2`, `~50-55 min` 2-parallel) and `R4-02` (`P6v2` + `analyze` regeneration, `~5-6 min` 2-parallel), yes/no decision on optional `R4-03` (`100k` Fixed DQN/PPO threshold & PPO-escape probe, `~25 min` 2-parallel), confirmation of `pilot_v2/` isolation, and execution host choice (`AxelZeed` laptop now vs primary Ubuntu RTX 3050 desktop PC `Ryzen 5 5600G`), alongside repository hygiene and `Stage 6.5` advisor checks.

### 5. Risks and limitations
- Current working host is `AxelZeed` (`Intel Core i5-1235U` Debian 13 laptop) rather than the RTX 3050 desktop PC (`Ryzen 5 5600G`), so runtime timings for any runs executed on `AxelZeed` cannot be blended directly into RTX 3050 PC throughput benchmarks without explicit host separation.
- No `100k`-step calibration run exists yet for `dqn_fixed.yaml` or `ppo_fixed.yaml`; without optional `R4-03`, `tau_R = 23.0` (`22.5` fallback) and PPO escape from passive `20 m/s` driving remain inferred rather than empirically measured at `100k` prior to Phase 5.

### 6. Exact next action
- Axel reviews the `P1`-`P6` classification and approves `R4-01`, `R4-02`, whether to include `R4-03`, `pilot_v2/` isolation, and the execution host (`AxelZeed` vs desktop PC) at `[!] Pass 4 rerun-plan approval gate` in `docs/MILESTONES.md`.

---

## 2026-12-06 23:29 +07:00: Pass 2 closure (`"P2 approved"`) and Pass 3 technical implementation & configuration audit (`T3-01` to `T3-10`)

### 1. What changed
- Closed **Pass 2 (`[x]`)** in `docs/MILESTONES.md` following Axel's explicit approval (`"P2 approved, continue as recommended"`) covering `M2-01` to `M2-07`.
- Completed all `23` **Pass 3** technical audit checks across `src/`, `configs/`, `tests/`, and `.venv`, and enacted all approved Pass 2 revisions plus three verified technical bugfixes (`T3-06` to `T3-08`):
  - `T3-01` (`M2-02`): Updated `src/hpo.py` to set DQN `"gradient_steps": 1` (removing the prior `gradient_steps = n_envs = 4` UTD confound against Fixed DQN) and updated `configs/main/hpo_e03_dqn_orig.yaml` and `configs/main/hpo_e04_dqn_pbrs.yaml` `train_freq` to `[1, 2, 4]`.
  - `T3-02` (`M2-03`): Updated `SEED_PARTITIONS["optuna_train"]` in `src/utils/seeding.py`, `configs/experiments/experiment_matrix.yaml`, and all four `configs/main/hpo_*.yaml` files to `n_trials: 30`, `pruner_warmup_fraction: 0.60` (`15,000` steps), and `train_seeds: [200, 201]`.
  - `T3-03` (`M2-04`): Raised `ent_coef.low` from `1.0e-5` to `1.0e-3` in `configs/main/hpo_e07_ppo_orig.yaml` and `configs/main/hpo_e08_ppo_pbrs.yaml`.
  - `T3-04` (`M2-05`): Split `main_eval_periodic` (`5000..5019`) from disjoint `main_eval_final` (`6000..6029`) in `src/utils/seeding.py`, added `final_eval_seeds` + disjointness guards across `src/utils/config.py`, `src/hpo.py`, `src/train.py` (`run_dry_run`), `src/evaluation/behavior.py`, and `src/evaluate.py` (`--seed-set {final,periodic}`, defaulting to `"final"`), and updated `configs/experiments/experiment_matrix.yaml` plus all `8` `configs/main/e01..e08*.yaml` files.
  - `T3-05` (`M2-01`, `M2-07`): Updated `configs/experiments/experiment_matrix.yaml` (`threshold_tau_r: 23.0`) and `src/evaluation/analysis.py` + `src/analyze.py` to default bootstrap `seed = 42`, add `tau_r = 23.0` (`tau_c = 0.10`, `consecutive = 2`) threshold summaries and CLI flags (`--tau-r`, `--tau-c`, `--consecutive`, `--bootstrap-seed`), and prefer `final_eval/eval_summary.csv` when present.
  - `T3-06` (bugfix): Updated `src/hpo.py` `--n-trials` chunk resumption to count only `COMPLETE` and `PRUNED` trials toward remaining quota and record cumulative `hpo_wall_clock_sec` alongside `session_wall_clock_sec`.
  - `T3-07` (bugfix): Updated `OptunaPruningCallback` (`src/hpo.py:376`) and error cleanup in `src/hpo.py` to skip redundant intermediate `val_eval_seeds` evaluations on secondary HPO seeds (`report_to_optuna=False`, preserving finite checks and post-training final validation) while retaining `active_cb.eval_history` when `TrialPruned` or `FloatingPointError` occurs.
  - `T3-08` (bugfix): Exported `hpo_study_id` and `best_trial_id` from `src/hpo.py` into `best_algorithm_config.yaml` and wired optional auto-inheritance through `AlgorithmConfig` / `load_algorithm_config()` / `load_experiment_config()` in `src/utils/config.py`.
  - `T3-09` & `T3-10` (verified clean): Verified PBRS `DummyVecEnv` terminal (`phi_next = 0.0`) vs truncation handling (including `P3` `train_episodes.csv` collision+horizon boundary steps), Optuna `gamma -> gamma_shaping` propagation (`P6_E04` `0.995`, `P6_E08` `0.9`), `SB3 2.9.2` proportional `exploration_fraction` and DQN mid-decay resume state preservation, `67/67` `requirements-lock.txt` `.venv` parity, and cataloged intentional `configs/pilot/` drift for Pass 4.
- Added `5` Pass 3 regression tests across `tests/test_hpo.py` and `tests/test_reproducibility.py`, synchronized `docs/EXPERIMENT.md` and `docs/RESEARCH.md`, added the `T3-01` to `T3-10` register + `2026-12-06 23:29 +07:00` handoff + Pass 3 run log in `docs/MILESTONES.md`, and set `[!] Pass 3 exit gate`.

### 2. Files created and modified
- Modified (`src/`): `src/utils/seeding.py`, `src/utils/config.py`, `src/hpo.py`, `src/evaluate.py`, `src/evaluation/behavior.py`, `src/train.py`, `src/evaluation/analysis.py`, `src/analyze.py`.
- Modified (`configs/`): `configs/experiments/experiment_matrix.yaml`, `configs/main/e01_dqn_orig_fixed.yaml`, `configs/main/e02_dqn_pbrs_fixed.yaml`, `configs/main/e03_dqn_orig_optuna.yaml`, `configs/main/e04_dqn_pbrs_optuna.yaml`, `configs/main/e05_ppo_orig_fixed.yaml`, `configs/main/e06_ppo_pbrs_fixed.yaml`, `configs/main/e07_ppo_orig_optuna.yaml`, `configs/main/e08_ppo_pbrs_optuna.yaml`, `configs/main/hpo_e03_dqn_orig.yaml`, `configs/main/hpo_e04_dqn_pbrs.yaml`, `configs/main/hpo_e07_ppo_orig.yaml`, `configs/main/hpo_e08_ppo_pbrs.yaml`.
- Modified (`tests/` & `docs/`): `tests/test_hpo.py`, `tests/test_reproducibility.py`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- Untouched: `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/LITERATURE.md`, `README.md`, `configs/pilot/*.yaml`, `configs/algorithms/*.yaml`, `configs/environments/*.yaml`, `configs/experiments/pbrs_speed_headway_exp.yaml`, `experiments/pilot/`, `results/processed/pilot/`, `papers/`.

### 3. Evidence and verification performed
- `.venv` & library probes: confirmed `67/67` `requirements-lock.txt` matches (`0` mismatches), `DummyVecEnv` PBRS terminal vs truncated potential handling, `P3` `train_episodes.csv` boundary steps (`2` in `P3_DQN`, `4` in `P3_PPO`), DQN mid-decay resume (`25/100`, `reset_num_timesteps=False` preserves `eps = 0.5250`, `_total_timesteps = 100`, `_n_calls`), and `P6_E04`/`P6_E08` `gamma_shaping` equality (`0.995` / `0.9`).
- Post-edit CLI & suite verification: `.venv/bin/pip check` -> `No broken requirements found.`; `.venv/bin/python -m src.environments.verify` exited `0`; `load_experiment_matrix()`, `4/4` `load_hpo_config()`, and `train --dry-run` on `e01`, `e02`, `e05`, and `e06` (`eval=20`, `final=30`, `gamma_shaping=0.95` on `e02`/`e06`) exited `0`; and full `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_hpo.py tests/test_reproducibility.py` reported **`53 passed in 86.77s (0:01:26)`** (`0` failures, `0` skipped).
- Post-doc gate verification: confirmed untouched SHA-256 digests (`docs/UAS_Edgi Axel_2023130007.docx` `002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b` and `9` other baseline hashes), intact `MILESTONES.md` lines `10-17` and `D01`-`D20`, `Pass 1 [x]`, `Pass 2 [x]`, `Pass 3` (`23/23 [x]` + `[!] exit gate` + `T3-01`..`T3-10`), `0` checked items in Passes `4-6`, and zero forbidden dashes or antislop buzzwords across all edited documentation.

### 4. Decisions made vs still open
- Locked & enacted (`2026-12-06`): All `M2-01` to `M2-07` decisions approved by Axel (`"P2 approved, continue as recommended"`) and implemented in code/configs/specs, plus `T3-06` to `T3-08` reproducibility/logging bugfixes.
- Open at Pass 3 exit gate awaiting Axel's sign-off: review of `T3-01` to `T3-10` audit findings and repairs, plus upcoming Pass 4 minimum pilot rerun approval, `tau_R = 23.0` (`22.5` fallback) threshold confirmation on Pass 4 pilots, repository hygiene (`DRAFT_REPORT_ORIGINAL.*`, `4` untracked `papers/` PDFs, uncommitted diff, `UAS_Edgi Axel_2023130007.docx` tracking), and institutional/advisor checks (`Stage 6.5` / `LITERATURE.md`).

### 5. Risks and limitations
- Historical pilot artifacts (`experiments/pilot/`, `results/processed/pilot/`, `configs/pilot/*.yaml`) and `docs/DRAFT_REPORT.*` still reflect pre-Pass-3 settings (`P4` used `gradient_steps = 4`, single `[200]` seed, `40%` warmup, `ent_coef` floor `1e-5`, and `P6` evaluated `{4000..4009}`) until Pass 4 executes approved reassessment/reruns and updates the working manuscript.

### 6. Exact next action
- Axel reviews and signs off on `[!] Pass 3 exit gate` in `docs/MILESTONES.md`, clearing the project to start **Pass 4 (Pilot result reassessment, P2 provenance reconciliation, minimum rerun plan, and post-Pass-4 `DRAFT_REPORT` sync)**.

---

## 2026-12-06 23:05 +07:00: Pass 1 closure (Axel overrides) and Pass 2 methodology/feasibility validation (`M2-01` to `M2-07`)

### 1. What changed
- Closed Pass 1 (`[x]`) in `docs/MILESTONES.md` incorporating Axel's explicit `2026-12-06` decisions: (`P1-01`) retain the exact submitted UAS title `EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV` without `CANONICAL` or Fixed/Optuna phrasing; (`P1-02`) complete `SURAT PERNYATAAN BEBAS PLAGIAT` blanks after final printing (`Stage 6.5`); (`P1-04`) lock Chapter III heading `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`; (`P1-05`) exclude formal working hypotheses `H1`-`H4` across specifications and future manuscript chapters (`Stage 6.5` item marked `[N/A]`); (`P1-06`) keep `IV`/`DV`/`CV` variable summary tables excluded; preserve the submitted UAS section/table structure while syncing final thesis content through Chapter V; and record that `docs/DRAFT_REPORT.docx` originated from Friday December 4's renamed `DRAFT_REPORT_SUBMIT_REVISED.docx`.
- Completed all `13` Pass 2 methodology, statistical, seed-allocation, fairness, and feasibility checks directly against `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `src/`, `configs/`, all `39` `experiments/pilot/**/run_metadata.json` runs, and all `4` `P4` Optuna studies (`20` `trials.csv` rows + `optuna_study.db` timestamps).
- Recomputed Option B runtime and resource budgets (`P1-22`), resolving three distortions in the prior `42.4-45.0 h` / `84.69 h` numbers: (`a`) pilot timestamps prove `P2`-`P6` ran 2-parallel (except solo `P2_PPO_T2/seed_102` in `215.03 s` vs `309.49 s` 2-parallel -> `1.439x` per-job SMT contention, `0.695x` solo factor, `1.390x` net speedup), meaning `84.69 h` measured worker-hours rather than true 1-job solo runtime (`55.1-64.8 h`, `59.2 h` central); (`b`) `P5_PPO` `900`-step eval overhead inflated `10x` scaling (`27.3 min` vs recalculated `24.7 min`); and (`c`) `P5_DQN` (`186` eval steps) and `P4` `K_val=10` scaling undercounted converged `100k` DQN eval (`24.9 min`), Option B `K_val=20` HPO (`8.8 h` central under ~25% post-startup pruning), and standalone `K=30` eval (`0.67 h` 2-parallel). Total baseline Option B fits `39.6-46.5 h` (`42.5 h` central) 2-parallel (`85.0` worker-h, `158-186` physical core-h, `0` GPU-h, `<3 GiB` RAM, `~4.5 GB` disk with `~3.52 GB` max replay buffers at `<= 50k`, up to `21.69M` env interactions), or `~46.9 h` 2-parallel under recommended `30 x 2`-seed HPO (`M2-03`), vs `~457.4 h` (`~19.1` continuous days) apples-to-apples 2-parallel on `highway-v0`.
- Identified two new pre-Phase-5 methodological/code defects beyond `1A`-`1D`: (`M2-04`) in `P4_PPO_*_HPO/trials.csv`, `4/5` trials tied at exact `21.12022` (`100% SLOWER`, `20.025 m/s`, `ent_coef <= 1.77e-4`) and pruned active `T3` at `8k`; and (`M2-05`) `src/evaluate.py:44` only loads `20` periodic `eval_seeds` (`5000..5019`) instead of `30` final seeds.
- Compiled decisions `M2-01` to `M2-07` in `docs/MILESTONES.md`, set `[!] Pass 2 exit gate`, synchronized `docs/RESEARCH.md` and `docs/EXPERIMENT.md`, updated `## Current handoff` to `2026-12-06 23:05 +07:00`, and appended the Pass 2 run log.

### 2. Files created and modified
- Modified: `docs/MILESTONES.md`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/CHANGELOG.md`.
- Untouched: `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/LITERATURE.md`, `README.md`, `src/`, `configs/`, `tests/`, `experiments/`, `results/`, `papers/`.

### 3. Evidence and verification performed
- Extracted exact wall-clock timings, actual vs nominal timesteps, eval step counts, and checkpoints across all `39` `experiments/pilot/` runs and `20` P4 HPO trials, verified paired `20k` PBRS delta (`+0.05%` DQN, `-0.36%` PPO), inspected `SB3 2.9.2` `OffPolicyAlgorithm.learn`/`collect_rollouts` and `src/evaluate.py:44`, and cross-checked `P1`-`P3` peak/final speed-return profiles.
- Ran post-edit verification confirming identical `SHA-256` on `docs/UAS_Edgi Axel_2023130007.docx` (`002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`) and all untouched specs/code/configs, exact `36`-file `git diff --name-only` scope, intact `MILESTONES.md` lines 10-17 and `D01`-`D20`, `Pass 1 [x]`, all `13` Pass 2 checks `[x]` with `[!] Pass 2 exit gate`, `RESEARCH.md` & `EXPERIMENT.md` sync consistency, and zero antislop buzzwords or forbidden dashes in newly added text.

### 4. Decisions made vs still open
- Locked by Axel (`2026-12-06`): Pass 1 closure with overrides on `P1-01` (title), `P1-02` (post-print blanks), `P1-04` (`BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`), `P1-05` (no formal hypotheses), `P1-06` (no `IV`/`DV`/`CV` table), and preserving UAS layout through Chapter V.
- Open at Pass 2 exit gate awaiting Axel's sign-off before Pass 3 code/config repairs: `M2-01` (`tau_R = 23.0` with `22.5` fallback), `M2-02` (Optuna DQN `gradient_steps = 1`, `train_freq in {1, 2, 4}`), `M2-03` (`60%` pruner warmup `15k` and `30 x 2` seeds `[200, 201]` vs `40 x 2` seeds in HPO), `M2-04` (PPO `ent_coef >= 1e-3`), `M2-05` (disjoint `final_eval_seeds` `6000-6029` wired into `src/evaluate.py`), `M2-06` (retain `90,000` AUC span), and `M2-07` (explicit bootstrap `seed = 42` in `src/analyze.py` / `analysis.py`), plus existing repository hygiene and Pass 4 rerun plan.

### 5. Risks and limitations
- `src/` and `configs/` still reflect pre-Pass-2 settings (`src/hpo.py:295` `gradient_steps = 4`, `hpo_e07`/`e08` `ent_coef` floor `1e-5`, single tuning `seed [200]`, `src/evaluate.py:44` `20`-seed `eval_seeds`, and `analysis.py` `seed = 0`); `docs/DRAFT_REPORT.*` will remain unsynchronized until Passes 3-4 apply approved repairs and regenerate affected pilot tables.

### 6. Exact next action
- Axel reviews `M2-01` to `M2-07` and signs off on the `Pass 2 exit gate` in `docs/MILESTONES.md` (specifically confirming `30 x 2` vs `40 x 2` HPO seed allocation in `M2-03`), authorizing **Pass 3 (Technical implementation and configuration audit)**.

---

## 2026-12-06 22:39 +07:00: Pass 1 submitted document consistency audit (`P1-01` to `P1-24`) and milestone reopening

### 1. What changed
- Executed Pass 1 read-only audit of `docs/UAS_Edgi Axel_2023130007.docx` (`337` body paragraphs/SDTs, `22` tables, `4` media entries, `6` footers, `65` references) against `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `configs/`, `src/`, `requirements-lock.txt`, and `results/processed/pilot/`.
- Documented `24` verified findings (`P1-01` to `P1-24`) in `docs/MILESTONES.md` under `Pass 1`, classifying genuine contradictions, incomplete explanations, harmless editorial differences, and unresolved decisions, and separating the final-thesis correction list from the oral presentation clarification list.
- Identified critical working-draft and specification drift during cross-checks: `DRAFT_REPORT.docx` `§3.10` still cites nonexistent `§2.2.11` hypotheses (`P1-05`), `DRAFT_REPORT.{md,docx}` state `seed = 42` for bootstrap resampling while `src/evaluation/analysis.py` defaults to `seed = 0` and uses unpaired single-task percentile resampling (`P1-20`), `EXPERIMENT.md` §7.3 retains `T_train` as the `Normalized AUC` denominator instead of the `90,000`-step `[10,000, 100,000]` span in `analysis.py:250-251` (`P1-18`), `DRAFT_REPORT.md` still places `Huang (2022)` before `Huang (2024)` and `Mnih (2013/2015)` before `Mnih (2016)` (`P1-24`), and Pilot P2 `Tabel 8` mixes pre-final-`train()` `eval_summary.csv` returns/crashes with post-final-`train()` `behavior_*.json` lane changes (`P1-13`).
- Reopened invalidated earlier `[x]` tasks to `[-]` across Stage 0.1 (`DRAFT_REPORT_ORIGINAL.*` deleted in working tree), Stage 0.2 (`4` untracked non-portable PDFs in `papers/`), Stage 0.5, Stage 4.6 / Exit gate (post-P6 `buffer_size` edit, `P1-13`, `1A`-`1D`), Stage 6.2 (`P1-05`, `P1-24`), and Stage 6.3 (`P1-03`..`P1-24`) while preserving historical evidence verbatim.
- Set Pass 1 status to `[-]` with `[!] Pass 1 exit gate`, updated `### Open post-submission and pre-Phase-5 decisions (2026-12-06)`, updated `## Current handoff`, and appended `## Post-submission Pass 1 execution run log (2026-12-06, WIB +07:00)` in `docs/MILESTONES.md`.

### 2. Files created and modified
- Modified: `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- Untouched: `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `README.md`, `src/`, `configs/`, `tests/`, `experiments/`, `results/`, `papers/`.

### 3. Evidence and verification performed
- Verified unchanged `SHA-256` checksums on `docs/UAS_Edgi Axel_2023130007.docx` (`002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`), `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `configs/main/hpo_e03_dqn_orig.yaml`, and `src/evaluation/analysis.py`.
- Verified `git diff --name-only` contains the exact same `36` pre-existing dirty files (zero additional files modified or created).
- Verified `65/65` bidirectional citation coverage in `docs/UAS_Edgi Axel_2023130007.docx` (`0` uncited references, `0` missing citations), `24/24` Pass 1 entries (`P1-01` to `P1-24`), `Pass 1` status `[-]`, `Pass 1` exit gate `[!]`, `0` checked tasks in Passes 2-6, intact lines 10-17 and `D01`-`D20`, and zero em dashes, en dashes, double hyphens, or AI slop phrases across all added text.

### 4. Decisions made vs still open
- Completed Pass 1 audit and separated action lists without editing manuscripts, specifications, configs, or code.
- Open at Pass 1 exit gate for Axel's decision: (`1`) final thesis title (`P1-01`) and Chapter III heading (`P1-04`); (`2`) restoring two-sided `H1`-`H4` into `§2.2.11` and `§1.6` vs repairing `DRAFT_REPORT.docx` `§3.10` (`P1-05`); (`3`) bootstrap RNG seed `0` vs `42` and unpaired vs paired contrast resampling (`P1-20`); (`4`) `Normalized AUC` `90,000`-step `[10,000, 100,000]` span vs adding a `step=0` eval anchor (`P1-18`); (`5`) approving the Pass 1 correction/clarification lists alongside existing pre-Phase-5 items `1A`-`1D` and repository hygiene cleanup.

### 5. Risks and limitations
- Working drafts (`DRAFT_REPORT.md` vs `DRAFT_REPORT.docx`) diverged from each other (`P1-05`, `P1-24`) and from `src/evaluation/analysis.py` (`P1-20`), so no manuscript or specification file should be rebuilt until Axel confirms the Pass 1 choices.

### 6. Exact next action
- Axel reviews `P1-01` to `P1-24` and signs off on the Pass 1 exit gate in `docs/MILESTONES.md`, then authorizes starting Pass 2 (Experimental methodology and feasibility validation) and approved manuscript/spec fixes.

### 7. Axel approval status
- Executed under Axel's explicit 2026-12-06 Pass 1 instruction; paused cleanly at `[!] Pass 1 exit gate` prior to any manuscript edit or Pass 2 start.

---

## 2026-12-06 22:18 +07:00: Post-submission roadmap integration (Passes 1-6) in MILESTONES.md and repository status audit

### 1. What changed
- Added a top-level `# Post-Submission Review & Execution Roadmap` section to `docs/MILESTONES.md` after Phase 6 while preserving the template prompt (lines 10-17), the entire Phase 0-6 structure and numbering, Decision Register `D01`-`D20`, the 13 completed decision items, and all historical execution run logs.
- Documented the two primary thesis manuscript references in `docs/MILESTONES.md`: immutable December 4, 2026 submission `docs/UAS_Edgi Axel_2023130007.docx` (`1,094,234` bytes, `SHA-256: 002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`) and revised working draft `docs/DRAFT_REPORT.{md,docx,pdf}`.
- Defined six unchecked (`[ ]`) post-submission workstreams in `docs/MILESTONES.md`: Pass 1 (Submitted document consistency audit), Pass 2 (Experimental methodology and feasibility validation), Pass 3 (Technical implementation and configuration audit), Pass 4 (Pilot reassessment and synchronization), Pass 5 (Presentation and defense preparation), and Pass 6 (Interactive thesis learning and defense application), along with the 10 governance rules and explicit bridges to Phase 5 (`Stage 5.1` freeze onward) and Phase 6 (`Stages 6.1-6.5`).
- Appended `### Open post-submission and pre-Phase-5 decisions (2026-12-06)` (`[!]`) under `## Current unresolved decisions` and updated the top status lines and `## Current handoff` for the `2026-12-06` post-submission transition.
- Recorded existing repository and milestone conflicts discovered during read-only inspection (`docs/DRAFT_REPORT_SUBMIT_REVISED.{docx,pdf}` absent from `docs/`, `docs/DRAFT_REPORT_ORIGINAL.{md,docx,pdf}` deleted in the working tree since commit `84e520d`, `4` untracked non-portable PDFs in `papers/`, `36`-file uncommitted diff since `84e520d`, and internal `MILESTONES.md` discrepancies across Stage 0.1, Stage 3.2, Stages 4.4-4.6, Stage 6.3, and `Current unresolved decisions`).

### 2. Files created and modified
- Modified: `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- Untouched: `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `README.md`, `src/`, `configs/`, `tests/`, `experiments/`, `results/`, `papers/`.

### 3. Evidence and verification performed
- Verified pre-edit and post-edit `SHA-256` checksums confirming `docs/UAS_Edgi Axel_2023130007.docx` remained byte-identical (`002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`).
- Verified `git status -s` and `git diff --name-only` showing no changes to code, YAML configs, tests, manuscripts, or pilot outputs in this session.
- Verified structurally across `docs/MILESTONES.md` and `docs/CHANGELOG.md` that lines 10-17, Phases 0-6, `D01`-`D20`, and historical logs remained intact, all Pass 1-6 tasks are marked `[ ]`, and all added lines contain zero em dashes, en dashes, or double hyphens.

### 4. Decisions made vs still open
- Added the Pass 1-6 planning roadmap and open decision items to `docs/MILESTONES.md` without executing Pass 1 or changing any methodological setting.
- Open for Axel's decision: pre-Phase-5 repairs `1A`-`1D`, Pass 1 disposition between `docs/UAS_Edgi Axel_2023130007.docx` and `docs/DRAFT_REPORT.{md,docx,pdf}`, repository hygiene reconciliation (`DRAFT_REPORT_ORIGINAL.*`, `4` untracked `papers/` PDFs, uncommitted diff, Git tracking of the submitted UAS), institutional/advisor items, post-exam batch schedule (Pass 2), and minimum pilot reruns (Pass 4).

### 5. Risks and limitations
- The working tree retains `36` modified or deleted tracked files relative to commit `84e520d` plus untracked PDFs and the untracked submitted UAS; Pass 3 and Phase 5 Stage 5.1 require a clean, agreed repository baseline before freezing.
- The submitted UAS XML already shows factual divergence from `docs/DRAFT_REPORT.docx` (for example, the `90.000` Normalized AUC denominator present in `DRAFT_REPORT.docx` is absent in the submitted UAS XML), awaiting systematic Pass 1 logging.

### 6. Exact next action
- Axel reviews the new `Post-Submission Review & Execution Roadmap` in `docs/MILESTONES.md` and approves starting Pass 1: read-only extraction and section-by-section discrepancy auditing of `docs/UAS_Edgi Axel_2023130007.docx` against `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, and `results/processed/pilot/`.

### 7. Axel approval status
- Executed directly under Axel's explicit 2026-12-06 roadmap-update task; paused cleanly prior to Pass 1 implementation pending Axel's review.

---

## 2026-12-04 23:40 +07:00: Submission-readiness audit and OOXML revision of `DRAFT_REPORT_SUBMIT.docx` plus Phase 5 DQN `buffer_size` search-space correction

### 1. What changed
- **Preserved untouched submission backup:** Copied original `/home/axel/Downloads/DRAFT_REPORT_SUBMIT.docx` (`1,046,276` bytes) before any edits to scratch backup `DRAFT_REPORT_SUBMIT_BACKUP.docx` (`SHA-256: f7c1670794444e75f19cfe9aa75fad6c6e11d718831772e42bd8b19364b0fe70`). Left `docs/DRAFT_REPORT.docx` untouched as reference only.
- **Implemented Priority 1.2 DQN `buffer_size` search-space correction for main Phase 5 HPO:**
  - Updated `configs/main/hpo_e03_dqn_orig.yaml` (`line 31`) and `configs/main/hpo_e04_dqn_pbrs.yaml` (`line 31`) from `[50000, 100000, 200000]` to `[10000, 20000, 50000]`, so all three candidates vary active buffer behavior during both `25,000`-step HPO trials and `100,000`-step retraining while retaining the Fixed buffer size `50,000`. Left historical Pilot P4 configs (`configs/pilot/p4_dqn_*_hpo.yaml`) untouched.
  - Synced `docs/EXPERIMENT.md` (`line 239`) and `docs/DRAFT_REPORT.md` (`Tabel 19`, `§3.8` item 2, and `Becktepe` before `Bécsi` in `DAFTAR PUSTAKA`).
- **Created revised submission package (`docs/DRAFT_REPORT_SUBMIT_REVISED.docx` and `62`-page `docs/DRAFT_REPORT_SUBMIT_REVISED.pdf`) via surgical OOXML script (`revise_submit_docx.py`):**
  - Rebuilt `word/footer5.xml` with dynamic `PAGE` field + `<w:pgNumType w:fmt="lowerRoman" w:start="3"/>` on the TOC section so `DAFTAR ISI` renders `iii` and `iv` (instead of duplicated `iii`).
  - Rebuilt TOC (`SDT`) with `<w:tab w:val="right" w:leader="dot" w:pos="7940"/>` (fixing off-page `pos="12000"`) and added all 50 headings (`BAB I`-`III`, subheadings `1.1`-`3.10`, `DAFTAR PUSTAKA`) verified against rendered LibreOffice PDF page numbers.
  - Aligned `§1.6` item 3 to `BAB III METODOLOGI PENELITIAN` and removed the stale `"Penamaan serta susunan rinci subbab Bab III..."` supervisor placeholder.
  - Polished `§3.4.3` (`gamma` -> `γ`, *telescoping* nuance, existing `Pilot P3` live-rollout step diagnostics), `§3.7.1` (`normalize_reward = True` linear mapping and `20,77`-`21,32` passive-`SLOWER` floor), and `§3.7.2` (`(s_t, a_t, s_{t+1})` bridge to `(s, a, s')`, observation-pair `F(o_t, o_{t+1})`, collision penalty `F = -Φ(o_t)`, and *telescoping*).
  - Added exact code-verified `speed_headway_exp` equations (`src/rewards/pbrs.py:14-53`), symbol/clip/empty-set (`φ_headway = 1,0` when `I_front = ∅`)/range `(0,0; 0,5]` explanations (`a.-e.`), paired notation + widened column widths + repeating header + `cantSplit` in `Tabel 18` (`§3.7.3`).
  - Updated `Tabel 19` (`buffer_size = {10.000; 20.000; 50.000}`), fixed `γ`, added transparent Optuna HPO disclosures (`a.-d.` in `§3.8` covering `buffer_size`, `gradient_steps = 4` vs `1` UTD asymmetry, `25k` vs `100k` `exploration_fraction` scaling, and `learning_starts = 5.000` vs `MedianPruner`/`seed 200`), centered `Tabel 21` caption + added `5000-5019` periodic eval row (`§3.9`), and updated `§3.10` + `Tabel 22` (`Normalized AUC` `90.000` denominator, `percentile bootstrap 95%`, passive-`SLOWER` flaw + recommended threshold fix, `a.-d.` `Hipotesis 1`-`4` mapping with independent `numId="15"`, unpaired bootstrap disclosure, and `cantSplit` / column widths).
  - Swapped `Becktepe` before `Bécsi`, `Huang (2024)` before `Huang (2022)`, and `Mnih (2016)` before `Mnih (2015)` per APA 7th §9.46, and completed verified publication metadata for `De Moor et al. (2022)`, `Henderson et al. (2018)`, `Ibrahim et al. (2024)`, `Ito et al. (2026)`, and `Sutton & Barto (2016)`.

### 2. Files created and modified
- **Created:** `docs/DRAFT_REPORT_SUBMIT_REVISED.docx`, `docs/DRAFT_REPORT_SUBMIT_REVISED.pdf`.
- **Modified:** `configs/main/hpo_e03_dqn_orig.yaml`, `configs/main/hpo_e04_dqn_pbrs.yaml`, `docs/EXPERIMENT.md`, `docs/DRAFT_REPORT.md`, `docs/CHANGELOG.md`, `docs/MILESTONES.md`.
- **Untouched:** `docs/DRAFT_REPORT.docx`, frozen experiment/reward/evaluation Python modules (`src/`), `configs/algorithms/*.yaml`, `configs/experiments/experiment_matrix.yaml`, `configs/pilot/*.yaml`, and `results/`.

### 3. Evidence and verification performed
- Backup `SHA-256` verified (`f7c1670794444e75f19cfe9aa75fad6c6e11d718831772e42bd8b19364b0fe70`).
- Automated DOCX/PDF verification on final build: `50/50` TOC entries matching PDF pages (`0` mismatches), Roman footers `iii` and `iv`, `Tabel 1..22` & `Gambar 1..3`, `65/65` APA citation bijection (`0` uncited refs, `0` out-of-order refs), `0` backslashes/em-dashes/en-dashes across paragraphs, and `0` stale placeholder text.
- Rendered PDF visual inspection (`pdftoppm` 150 DPI) verified `rev-04`/`05` (`DAFTAR ISI` + `iii`/`iv`), `rev-47`/`48` (`§3.7.3` equations & repeating `Tabel 18` without split rows), `rev-52`/`53` (`Tabel 22` without mid-word breaks or split rows), `rev-54` (`a.-d.` `Hipotesis 1`-`4`), and `rev-57`/`59`/`60` (`DAFTAR PUSTAKA` APA ordering and updated entries).
- `load_hpo_config` confirmed `[10000, 20000, 50000]` on `hpo_e03`/`hpo_e04` and unchanged `[50000, 100000, 200000]` on `p4_dqn_*_hpo.yaml`; `.venv/bin/pip check` and `.venv/bin/pytest -v` (`48 passed`).

### 4. Decisions made vs still open
- Applied only the requested `buffer_size` `[10000, 20000, 50000]` correction in `hpo_e03`/`hpo_e04`.
- **Still open for Axel's decision:** (1) aligning Fixed DQN `gradient_steps=1` vs Optuna DQN `gradient_steps=4`; (2) raising `tau_R >= 23.0` and/or requiring minimum `weighted_average_speed >= 23.0-25.0 m/s` before Phase 5; (3) accepting or revising `exploration_fraction` / `learning_starts=5000` / single tuning `seed 200`; (4) separating or keeping `5000-5019` periodic eval inside `5000-5029` final eval; (5) completing blank front-matter fields in `SURAT PERNYATAAN BEBAS PLAGIAT`, confirming `Bandung, 2027` on cover/approval pages, and confirming intentional omission of `ABSTRAK`/`DAFTAR GAMBAR`/`DAFTAR TABEL` for this submission.

### 5. Exact next action
- Review open methodological and front-matter decisions above, fill in `SURAT PERNYATAAN BEBAS PLAGIAT` before formal binding, and confirm Phase 5 config freeze before starting Optuna/main runs.

---

## 2026-12-04 22:32 +07:00: Pre-submission audit and safe Chapter I-III / math / bibliography repairs

### 1. What changed
- **Completed pre-submission audit across Chapters I-III (`docs/DRAFT_REPORT.md`), exported DOCX/PDF, and experiment codebase (`src/`, `configs/`, `results/processed/pilot/`):**
  - Sent two-part pre-edit audit report (`VERIFIED`, `PARTIALLY VERIFIED`, `NOT VERIFIED`, `INCORRECT`) covering Priority 1 (experimental protocols), Priority 2 (PBRS math & statistical methods), and Priority 3 (document/formatting/citation checks).
  - Created a full pre-edit backup snapshot outside the repository under the conversation scratch folder (`backup_pre_audit_20261204/`) preserving Axel's `16:43` `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.pdf`, `docs/LITERATURE.md`, and `src/utils/export_draft.py`.
- **Applied safe document-only, mathematical, and bibliography repairs without modifying frozen experimental configs (`AGENTS.md` §4 preserved):**
  - **`src/utils/export_draft.py`:** Added `"target"`, `"bias"`, `"lainnya"` to the upright math token set inside `_append_math_runs` (`lines 251-257`).
  - **`docs/DRAFT_REPORT.md`:**
    - Converted `DAFTAR SIMBOL` (`lines 69-72`) to LaTeX symbols (`$F(s_t, s_{t+1})$`, `$\gamma$`, `$\Phi(s)$`, `$R$ dan $R'$`).
    - Removed obsolete Ch3 supervisor-confirmation sentence from `§1.6` item 3 (`line 136`).
    - Updated broken `Gambar 1` link (`line 287`) to `figures/variation_d_two_level_architecture.png` matching Axel's `16:43` DOCX swap.
    - Updated `§3.4.3` (`lines 453-463`) with $\gamma$ symbol consistency, *telescoping* nuance on the `2,93%`-`4,44%` episode ratio, and existing `Pilot P3` live-rollout step diagnostics (`diag_*.json`), noting per-step mean absolute ratio as an auxiliary main-analysis metric.
    - Updated `§3.7.1`-`§3.7.3` (`lines 594-662`): documented `normalize_reward = True` passive-`SLOWER` floor (`20,77`-`21,32` return at `20,03` m/s, `0,0%` col); bridged `(s_t, a_t, s_{t+1})` to `(s, a, s')` and observation-based `F(o_t, o_{t+1})` plus collision transition `F = -\Phi(o_t)`; added exact code-verified `speed_headway_exp` equations (`src/rewards/pbrs.py:14-53`), `(5, 5)` observation scales (`80,0`, `200,0`, `4,0 * L = 12,0`), missing/absent neighbor fallback (`\phi_headway = 1,0`), boundedness `(0,0; 0,5]`, and paired `Tabel 18` notation.
    - Added transparent structural limitation disclosures to `§3.8` (`gradient_steps=1` Fixed vs `gradient_steps=4` Optuna DQN UTD asymmetry; `25k`-step `buffer_size` inertness, `4x` `exploration_fraction` horizon scaling, `learning_starts=5000` vs `MedianPruner` at `10k`; single tuning `seed 200`), `§3.9` (`Tabel 21` & prose noting `5000-5019` periodic eval as a read-only subset of `5000-5029` final eval with zero checkpoint selection), and `§3.10` (`Normalized AUC` denominator fixed from `100.000` to `90.000` per `src/evaluation/analysis.py:251`, passive-`SLOWER` caveat on `tau_R = 20,0`, explicit `Hipotesis 1`-`4` mapping to `E01`-`E08` contrasts including 3-way `DiD_DQN - DiD_PPO`, and exact percentile/IQM/unpaired/nominal-95%-CI bootstrap assumptions).
    - Completed 4 verified incomplete entries in `DAFTAR PUSTAKA` (`De Moor et al., 2022`, `Henderson et al., 2018`, `Ibrahim et al., 2024`, `Ito et al., 2026`) while keeping `Sutton & Barto (2016)` faithful to the local corpus PDF.
  - **`docs/LITERATURE.md`:** Synced the same 4 verified APA 7 entries (replacing guessed/placeholder text; keeping `[VERIFY]` only where DOI/URL was not verified).
- **Rebuilt deliverables:** Exported updated `docs/DRAFT_REPORT.docx` and `74`-page A4 `docs/DRAFT_REPORT.pdf` (preserving `variation_d_two_level_architecture.png` as `Gambar 1`, `ch3_pbrs_architecture.png` as `Gambar 2`, `ch3_highway_fast_env.png` as `Gambar 3`).

### 2. Files created and modified
- **Modified:** `src/utils/export_draft.py`, `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/LITERATURE.md`, `docs/CHANGELOG.md`, `docs/MILESTONES.md`.
- **Untouched:** All experiment execution modules (`src/train.py`, `src/evaluate.py`, `src/hpo.py`, `src/rewards/`, `src/evaluation/`), all `configs/**/*.yaml`, and all `results/`.

### 3. Evidence and verification performed (2026-12-04, WIB +07:00)
- **Live policy reproduction (`task-213`):** Deterministic `SLOWER` (`action=4`) on `highway-fast-v0` scored `21.3202` (`4000-4009`), `20.8202` (`300-319`), `20.7702` (`5000-5019`), and `20.7869` (`5000-5029`) with `0.0%` collisions at `20.0253 m/s`.
- **Automated manuscript & PDF QA:** Verified `0` em dashes, `0` en dashes, `0` ` -- `, `0` `dimana`/`empiris`/`diskonto`/`*Sumber:` in Ch3, `0` `<w:shd>` tags in DOCX, `0` stray backslashes across all `74` PDF pages, `0` stray formatting asterisks (`4` total = 2 template `*)` footnotes + 2 multiplication `*` operators), `2/2` correct `MlpPolicy`, `90.000` in `Tabel 22`, and `variation_d_two_level_architecture.png` (`e6a0aaafff29`) embedded cleanly.
- **Visual PDF QA (`pdftoppm` 150 DPI):** Visually inspected rendered pages including `page-06`, `page-15`, `page-38`, `page-46`, `page-47`, `page-55..58`, `page-61..66`, and `page-71..72`, catching and fixing an orphan line-wrap in `§3.7.3` (`d_front` / `phi_headway`), nested `*...*` inside `**...**` in `§3.8`/`§3.10`, and bold-`E` inside `$...$` before re-verifying `v2_page-{57,61,65,66}.png`.
- **Environment & test suite (`task-350`):** `.venv/bin/pip check` (`No broken requirements found.`) and `.venv/bin/pytest -v` passed `48 passed in 76.27s`.

### 4. Decisions made vs still open
- **Still open before Phase 5 runs (cannot change silently per `AGENTS.md` §4; requires Axel's decision):**
  1. Raising `tau_R` above the passive-`SLOWER` ceiling (`22.02`) or requiring a minimum mean speed alongside `tau_R` and `tau_c` in `configs/experiments/experiment_matrix.yaml`.
  2. Harmonizing DQN update-to-data ratio between Fixed (`gradient_steps=1`, `train_freq=1`, UTD `0.25`) and Optuna (`gradient_steps=4` hardcoded in `src/hpo.py:295`, UTD `0.125-1.00` across `train_freq in {1,4,8}`).
  3. Cleaning the `25k`-step Optuna search space (`buffer_size {50k,100k,200k}` inert during `25k` trials; `exploration_fraction` `4x` duration mismatch between `25k` HPO and `100k` main; `learning_starts=5000` vs `10k` `MedianPruner`; single `seed 200`).
  4. Optionally separating `periodic_eval_seeds` (`5000-5019`) from `final_eval_seeds` (`5000-5029`).
- **Immediate submission guidance:** Submit `docs/DRAFT_REPORT.docx` or `docs/DRAFT_REPORT.pdf` (NOT stale `docs/DRAFT_REPORT_NOW.pdf`, which still contains old Chapter III titles and 13 stray backslashes).

### 5. Risks and limitations
- If Axel freezes Phase 5 configs as-is after thesis submission, those four disclosed experimental design flaws remain active limitations requiring careful interpretation in Bab IV (e.g., interpreting `mean raw return` with `weighted average speed`, noting DQN Fixed vs Optuna UTD asymmetry, and noting `buffer_size` invariance during HPO).

### 6. Exact next action
- Submit rebuilt `docs/DRAFT_REPORT.pdf` / `docs/DRAFT_REPORT.docx` for today's thesis milestone, then decide on the four pre-Phase-5 experimental fixes (`tau_R`/speed criterion, DQN `gradient_steps`, Optuna search-space cleanup, periodic vs final eval seed split) before tagging Stage 5.1 and launching Phase 5 runs.

### 7. Axel approval status
- Executed under Axel's explicit pre-submission audit & safe repair request (`2026-12-04`; zero experimental config or training/reward code altered).

---

## 2026-12-04 14:15 +07:00: Four Chapter III workflow diagram variations (editable SVG + 300-DPI PNG)

### 1. What changed
- **Created four distinct Chapter III workflow diagram variations (`src/utils/generate_workflow_variations.py`, `docs/figures/variations/*.{svg,png}`):**
  - Inspected researcher's draft diagrams (`docs/Flow_Diagram_Horizontal.png`, `docs/Flow_Diagram_Vertical.png`) and verified against `docs/DRAFT_REPORT.md` §§3.1-3.10.
  - Corrected the main experimental representation so `E01`-`E08` appear strictly as eight independent parallel experimental runs / factorial cells (zero sequential arrows between `E01`-`E08`), all converging into common deterministic unshaped evaluation (`30` episodes, `reward` asli) and cross-seed statistical comparison (`20` seeds, `IQM`, `Bootstrap CI 95%`, `DiD`).
  - Built four editable vector SVGs (`Liberation Sans` typography, monochrome academic style, zero gradients/shadows/icons/em dashes) rasterized at `2.5x` via `rsvg-convert`:
    - **Variation A (`variation_a_research_pipeline.{svg,png}`):** Chronological 4-stage research pipeline (`Persiapan` -> `Pilot P1-P6` -> `8 Kondisi Independen Paralel` split by `Fixed`/`Optuna` -> `Evaluasi & Analisis`).
    - **Variation B (`variation_b_pilot_decision_pipeline.{svg,png}`):** Pilot-focused 2-column decision pipeline (`Pilot P1-P6` test scope paired with verified findings & locked decisions feeding the next stage).
    - **Variation C (`variation_c_swimlane_experimental.{svg,png}`):** Two-swimlane experimental design separating `DQN (Off-Policy)` (`E01`-`E04`) and `PPO (On-Policy)` (`E05`-`E08`) parallel fork/join tracks converging into shared evaluation and analysis.
    - **Variation D (`variation_d_two_level_architecture.{svg,png}`):** Compact two-level thesis-page architecture (`Tingkat 1: Persiapan & Pilot P1-P6` above `Tingkat 2: Matriks 2 x 2 x 2 Paralel E01-E08 + Evaluasi/Analisis/Kesimpulan`).
- **Preserved untouched:** `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/figures/ch3_experiment_workflow.png`, all experiment code, configs, tests, pilot results, and `docs/MILESTONES.md` lines 10-17.

### 2. Files created and modified
- **Created:** `src/utils/generate_workflow_variations.py`, `docs/figures/variations/variation_a_research_pipeline.{svg,png}`, `docs/figures/variations/variation_b_pilot_decision_pipeline.{svg,png}`, `docs/figures/variations/variation_c_swimlane_experimental.{svg,png}`, `docs/figures/variations/variation_d_two_level_architecture.{svg,png}`.
- **Modified:** `docs/CHANGELOG.md`, `docs/MILESTONES.md`.

### 3. Evidence and verification performed (2026-12-04, WIB +07:00)
- **Generation & visual QA:** `.venv/bin/python -m src.utils.generate_workflow_variations` exited `0`, creating 4 SVGs (`18K`-`28K`) and 4 PNGs (`451K`-`645K`) with `0` em dashes across all SVGs. Visual inspection of all 4 PNGs caught and fixed Variation D matrix-to-evaluation arrow targeting (`y=585` -> `y=469`) and preparation step stem length, Variation A `P3`->`P4` channel clearance, Variation B `->` -> `:` typography, and Variation C duplicate `& Kesimpulan` label; all 4 PNGs re-verified cleanly.

### 4. Decisions made vs still open
- **Delivered:** Four editable SVG/PNG workflow variations with structural trade-offs and §3.1 recommendation (awaiting Axel's selection before replacing `docs/figures/ch3_experiment_workflow.png` and rebuilding `DRAFT_REPORT.{docx,pdf}`).
- **Still open:** Selection of preferred diagram variation(s) for §3.1 (and optionally §3.4), Chapter III defense (`2026-12-04`), and Phase 5 Stage 5.1 commit/tag & main execution.

### 5. Risks and limitations
- `docs/DRAFT_REPORT.{md,docx,pdf}` still embeds the earlier `docs/figures/ch3_experiment_workflow.png` until Axel chooses which variation(s) to promote into the manuscript.

### 6. Exact next action
- Axel selects the preferred diagram variation(s) (e.g., Variation A or D for §3.1, optionally Variation B for §3.4), after which `ch3_experiment_workflow.png` and `docs/DRAFT_REPORT.{docx,pdf}` can be updated in one step.

### 7. Axel approval status
- Executed directly under Axel's diagram-variation request (`2026-12-04`; no thesis text or experimental configs modified).

---

## 2026-12-04 07:02 +07:00: Supervisor-feedback Chapter III revision (`BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`, chronological `Gambar 1`, `Tabel 1`-`22`, `§3.6` Fixed tables)

### 1. What changed
- **Chronological Experimental Workflow Diagram (`src/utils/generate_ch3_diagram.py`, `docs/figures/ch3_experiment_workflow.png`):**
  - Rebuilt `Gambar 1` into a 10-stage chronological vertical workflow diagram (`Mulai` -> `1. Persiapan dan Rancangan Faktorial 2 X 2 X 2` -> `2. Pilot P1` through `7. Pilot P6` showing what was tested and the actual decision at each stage -> `8a. Jalur Fixed` / `8b. Jalur Optuna` -> `9. Eksperimen Utama 8 Kondisi (E01-E08)` -> `10. Evaluasi Akhir Tanpa Shaping dan Analisis Perbandingan` -> `Selesai (Kesimpulan)`).
- **Chapter III structural and readability revision (`docs/DRAFT_REPORT.md` `DAFTAR GAMBAR`/`TABEL`/`SIMBOL`, `§1.6` #3, `§§3.1-3.10`):**
  - Renamed Chapter III to `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` (synced in `§1.6` item 3).
  - Added `§3.1 Gambaran Umum Penelitian` placing `Gambar 1` upfront to explain the chronological research progression before technical specs (`§3.2`, `Tabel 1`-`2`).
  - Removed `Tabel 4` (independent/dependent/controlled variable table) from `§3.3` per researcher request while keeping `Tabel 3` (`E01`-`E08`) and the seed unit of analysis.
  - Revised `P1`-`P6` (`§§3.4.1-3.4.6`) around what was tested, numeric results, and resulting decisions: split `P1` dominant action & proportion (`Tabel 5`); added `SD` and mean lane-change columns to `P2` (`Tabel 8`-`9`) to clarify why `DQN T3` and `PPO T2` were selected; placed `Gambar 2` (`Agen RL` <-> `PBRS Wrapper` <-> `HighwayEnv`) in `§3.4.3` and simplified `P3` into one clean summary table (`Tabel 10`) removing redundant audit/4-neighbor tables; separated completed vs pruned trials in `P4` (`Tabel 12`); split `P5` speed (`Tabel 14`) and driving outcome (`Tabel 15`) alongside `Tabel 13` (`highway-v0` vs `highway-fast-v0`); and summarized `P6` in concise prose without the 4-row audit table.
  - Moved `SB3 vs Fixed` comparison tables (`Tabel 16`-`17`) from `§3.8` into `§3.6` (`Implementasi Algoritma DQN dan PPO serta Konfigurasi Tetap`), kept `Gambar 3` (`highway-fast-v0` screenshot) in `§3.5`, simplified `§3.7` (original reward first, PBRS equations + symbol definitions, `speed_headway_exp` intuition + `Tabel 18`, terminal vs truncation), refined `§3.8` Optuna explanation (bounded search optimality framing, separated `Parameter | Tipe Pencarian | Rentang atau Pilihan Nilai` in `Tabel 19`-`20`), simplified `§3.9` (`Tabel 21`, no checkpoint internals), and grouped `Tabel 22` (`§3.10`) across all five evaluation metric dimensions.
- **Exporter & supporting documentation (`src/utils/export_draft.py`, `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`):**
  - Added column-width profiles in `_build_table()` for the restructured 3-, 5-, and 6-column tables (`Tabel 5`, `8`-`10`, `12`, `14`-`15`, `19`-`20`) and rebuilt `docs/DRAFT_REPORT.{docx,pdf}`.

### 2. Files created and modified
- **Modified (`docs/` & `README.md`):** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/figures/ch3_experiment_workflow.png`, `docs/RESEARCH.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Modified (diagram/export helpers only):** `src/utils/generate_ch3_diagram.py`, `src/utils/export_draft.py`.
- **Preserved untouched:** All experiment/training/HPO/evaluation/reward code (`src/train.py`, `src/hpo.py`, `src/rewards/*`, `src/environments/*`, `src/evaluation/*`), all `configs/*`, `tests/*`, `papers/*`, `experiments/pilot/*`, `results/processed/pilot/*`, `docs/EXPERIMENT.md`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/DRAFT_REPORT_NOW.pdf`, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-04, WIB +07:00)
- **Figure & manuscript export QA:** `.venv/bin/python -m src.utils.generate_ch3_diagram` exited `0` (`ch3_experiment_workflow.png` `513,736` bytes, visually verified); `.venv/bin/python -m src.utils.export_draft --pdf` exited `0`, producing `docs/DRAFT_REPORT.docx` (`1,118,300` bytes) and `70`-page A4 `docs/DRAFT_REPORT.pdf` (`1,173,971` bytes) with `0` em dashes, `0` ` -- `, `0` `dimana`, `0` `empiris`/`diskonto`/`*Sumber:` in Ch3, `22`/`22` table and `3`/`3` figure parity, `0` `<w:shd>` table shading tags, and `0` stray `**`/`_{` tokens.
- **Visual PDF verification:** Rendered Chapter III pages in `/tmp/ch3_rev2_qa`, inspected `p-37`, `p-38`, `p-43..50`, `p-52..53`, `p-55`, `p-58`, `p-61` confirming crisp `Gambar 1`-`3` and clean column spacing across all tables, then deleted `/tmp/ch3_rev2_qa`.
- **Environment & regression suite (`task-90`):** `.venv/bin/pip check` (`No broken requirements found.`) and `.venv/bin/pytest -v` (`48 passed in 122.41s`) passed cleanly.

### 4. Decisions made vs still open
- **Implemented:** Full supervisor-feedback Chapter III revision (`§§3.1-3.10`, `Gambar 1`-`3`, `Tabel 1`-`22`) synced across manuscript and supporting docs (no git commit or push performed).
- **Still open:** Chapter III defense (`2026-12-04`), Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs), and Phase 6 Stages 6.4-6.5 (Chapters IV-V, `LAMPIRAN`, TOC refresh, and advisor sign-off on title/subbab naming/`[VERIFY]` bibliography fields).

### 5. Risks and limitations
- Cloned front matter keeps placeholder TOC/List-of-Figures/Table lines until final Microsoft Word / LibreOffice field refresh in Stage 6.5 after Chapters IV-V complete.

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` (Chapters I-III) for the `2026-12-04` Chapter III defense, then commit/tag Stage 5.1 on `main` and launch Phase 5 HPO and main experiments.

### 7. Axel approval status
- Executed directly under Axel's Chapter III supervisor-feedback revision instructions (`2026-12-04`; no git commit or push performed).

---

## 2026-12-03 13:18 +07:00: Chapter III readability & table-restructuring revision (`§§3.1-3.10`, `Tabel 1`-`25`, two-branch `Gambar 1`, `§1.4` seed-`200` caveat)

### 1. What changed
- **Manuscript restructuring & plain-first copywriting (`docs/DRAFT_REPORT.md` `DAFTAR GAMBAR`/`TABEL`/`SIMBOL`, `§1.4` #4, `§1.6` #3, `§§3.1-3.10`):**
  - **Readability & terminology:** Replaced dense prose and crammed multi-metric cells with plain-first Indonesian explanations followed by technical specifics; retained English RL terms (`*discount factor*`, `*learning rate*`, `*replay buffer*`, `*rollout*`, `*policy*`, `*exploration*`, `*exploitation*`, `*epsilon-greedy*`), removed `empiris` and `diskonto` from Chapter III, removed redundant `*Sumber:` captions on self-generated tables/figures, and synced the Optuna single-seed (`200`) limitation into Chapter I `§1.4` item 4.
  - **Focused tables (`Tabel 1`-`25`):** Kept `OMP_NUM_THREADS = 1` / `MKL_NUM_THREADS = 1` oversubscription note (`Tabel 1`), gave every locked library its own row/version (`Tabel 2`, role column removed, categories merged vertically in DOCX/PDF), removed role column from `Tabel 3`, separated the 5 dependent dimensions (`Tabel 4`), split `P1` performance/action (`Tabel 5`-`6`), separated `P2` DQN/PPO configs and results (`Tabel 7`-`10`), split `P3` verification/shaping-ratio/4-neighbor checks (`Tabel 11`-`13`) with plain `Q_init` context, split `P4` settings/results (`Tabel 14`-`15`), moved `highway-v0` vs `highway-fast-v0` parameter comparison (`Tabel 16`) into `P5` alongside `Tabel 17` (concise `§3.5` referring back), simplified `P6` (`Tabel 18`), tabulated `speed_headway_exp` constants (`Tabel 19`), separated `SB3` vs `Fixed` tables (`Tabel 20`-`21`), separated one-parameter-per-row Optuna search spaces (`Tabel 22`-`23`), simplified `§3.9` (`Tabel 24`), and tabulated all 14 evaluation metrics (`Tabel 25`) + numbered `1.`-`4.` comparison questions (`§3.10`).
- **Workflow diagram & exporter updates (`src/utils/generate_ch3_diagram.py`, `src/utils/export_draft.py`):**
  - Replaced the PlantUML activity diagram (`ch3_experiment_workflow.puml` removed) with a clean two-branch matplotlib block workflow diagram (`docs/figures/ch3_experiment_workflow.png`).
  - Added table column-width profiles (`2`-`7` cols), Markdown right-alignment (`---:`), vertical category merging in `Tabel 2`, and post-table/figure paragraph spacing in `src/utils/export_draft.py`; rebuilt `docs/DRAFT_REPORT.{docx,pdf}`.
- **Synced supporting docs (`docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`):** Updated Chapter III table counts (`Tabel 1`-`25`), workflow diagram notes, and handoff/run logs.

### 2. Files created and modified
- **Modified (`docs/` & `README.md`):** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/figures/ch3_experiment_workflow.png`, `docs/RESEARCH.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Modified (export/diagram helpers only):** `src/utils/generate_ch3_diagram.py`, `src/utils/export_draft.py`.
- **Deleted (generated intermediate):** `docs/figures/ch3_experiment_workflow.puml` (replaced by pure-matplotlib `ch3_experiment_workflow.png`).
- **Preserved untouched:** All experiment/training/HPO/evaluation/reward code (`src/train.py`, `src/hpo.py`, `src/rewards/*`, `src/environments/*`, `src/evaluation/*`), all `configs/*`, `tests/*`, `papers/*`, `experiments/pilot/*`, `results/processed/pilot/*`, `docs/EXPERIMENT.md`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/DRAFT_REPORT_NOW.pdf`, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-03, WIB +07:00)
- **Manuscript export & QA:** `.venv/bin/python -m src.utils.export_draft --pdf` exited `0`, building `docs/DRAFT_REPORT.docx` (`908,840` bytes) and `75`-page A4 `docs/DRAFT_REPORT.pdf` (`1,047,876` bytes); automated checks confirmed `0` em dashes, `0` ` -- `, `0` `dimana`, `0` `empiris`/`diskonto`/`*Sumber:` in Chapter III, `25`/`25` table and `3`/`3` figure list parity, `0` stray formatting asterisks/`_{`, and `0` `<w:shd>` table shading tags.
- **Visual PDF check:** Rendered Chapter III pages in `/tmp/ch3_rev_qa`, caught and fixed nested `***` caption tokens and `Tabel 17` header wrapping, re-verified `page-50.png`, and removed `/tmp/ch3_rev_qa`.
- **Environment & regression suite (`task-185`):** `.venv/bin/pip check` (`No broken requirements found.`) and `.venv/bin/pytest -v` (`48 passed in 64.67s`) passed at `2026-12-03 13:18:28 +0700`.

### 4. Decisions made vs still open
- **Implemented:** Full Chapter III readability revision and `§1.4` seed-`200` caveat per Axel's revision instructions and Chapter III Revision Brief (no git commit or push performed).
- **Still open:** Chapter III defense (`2026-12-04`), Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs), and Phase 6 Stages 6.4-6.5 (Chapters IV-V, `LAMPIRAN`, TOC refresh, and advisor sign-off on title/subbab naming/`[VERIFY]` bibliography fields).

### 5. Risks and limitations
- Cloned front matter keeps placeholder TOC/List-of-Figures/Table lines until final Microsoft Word / LibreOffice field refresh in Stage 6.5 after Chapters IV-V complete.

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` (Chapters I-III) for the `2026-12-04` Chapter III defense, then commit/tag Stage 5.1 on `main` and launch Phase 5 HPO and main experiments.

### 7. Axel approval status
- Executed under Axel's explicit Chapter III revision request and Revision Brief (`2026-12-03`; no git commit or push performed).

---

## 2026-12-02 13:26 +07:00: Priority A #1-#4 + Priority B #6 reconciliation (`DRAFT_REPORT`, `EXPERIMENT`, and `analysis.py` bootstrap contrast/DiD CIs)

### 1. What changed
- **Kept `offroad_terminal = False` and reconciled documentation (`docs/DRAFT_REPORT.md` `§§2.2.9`, `2.2.10`, `3.10`; `docs/EXPERIMENT.md` `§7.2`):** Clarified that leaving the road zeroes `on_road_reward` without ending episodes (`offroad_terminal = False`), `DiscreteMetaAction` clamps target lanes inside the road, and `offroad_rate` represents terminal non-collision exits (`0,0` under `offroad_terminal = False`) while per-episode `on_road_final` is recorded separately.
- **Added Priority A #2, #3, #4, and Priority B #6 clarifications (`docs/DRAFT_REPORT.md` `§§2.2.7`, `2.2.10`, `3.7`, `3.8`, `3.10`; `docs/EXPERIMENT.md` `§8.1`):**
  - Qualified Ng et al. (1999) policy-invariance theory in `§2.2.7` and `§3.7` for `(5, 5)` partial observability, reinforcing empirical evaluation on unshaped `r_env`.
  - Documented Optuna single-seed (`200`) compute motivation and potential trajectory bias in `§3.8`, plus explicit reminder that `option_a_raw_return` is supplemented by independent safety rates (`collision_rate`, `offroad_rate`, `success_rate`).
  - Updated `§2.2.10`, `§3.10`, and `EXPERIMENT.md §8.1` to evaluate main effects (`Original` vs `PBRS`, `Fixed` vs `Optuna`), `Reward X HPO` DiD interaction, and DQN vs PPO moderation via **direct 95% bootstrap CIs on the contrast and DiD differences** (flagging CIs spanning zero as inconclusive), rather than checking individual-CI overlap.
- **Minimal additive code outside `docs/` (`src/evaluation/analysis.py`, `src/evaluation/__init__.py`, `tests/test_reproducibility.py`):** Added `bootstrap_contrast_ci()` and `bootstrap_did_ci()` post-analysis helpers and 1 unit test (`test_bootstrap_contrast_and_did_ci_calculations`); zero changes to training, HPO, PBRS wrapper, environment configs, or evaluator.

### 2. Files created and modified
- **Modified (`src/` & `tests/`):** `src/evaluation/analysis.py`, `src/evaluation/__init__.py`, `tests/test_reproducibility.py`.
- **Modified (`docs/`):** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/EXPERIMENT.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** `configs/*`, `src/train.py`, `src/hpo.py`, `src/rewards/*`, `src/environments/*`, `src/evaluation/evaluator.py`, `src/utils/logging_schema.py`, `papers/*`, `experiments/pilot/*`, `results/processed/pilot/*`, `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-02, WIB +07:00)
- **Manuscript export & QA:** `.venv/bin/python -m src.utils.export_draft --pdf` exited `0`, producing `72` A4 pages (`595.304 x 841.89 pts`, `945,109` bytes) with `0` em dashes, `0` ` -- `, and `0` `dimana`.
- **Full regression suite:** `.venv/bin/pytest -v` passed **`48 passed in 74.11s`** (including new `test_bootstrap_contrast_and_did_ci_calculations`).

### 4. Decisions made vs still open
- **Approved and implemented:** `offroad_terminal = False` retained; Priority A #1-#4 and Priority B #6 synced across manuscript, `EXPERIMENT.md`, and `analysis.py`.
- **Still open:** Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs), Phase 6 Chapters IV-V, `LAMPIRAN`, and `2026-12-04` Chapter III defense.

### 5. Risks and limitations
- Cloned front matter keeps placeholder TOC/List-of-Figures/Table lines until final Microsoft Word / LibreOffice field refresh in Stage 6.5 after Chapters IV-V complete.

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` for the `2026-12-04` Chapter III defense, then commit/tag Stage 5.1 on `main` before launching Phase 5 runs.

### 7. Axel approval status
- Executed under Axel's explicit approval of Priority A #1-#4 and Priority B #6 (`2026-12-02`).

---

## 2026-12-02 13:17 +07:00: Defense-prep audit & targeted manuscript clarifications (`§§2.2.8`, `3.7`, `3.8`), plus `offroad_terminal` & Pilot episode audit

### 1. What changed
- **Manuscript clarifications (`docs/DRAFT_REPORT.{md,docx,pdf}` per Axel's approval, following `docs/AUTHOR_WRITING_STYLE.md` & `$antislop-copywriting`):**
  - **`§2.2.8` & `§3.8`:** Explained in plain Indonesian how `TPESampler` separates good vs worse trials to propose candidates after `10` random startup trials, and why `MedianPruner` waits `40%` (`10.000` steps) before pruning so slower-starting candidates (e.g., DQN filling `learning_starts` and decaying *epsilon*) are not cut prematurely.
  - **`§3.7`:** Added explanation of `HighwayEnv`'s short-horizon decision tension (passive `SLOWER` yields steady safe reward while overtaking involves temporary lane/speed risk before open road) and explicitly detailed the `(5, 5)` matrix layout (row 0 = ego, rows 1–4 = 4 closest non-behind cars; `presence, x, y, vx, vy`).
  - **`§3.8`:** Framed `dqn_fixed` (`DQN T3`) and `ppo_fixed` (`PPO T2`) explicitly as calibrated working baselines from a bounded pilot search rather than globally optimal settings.
- **Verified external review & `offroad_terminal` mechanics (no code/config modified pending Axel's decision):**
  - Verified in `highway-env 1.12.1` (`HighwayEnv._is_terminated`, `ControlledVehicle.act`) that `offroad_terminal = False` in `highway-fast-v0` and `highway-v0`, and `DiscreteMetaAction` clamps `target_lane_index` to `[0, lanes_count - 1]`. Across all `39` pilot `train_episodes.csv` (`38,511` episodes) and `39` `eval_episodes.csv` (`1,390` episodes), `non_crash_offroad = 0` (`on_road_final == False` occurred `3` times in training, all with `crashed == True`).
  - Confirmed 3 remaining open Priority A manuscript/code reconciliation items awaiting Axel's decision: (1) reconciling `§2.2.9` off-road termination wording and `offroad_rate` definition with `offroad_terminal = False` vs switching to `True`; (2) qualifying PBRS policy-invariance claims in `§2.2.7` for `(5, 5)` partial observability; (3) documenting the Optuna single-training-seed (`200`) limitation in `§3.8`; (4) computing bootstrap 95% CIs on actual contrasts & DiD (`Δ_Fixed`, `Δ_Optuna`, `Δ_Interaction`) in `src/evaluation/analysis.py` & `§3.10` rather than relying on individual CI overlap.

### 2. Files created and modified
- **Modified:** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** `configs/*`, `src/*`, `tests/*`, `papers/*`, `experiments/pilot/*`, `results/processed/pilot/*`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-02, WIB +07:00)
- **Manuscript export & text QA:** `.venv/bin/python -m src.utils.export_draft --pdf` exited `0`, generating `70` A4 pages (`595.304 x 841.89 pts`, `937,445` bytes); verified `0` em dashes (`—`), `0` ` -- `, and `0` `dimana` in `docs/DRAFT_REPORT.md`.
- **Source & pilot log audit:** Inspected `HighwayEnv._is_terminated`, `HighwayEnv._rewards`, `DiscreteMetaAction.act`, `ControlledVehicle.act`, `src/utils/logging_schema.py`, and `src/evaluation/analysis.py`; scanned all `39` pilot train/eval CSVs (`38,511` + `1,390` episodes, `non_crash_offroad = 0`).

### 4. Decisions made vs still open
- **Implemented:** Approved `DRAFT_REPORT.md` clarity additions (`§2.2.8`, `§3.7`, `§3.8`).
- **Still open awaiting Axel:** Decision on `offroad_terminal = False` reconciliation vs changing to `True`, plus approval to add Priority A #2 (partial-obs invariance caveat), #3 (Optuna seed-200 limitation), #4 (`bootstrap_contrast_ci` in `analysis.py` + `§3.10`), and #6 (safety-metric reminder) before final Chapter III defense export.

### 5. Risks and limitations
- `docs/DRAFT_REPORT.md` `§2.2.9` still states off-road terminates an episode until Axel decides between keeping `offroad_terminal = False` (recommended) vs switching to `True`; `src/evaluation/analysis.py` does not yet include contrast/DiD bootstrap CI functions.

### 6. Exact next action
- Axel decides on `offroad_terminal` and approves Priority A #2–#4 + #6 updates so `DRAFT_REPORT.{md,docx,pdf}` and `analysis.py` can be finalized before `2026-12-04`.

### 7. Axel approval status
- `§2.2.8`, `§3.7`, and `§3.8` manuscript clarifications executed under Axel's explicit approval; `offroad_terminal` and Priority A #1–#4 left open for Axel's decision.

---

## 2026-12-02 11:58 +07:00: Chapter III 7-point structural polish (sequential `Tabel 1`-`14`/`Gambar 1`-`3`, per-pilot `3.4.1`-`3.4.6` with `P2` `T1`-`T3` details, relocated flowchart, `3.2`/`3.7`/`3.10` cleanup)

### 1. What changed
- **Removed `3.2.1` & `3.2.2` requirements sections (`docs/DRAFT_REPORT.md` `§1.6`, `§3.2`):** `§3.2` (`Spesifikasi Perangkat Keras dan Perangkat Lunak`) now goes straight to the primary PC hardware table (`Tabel 1`) and locked dependency inventory (`Tabel 2`).
- **Sequential document-wide numbering (`docs/DRAFT_REPORT.md` front matter & Chapter III):** Replaced `Tabel 3.1`-`3.9` and `Gambar 3.1`-`3.3` with sequential **`Tabel 1`-`14`** and **`Gambar 1`-`3`** across `DAFTAR GAMBAR`, `DAFTAR TABEL`, `DAFTAR SIMBOL`, and all prose cross-references.
- **Step-by-step Pilot `P1`-`P6` & relocated workflow flowchart (`docs/DRAFT_REPORT.md` `§§3.3`, `3.4.1`-`3.4.6`):** Replaced the single summary table (`Tabel 3.5`) with structured per-stage subsections `3.4.1 Pilot P1` through `3.4.6 Pilot P6` (what was tested, focused result table `Tabel 5`-`10`, and freezing decision), explicitly detailed every parameter tested in `DQN T1`-`T3` and `PPO T1`-`T3` (`§3.4.2`, `Tabel 6`), and placed `Gambar 1` (*Flowchart* Alur Kerja Eksperimen) directly below `3.4.6` so `Pilot P2` and all pilot gates are explained before the flowchart appears.
- **Plain clarifications in `§3.7` & metric focus in `§3.10` (`docs/DRAFT_REPORT.md`):** Replaced unclear terminology (`Kesetaraan faktor diskonto`, `galat`) with accessible explanations of gamma alignment, bounded shaping scale (`alpha = 0,5`, `bias = 0,0`), 4-neighbor observation window occlusion (`4,15%`-`6,00%`, `<= 0,00043`), and `P3` calculation verification (`<= 2,84e-14` floating-point rounding difference); removed F1/precision/recall/confusion-matrix discussion from `§3.10` so it directly describes the five active RL evaluation metric groups.
- **Exporter column-width profiles (`src/utils/export_draft.py` `_build_table()`):** Added column-weight profiles for `Tabel 5`-`10` (`Kebijakan`, `Uji Coba P2`, `Kondisi P3`, `Studi P4`, `Varian & Algoritma`, `Aspek Verifikasi`) and tuned `Kondisi P3` and `Studi P4` widths after visual PDF checks.

### 2. Files created and modified
- **Modified (`src/`):** `src/utils/export_draft.py`.
- **Modified (`docs/` & `README.md`):** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/RESEARCH.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Preserved untouched:** `papers/` (`98` PDFs), `experiments/pilot/`, `results/processed/pilot/`, `configs/*`, `tests/*`, `docs/EXPERIMENT.md` (already synced in the prior `10:00` session), `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/LITERATURE.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/THESIS_GUIDE_2025.md`, historical `docs/CHANGELOG.md` entries, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-02, WIB +07:00)
- **Manuscript export & QA checks:** `.venv/bin/python -m src.utils.export_draft --pdf` exited `0`, generating a `69`-page A4 PDF (`595.304 x 841.89 pts`). DOCX XML audit verified `4` media entries (`word/media/embedded_img_{1,2,3}.png` + `image1.png`), `14` body tables after `BAB I PENDAHULUAN` with `0` `<w:shd>` shading tags, and `0` stray tokens. Markdown checks verified `[0]` occurrences of `galat`, `imbalan`, `pembungkus`, `penyangga`, `pengoptimal`, `F1`/`confusion`/`precision`/`recall`, `kebutuhan fungsional`/`non-fungsional`/`3.2.1`-`3.2.3`, old `Tabel 3.X`/`Gambar 3.X`, stray asterisks, em dashes/` -- `/conjunctive `di mana`/personal pronouns/internal Ch3 filenames, and exact `2` Chapter III canonical equations.
- **Visual PDF verification:** Rendered and inspected pages `36`, `40`-`49`, `54`-`55`, and `59`-`60`, caught and fixed mid-token wraps in `Tabel 7` (`P3_DQN_PBRS`) and `Tabel 8` (`P4_DQN_Original` / `gamma_shaping`), re-verified rendered page `46` (`v46-46.png`), and deleted `/tmp/ch3_v4_qa`.
- **Environment & regression suite:** `.venv/bin/pip check` (`No broken requirements found.`) and full `.venv/bin/pytest -v` (`47 passed in 102.18s`) passed after all code edits.

### 4. Decisions made vs still open
- **Implemented per Axel's 7-point Chapter III revision request (2026-12-02):** All 7 structural/editorial revisions completed and verified across manuscript, exporter, and supporting docs (`no git commit` or `git push` run).
- **Still open:** Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs), Phase 6 Chapters IV-V and `LAMPIRAN`, sidang visual replay helper, and advisor review on `2026-12-04`.

### 5. Risks and limitations
- Cloned front matter keeps placeholder TOC/List-of-Figures/Table lines until final Microsoft Word / LibreOffice field refresh in Stage 6.5 after Chapters IV-V complete.

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` (`BAB III` and front matter) for the `2026-12-04` Chapter III defense, then commit/tag Stage 5.1 on `main` and launch Phase 5 HPO and main experiments when ready.

### 7. Axel approval status
- Executed directly under Axel's explicit 7-point revision request (no git commit or push performed).

---

## 2026-12-02 10:00 +07:00: 11-point Chapter III revision (`§§3.1-3.10`), plain tables, PlantUML flowchart, raw env capture, `P1`-`P6` table, terminology alignment, and seed/stat cleanup

### 1. What changed
- **Removed unused spare tuning seed `201` (`optuna_train = [200]`):**
  - Updated `src/utils/seeding.py` (`"optuna_train": (200,)`) and `configs/experiments/experiment_matrix.yaml` (`optuna_train: [200]`) so code, YAML config, and manuscript `Tabel 3.9` agree strictly.
- **Rebuilt Chapter III figures (`src/utils/generate_ch3_diagram.py`) and removed `Gambar 3.4`:**
  - Removed obsolete `docs/figures/ch3_factorial_seeds.png` (seed partitioning moved cleanly to `Tabel 3.9` and prose).
  - Rendered `Gambar 3.1` (`docs/figures/ch3_experiment_workflow.{puml,png}`) via local PlantUML as a strict Start-to-Finish monochrome activity flowchart with zero side Input/Output data boxes.
  - Regenerated `Gambar 3.2` (`docs/figures/ch3_highway_fast_env.png`) as a raw, unannotated `highway-fast-v0` live screenshot (`Seed 5013`, step `13`).
  - Simplified `Gambar 3.3` (`docs/figures/ch3_pbrs_architecture.png`) to focus cleanly on the `Agen RL` <-> `PBRS Wrapper` <-> `HighwayEnv` interaction loop.
- **Plain unshaded tables & heading/layout fixes (`src/utils/export_draft.py`):**
  - Removed all header `<w:shd>` background shading in `_build_table()`, leaving uniform plain black borders across all body tables.
  - Added distinct column-weight profile for `Tahap Pilot` (`[1.00, 1.72, 2.08, 1.80]`) so `speed_headway_exp` stays unbroken on one line, and adjusted two-digit subbab indent (`### 3.10`) to `left_ind=860, hanging=500`.
- **Completed 11-point manuscript & authoritative spec revision (`docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`):**
  - Enforced `AUTHOR_WRITING_STYLE.md` italicized English terminology (`*reward*`, `*wrapper*`, `*replay buffer*`, `*optimizer*`, `*advantage*`, `*shaping*`, `*pruning*`, `*wall-clock time*`, etc.) across Chapters I-III, removed all laptop/Debian hardware details from Chapter III (retaining only the primary Ubuntu RTX 3050 PC), removed both pseudocode blocks (`Pseudocode 3.1`-`3.2`), explicitly defined `P1`-`P6` and added structured two-stage pilot section `§3.4` + `Tabel 3.5` (`Patterson et al., 2024`; `Eimer et al., 2023`; `Bouthillier et al., 2021`), and replaced `Welch`, `Mann-Whitney U`, `Holm-Bonferroni`, `permutation tests`, `Hedges' g`, `Cliff's delta`, and `N = 20` statistical-power claims with literature-grounded `20`-seed rationale (`3`-`5` seed instability) and estimation-first reporting (per-seed outcomes, Mean, SD, Median, IQR, IQM, 95% bootstrap CIs, and difference-in-differences comparisons).

### 2. Files created and modified
- **Created:** `docs/figures/ch3_experiment_workflow.puml`.
- **Deleted:** `docs/figures/ch3_factorial_seeds.png`.
- **Modified (`src/` & `configs/`):** `src/utils/seeding.py`, `src/utils/generate_ch3_diagram.py`, `src/utils/export_draft.py`, `configs/experiments/experiment_matrix.yaml`.
- **Modified (`docs/` & `README.md`):** `docs/figures/ch3_experiment_workflow.png`, `docs/figures/ch3_highway_fast_env.png`, `docs/figures/ch3_pbrs_architecture.png`, `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Preserved untouched:** `papers/` (`98` PDFs), `experiments/pilot/`, `results/processed/pilot/`, `tests/`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/LITERATURE.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/THESIS_GUIDE_2025.md`, `docs/ALGORITHMS.md`, `docs/HIGHWAY_ENV.md`, `docs/HYPERPARAMETER.md`, `agents/*`, all historical `docs/CHANGELOG.md` entries, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-02, WIB +07:00)
- **Figure generation & visual inspection:** Executed `.venv/bin/python -m src.utils.generate_ch3_diagram` and inspected all 3 updated PNGs (`Gambar 3.1` PlantUML flow without side boxes, `Gambar 3.2` raw frame without annotations, `Gambar 3.3` clean 3-box loop).
- **Manuscript export & automated QA:** `.venv/bin/python -m src.utils.export_draft --pdf` exited 0 producing `65` A4 pages (`595.304 x 841.89 pts`). Verified DOCX internals (`4` media files `word/media/embedded_img_{1,2,3}.png` + `image1.png`, margins `2268` twips left / `1701` twips top-right-bottom, `9` body tables after `BAB I` with `0` `<w:shd>` tags, `1` hit `Dr. Dhanny Setiawan` / `0` `Dr. Dr.`, `0` stray tokens), verified exact `2` canonical display equations in Chapter III, `65/65` APA citation coverage (`Forbes et al., 2024a, 2024b` verified on `L198`), and `0` forbidden translations/tests/laptop/`201`/`Pseudocode`/`dimana`/pronouns/em-dashes.
- **Visual PDF page verification:** Rendered and inspected Chapter III pages (`ch3_page-35..57` prior to final weight/indent tweak; `p2-02.png`, `p6-06.png`, `p7-07.png`, `p8-08.png`, `p44-44.png`, `p45-45.png`, `p55-55.png`, `p56-56.png` post-rebuild), confirming plain black borders, unbroken `speed_headway_exp` in `Tabel 3.5` (`p45-45.png`), clean `3.10` heading tab alignment (`p56-56.png`), crisp PlantUML `Gambar 3.1`, raw `Gambar 3.2`, clean `Gambar 3.3`, and single `Dr.` on Lembar Pengesahan (`p2-02.png`), then deleted `/tmp/ch3_v3_qa`.
- **Environment & full test gate:** `.venv/bin/pip check` (`No broken requirements found.`) and `.venv/bin/pytest -v` (`47 passed in 154.33s`) passed after all code and config edits.

### 4. Decisions made vs still open
- **Executed per Axel's approved 11-point Chapter III revision (2026-12-02):** All 11 changes implemented across manuscript, figures, exporter, seed config, and specification documents; no `git commit` or `git push` run.
- **Still open:** Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs), Phase 6 Chapters IV-V, `LAMPIRAN`, sidang visual replay presentation helper, and advisor review on `2026-12-04`.

### 5. Risks and limitations
- Cloned front matter keeps placeholder TOC/List-of-Figures/Table lines until final Microsoft Word / LibreOffice field refresh in Stage 6.5 after Chapters IV-V complete.
- Note that `src/evaluation/analysis.py` still retains helper functions (`permutation_test_two_sided`, etc.) unused unless called, though `docs/EXPERIMENT.md` §8.1 and Chapter III §3.10 explicitly lock the estimation-first comparison protocol without those tests (`src/evaluation/analysis.py` left untouched per scope).

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` (Chapters I-III and Lembar Pengesahan) ahead of the `2026-12-04` Chapter III defense, then stage/commit changes and tag Stage 5.1 on `main` when ready to begin Phase 5 HPO and main experiments on the RTX 3050 home PC.

### 7. Axel approval status
- Executed directly under Axel's approved 11-point Chapter III revision request (no git commit or push performed).

---

## 2026-12-02 06:51 +07:00: Chapter III high-level revision (`§§3.1-3.9`), live `highway-fast-v0` capture, 4 figures, pseudocode blocks, and advisor title update

### 1. What changed
- **Aligned thesis format with STMIK LIKMI precedent (`THESIS_GUIDE_2025.md` and `reference/`):**
  - Inspected past STMIK LIKMI theses under the same advisor (`Jevon 2025`, `Richardo 2026`, `Andikha 2020`, `Maichel 2016`), confirming Form 4 algorithm-comparison research requires neither a GUI app nor Use Case / Class / Sequence diagrams, and uses quantitative RL metrics rather than supervised Classification / Confusion Matrix / F1 metrics. Kept training/evaluation pure headless CLI while logging a lightweight visual policy-replay presentation aid for later sidang demonstration.
  - Updated thesis advisor title in cloned front matter (`src/utils/export_draft.py`) and `docs/DRAFT_REPORT.md` to **`Dr. Dhanny Setiawan, S.T., M.T.`** without modifying immutable `docs/DRAFT_REPORT_ORIGINAL.*`.
- **Upgraded `src/utils/generate_ch3_diagram.py` and generated 4 Chapter III figures (`300 DPI`):**
  - `docs/figures/ch3_experiment_workflow.png` (`Gambar 3.1`): Replaced dense text cards with a clean ISO Input-Process-Output flowchart matching `Daftar Simbol`.
  - `docs/figures/ch3_highway_fast_env.png` (`Gambar 3.2`): Captured an actual live offscreen render from `highway-fast-v0` (`Seed 5013`, step 13 with Pilot `P3_DQN_PBRS_Candidate`: `v_ego = 25,0 m/s`, `d_front = 37,5 m`, `r_env = 0,833`, `Phi = 0,330`) annotated outside the vehicles.
  - `docs/figures/ch3_pbrs_architecture.png` (`Gambar 3.3`): Added Agent (`SB3 2.9.2`) <-> `PBRSRewardWrapper` (PBRS path vs Original/Eval bypass) <-> `HighwayEnv` + separated telemetry logging diagram.
  - `docs/figures/ch3_factorial_seeds.png` (`Gambar 3.4`): Added visual `2 X 2 X 2` factorial matrix (`E01`-`E08`) paired with disjoint seed pool partitions.
- **Upgraded `src/utils/export_draft.py` and rewrote Chapter III (`docs/DRAFT_REPORT.{md,docx,pdf}`):**
  - Added fenced pseudocode block rendering (`_build_code_block`, `8.5 pt` Courier New), `**Pseudocode ...**` caption styling, refined 3/4-column width weights, tightened `max_cy = 6_400_000`, and front-matter advisor `Dr.` replacement.
  - Updated `DAFTAR GAMBAR`, `DAFTAR TABEL`, and `DAFTAR SIMBOL`, and rewrote Chapter III into `§§3.1-3.9` using plain third-person Indonesian prose (`AUTHOR_WRITING_STYLE.md`, `antislop-copywriting`) with **zero internal filenames/paths**, **only the two canonical PBRS display equations** (explaining `speed_headway_exp` and all stats in plain prose + `Pseudocode 3.1`-`3.2`), functional/non-functional specifications (`§3.2`), and full PC/laptop hardware plus pinned `requirements-lock.txt` library inventories (`Tabel 3.1`-`3.2`).

### 2. Files created and modified
- **Created (`docs/figures/`):** `docs/figures/ch3_highway_fast_env.png`, `docs/figures/ch3_pbrs_architecture.png`, `docs/figures/ch3_factorial_seeds.png`.
- **Modified (`src/`):** `src/utils/generate_ch3_diagram.py`, `src/utils/export_draft.py`.
- **Modified (`docs/` & `README.md`):** `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/figures/ch3_experiment_workflow.png`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Preserved untouched:** `papers/` (`98` PDFs), `experiments/pilot/`, `results/processed/pilot/`, `configs/*`, `tests/*`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/LITERATURE.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/THESIS_GUIDE_2025.md`, `docs/ALGORITHMS.md`, `docs/HIGHWAY_ENV.md`, `docs/HYPERPARAMETER.md`, `agents/*`, historical `docs/CHANGELOG.md` entries, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-02, WIB +07:00)
- **Figure generation & live environment capture:** `.venv/bin/python -m src.utils.generate_ch3_diagram` exited 0 and generated all four PNGs; visually inspected all four figures via image read and resolved initial border/spacing overlaps (`ch3_pbrs_architecture.png`, `ch3_factorial_seeds.png`, `ch3_experiment_workflow.png`, `ch3_highway_fast_env.png`).
- **Manuscript export & automated QA (`QA_REBUILD_PASS bib= 65`):** `.venv/bin/python -m src.utils.export_draft --pdf` produced `65` A4 pages; verified `word/media/embedded_img_{1..4}.png` inside DOCX, `Dr. Dhanny Setiawan, S.T., M.T.` across MD/DOCX/PDF (zero `Dr. Dr.`), exact `2` canonical display equations and `0` non-canonical math tokens in Chapter III, `0` internal filenames in Chapter III, `0` stray `**`/LaTeX/Markdown tokens in PDF text, `0` em dashes/` -- `/conjunctive `dimana`/personal pronouns, and `65/65` 1-to-1 APA citations.
- **Visual PDF page verification:** Rendered and inspected Lembar Pengesahan (`front-02.png`) and all Chapter III pages (`ch3-36`..`ch3-57`), fixed initial `2.15.0+cu132` column wrap (`Tabel 3.2`) and pseudocode wraps (`Pseudocode 3.1`-`3.2`), then re-verified updated renders (`p40-40.png`, `p49-49.png`, `p52-52.png`) before deleting `/tmp/ch3_v2_qa`.
- **Environment & regression test gate:** `.venv/bin/pip check` and full `.venv/bin/pytest -v` executed cleanly after final edits (`No broken requirements found` and all `47` tests passing).

### 4. Decisions made vs still open
- **Confirmed by Axel (2026-12-02):** Stay pure Form 4 experimental CLI design (no Use Case / GUI in Bab III; build lightweight visual replay presentation helper later for sidang), include clean `Gambar 3.1`-`3.4` using real live `highway-fast-v0` capture, use Option A short pseudocode blocks without extra math formulas or Python filenames in Bab III, add `Gambaran Umum` + full software/hardware specs, and update advisor title to `Dr. Dhanny Setiawan, S.T., M.T.`.
- **Still open:** Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs), Phase 6 Chapters IV-V, `LAMPIRAN` source code listings, final sidang replay presentation script/tool, and advisor review on `2026-12-04`.

### 5. Risks and limitations
- Cloned front matter still preserves placeholder TOC/List-of-Figures/Table lines until final Microsoft Word / LibreOffice field refresh in Stage 6.5 after Chapters IV-V complete.
- Pseudocode listings intentionally simplify validation/error-handling boilerplate for Chapter III readability; full implementation source code will appear in `LAMPIRAN`.

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` (Lembar Pengesahan and Chapters I-III) ahead of the `2026-12-04` Chapter III defense, then commit/tag Stage 5.1 on `main` and launch Phase 5 HPO and main runs on the RTX 3050 home PC when ready.

### 7. Axel approval status
- Executed directly under Axel's explicit 5-point approval on 2026-12-02 (no git commit or push performed).

---

## 2026-12-01 22:56 +07:00: Option B scope lock (`N = 20`, `40`-trial Optuna), Chapter III draft (`docs/DRAFT_REPORT.{md,docx,pdf}`), workflow diagram, and laptop verification

### 1. What changed
- **Updated Phase 5 scope to Axel-approved Option B (`highway-fast-v0`):**
  - Expanded independent held-out test seeds from `N = 10` to **`N = 20`** (`{1000..1019}`, `160` main runs across `4` sequential 5-seed batches) while keeping `T_train = 100,000`, `eval_freq = 10,000`, `checkpoint_freq = 25,000`, `K_eval = 20/30`, `tau_R = 20.0`, and `tau_c = 0.10`.
  - Expanded each Optuna HPO study (`E03`, `E04`, `E07`, `E08`) from `20` to **`40` trials** (`40 x 25,000` steps, `pruner_n_startup_trials = 10` matching TPE startup trials, `warmup = 40%`, `K_val = 20` on `{300..319}`, unshaped `option_a_raw_return`, PBRS frozen outside HPO).
  - Updated `src/utils/seeding.py`, `src/utils/config.py`, `src/hpo.py`, `configs/environments/*.yaml`, `configs/experiments/experiment_matrix.yaml`, `configs/main/*.yaml` (`12` files), `tests/test_hpo.py`, `tests/test_reproducibility.py`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `README.md`, and `docs/MILESTONES.md`.
- **Generated Chapter III workflow diagram & upgraded exporter:**
  - Created `src/utils/generate_ch3_diagram.py` and rendered `docs/figures/ch3_experiment_workflow.png` (`300 DPI`).
  - Extended `src/utils/export_draft.py` to embed PNG figures (`Gambar 3.1`), center figure captions/sources, and size 4/5-column tables without mid-word identifier breaks.
- **Revised Chapters I-II and drafted Chapter III (`docs/DRAFT_REPORT.{md,docx,pdf}`):**
  - Updated `DAFTAR GAMBAR`, `DAFTAR TABEL`, `§1.4`, `§1.6`, and `§2.2.9` to lock `highway-fast-v0` and remove `[TBD]` across Bab I-III.
  - Authored complete `BAB III PERANCANGAN PERANGKAT LUNAK` (`§§3.1-3.8`, `Gambar 3.1`, `Tabel 3.1`-`3.7`) in plain third-person formal Indonesian aligned with `AUTHOR_WRITING_STYLE.md`, `THESIS_GUIDE_2025.md`, `EXPERIMENT.md`, and `antislop-copywriting`, then rebuilt `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` (`60` A4 pages).

### 2. Files created and modified
- **Created:** `src/utils/generate_ch3_diagram.py`, `docs/figures/ch3_experiment_workflow.png`.
- **Modified (`src/` & `tests/`):** `src/utils/seeding.py`, `src/utils/config.py`, `src/hpo.py`, `src/utils/export_draft.py`, `tests/test_hpo.py`, `tests/test_reproducibility.py`.
- **Modified (`configs/`):** `configs/environments/highway_fast_v0.yaml`, `configs/environments/highway_v0.yaml`, `configs/experiments/experiment_matrix.yaml`, `configs/main/e01_dqn_orig_fixed.yaml` through `configs/main/e08_ppo_pbrs_optuna.yaml`, `configs/main/hpo_e03_dqn_orig.yaml`, `configs/main/hpo_e04_dqn_pbrs.yaml`, `configs/main/hpo_e07_ppo_orig.yaml`, `configs/main/hpo_e08_ppo_pbrs.yaml`.
- **Modified (`docs/` & `README.md`):** `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, `README.md`.
- **Preserved untouched:** `papers/` (`98` PDFs), `experiments/pilot/`, `results/processed/pilot/`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/LITERATURE.md`, `docs/AUTHOR_WRITING_STYLE.md`, `docs/THESIS_GUIDE_2025.md`, `docs/ALGORITHMS.md`, `docs/HIGHWAY_ENV.md`, `docs/HYPERPARAMETER.md`, `agents/*`, historical `docs/CHANGELOG.md` entries, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed (2026-12-01, WIB +07:00)
- **Dependency, env, and test suite (`task-149`):** `.venv/bin/pip check` (`No broken requirements found`), `.venv/bin/python -m src.environments.verify` (`[PASS]` both variants, `24` shared / `5` differing keys), and `.venv/bin/pytest -v` (`47 passed in 81.50s` across all 5 test modules on Debian 13 laptop).
- **Option B config, dry-run, and laptop pilot read-back:** `load_experiment_matrix()` (`N=20`, `hpo_n_trials=40`, `startup=10`), `4` fixed `load_experiment_config()` + `E01`/`E05` `--dry-run`, `4` Optuna YAML checks, `4` `load_hpo_config()` checks, and full read-back of all `56` JSON/CSV files under `results/processed/pilot/`.
- **Manuscript build & visual/QA checks:** `.venv/bin/python -m src.utils.export_draft --input docs/DRAFT_REPORT.md --template docs/DRAFT_REPORT_ORIGINAL.docx --docx docs/DRAFT_REPORT.docx --pdf` -> `60` A4 pages; `MANUSCRIPT_QA_PASS` (`0` `[TBD]` in Bab I-III, `0` em dashes, `0` ` -- `, `0` `dimana`, `0` personal pronouns, `0` raw `\`, `**`, or `$` in DOCX XML, `word/media/embedded_img_1.png` packed, `65/65` 1-to-1 APA citations); visually inspected rendered `ch3_experiment_workflow.png` and Chapter III PDF pages (`36, 37, 38, 39, 40, 41, 43, 45, 46, 47, 49, 51`).

### 4. Decisions made vs still open
- **Made and locked (2026-12-01):** Option B protocol on `highway-fast-v0` (`T_train = 100,000`, `N = 20` `{1000..1019}` in 4 batches, `HPO = 40 x 25,000` with `n_startup_trials = 10`, simplified distribution-free statistics), Stage 4.6 second-machine laptop read-back completed `[x]`, and Stage 6.3 Chapter III draft completed `[x]`.
- **Still open:** Advisor confirmation on final thesis title, Bab III/IV subbab naming (`THESIS_GUIDE_2025.md`), and remaining `[VERIFY]` bibliographic fields in `docs/LITERATURE.md`; Phase 5 Stage 5.1 commit/tag and execution (`4` HPO studies + `160` main runs); Phase 6 Chapters IV-V and final front matter. (Note: `T_train = 100,000` was retained over `200,000` for `~42.4-45.0 h` feasibility vs `~76.6-81.0 h`; Axel may adjust `T_train` prior to Stage 5.1 commit/tag if desired.)

### 5. Risks and limitations
- Option B retains `highway-fast-v0` (`5 Hz`, `3` lanes, `20` vehicles, `30 s`), keeping claims bounded away from `highway-v0` and real-world driving; `80` DQN main runs x `4` checkpoints project `~3.52-14.08 GB` local `replay_buffer.pkl` storage on PC (`**/replay_buffer.pkl` stays excluded from Git).
- `build_docx()` preserves `docs/DRAFT_REPORT_ORIGINAL.docx` front matter up to `BAB I` untouched, so final Word TOC/Daftar Tabel/Daftar Gambar fields must be updated before final submission.

### 6. Exact next action
- Review `docs/DRAFT_REPORT.pdf` (Chapters I-III) ahead of the `2026-12-04` Chapter III defense, then commit/tag Stage 5.1 on `main` and launch Phase 5 HPO study pairs (`E03 || E04` and `E07 || E08`) on the RTX 3050 PC.

### 7. Axel approval status
- Executed under Axel's 2026-12-01 instructions approving Option B (`highway-fast-v0`, `N = 20`, `40`-trial HPO), doc sync, and Chapter III drafting into `docs/DRAFT_REPORT.{md,docx,pdf}` (Phase 5 runs remain unlaunched).

---

## 2026-12-01 21:40 +07:00: Methodology review, 1-to-1 `RO1`-`RO4` alignment, §8.1 statistical simplification, and replay-buffer `.gitignore` confirmation

### 1. What changed
- **Aligned `RESEARCH.md` §§4.3 & 4.5 (`RO1`-`RO4`):** Replaced the six earlier objectives (`RO1`-`RO6`) with four objectives (`RO1`-`RO4`) mapped 1-to-1 against sub-questions `RQ1`-`RQ4` while keeping overarching `RQ0` (`§4.1`) distinct, matching `docs/DRAFT_REPORT.md` §§1.2-1.3.
- **Simplified `EXPERIMENT.md` §8.1 (and synced `RESEARCH.md`, `DRAFT_REPORT.md`, `MILESTONES.md`):** Removed the secondary parametric 3-way ANOVA, Aligned Rank Transform (ART) ANOVA, Shapiro-Wilk, and Levene tier per Axel's explicit simplification decision; retained the distribution-free workflow implemented in `src/evaluation/analysis.py` (per-seed reporting, IQM/median/IQR/mean/SD, 10,000-resample bootstrap 95% CIs, two-sided permutation tests + Welch/Mann-Whitney checks, Holm-Bonferroni correction, Hedges' $g$, Cliff's $\delta$, and explicit difference-in-differences `Reward x HPO` contrasts).
- **Rebuilt Chapter I-II manuscript outputs:** Regenerated `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` after updating §2.2.10 (`src/utils/export_draft.py --pdf`).
- **Confirmed `.gitignore` replay-buffer policy:** Verified `**/replay_buffer.pkl` is excluded in `.gitignore` lines 25-26 and marked the open `MILESTONES.md` decision `[x]`.
- **Recorded schedule update:** Noted that `2026-12-04` applies to Chapter III methodology submission/defense only, with final thesis execution and defense extending toward ~March 2027 (keeping Phase 5 paused while Axel evaluates optional compute scope revisions).

### 2. Files created and modified
- **Modified:** `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/DRAFT_REPORT.md`, `docs/DRAFT_REPORT.docx`, `docs/DRAFT_REPORT.pdf`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`.
- **Preserved untouched:** `src/`, `configs/`, `tests/`, `papers/` (`98` PDFs), `experiments/`, `results/`, `docs/DRAFT_REPORT_ORIGINAL.*`, `docs/LITERATURE.md`, historical `docs/CHANGELOG.md` entries, and `docs/MILESTONES.md` lines 10-17.

### 3. Evidence and verification performed
- `.venv/bin/python -m src.utils.export_draft --pdf`: exit `0`, regenerated `/home/axel/Development/Thesis/docs/DRAFT_REPORT.docx` and `/home/axel/Development/Thesis/docs/DRAFT_REPORT.pdf`.
- Inspected `.gitignore` lines 25-26 (`**/replay_buffer.pkl` present) and `src/evaluation/analysis.py` (confirming implemented Tier 1 functions match simplified `EXPERIMENT.md` §8.1).

### 4. Decisions made vs still open
- **Made and approved by Axel (2026-12-01):** `RO1`-`RO4` 1-to-1 parity with `RQ1`-`RQ4` (`RQ0` retained separate), simplified distribution-free §8.1 inference plan without ART ANOVA/Shapiro-Wilk/Levene, and `**/replay_buffer.pkl` Git exclusion.
- **Still open:** Whether to revise Phase 5 compute scope (e.g., increasing seeds/Optuna trials/timesteps on `highway-fast-v0`, or recalibrating and switching to `highway-v0` in daily batches over the multi-month window toward ~March 2027) prior to Stage 5.1 commit/tag; physical laptop `git pull` read-back check (`Stage 4.6`); and advisor confirmations on final title / Bab III-IV headings / `[VERIFY]` bibliographic fields.

### 5. Risks and limitations
- Omitting 3-way factorial/ART ANOVA relies on explicit difference-in-differences contrasts (`(E04-E03)-(E02-E01)` and `(E08-E07)-(E06-E05)`) plus cross-algorithm contrast comparisons for `H3` and `H4`, keeping every reported test aligned with what is implemented and orally defensible.

### 6. Exact next action
- Continue methodology Q&A with Axel and confirm final Phase 5 compute scope (`highway-fast-v0` vs `highway-v0` / `N` / `HPO` trials) before Stage 5.1 commit/tag and Phase 5 execution.

### 7. Axel approval status
- Approved explicitly by Axel on 2026-12-01 (`RO1`-`RO4` parity in `RESEARCH.md`, §8.1 simplification, and `.gitignore` replay-buffer exclusion; Phase 5 launch intentionally held).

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
