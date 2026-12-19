# Research Milestones and Execution Tracker

**Project:** PBRS effects on DQN and PPO in a highway-driving RL environment  
**Researcher:** Axel  
**Current project schedule:** UAS submitted `4 December 2026`; online Chapter III methodology defense `8 December 2026`; main experiments planned in batches after final-term examinations; final thesis defense targeted around March 2027 (as stated by researcher).  
**Document status:** Pass 1 (`[x]`, `2026-12-06`), Pass 2 (`[x]`, `2026-12-06`; Axel approved `M2-01` to `M2-07`), Pass 3 (`[x]`, `2026-12-06`; `23/23` audited, `T3-01` to `T3-10` resolved, `53/53` pytest re-verified live `2026-12-07`), Pass 5 (`[x]`, `2026-12-07` revised; Canva 14-slide outline, 4 corrected titles, backup slides, `20` core Q&As, and copy-paste **Canva AI Prompt** in `docs/PRESENTATION_OUTLINE.md`), Pass 6 (`[x]`, `2026-12-07` revised; 3-track offline HTML trainer in `docs/thesis_defense_trainer.html` with 5-part learning rhythm, 14-slide Presentation Mode + `84` interruptions, Online Quick-Reference Mode, `27`-category `54`-question Bank, Mock Defense 90s timer, `24` flashcards, `15`-MCQ quiz, verified via contrast-check, `html_preview`, and headless Chrome CDP `CDP_ALL_12_CHECKS_PASS`), and interim Pass 1-3 manuscript sync (`[x]`, `2026-12-07`; `docs/DRAFT_REPORT.{md,docx,pdf}` synced cleanly while preserving `docs/UAS_Edgi Axel_2023130007.docx`) are complete. Pass 4 pilot reassessment (`[-]`, `2026-12-07`) remains `4/6` done at `[!] Pass 4 rerun-plan approval gate` (`pilot_v2/` reruns deferred to primary Ubuntu desktop PC ahead of Phase 5 Stage 5.1; final `DRAFT_REPORT` Pass 4 tables and Pass 6 `pilot_v2/` numeric refresh queued afterward). Immutable `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.*`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `src/`, `configs/`, `tests/`, `experiments/`, `results/`, and `papers/` remain untouched.

---

**IMPORTANT:** do not delete this section, this is my template prompt.

```
Read [BEHAVIOR.md](agents/BEHAVIOR.md) and [PERSONA.md](agents/PERSONA.md) , answer use that personality.

$caveman $ultracave $antislop $antislop-copywriting - antislop during implementation, use antislop copywriting to write your output in documents.
Read docs/ and necessary documents. Before finishing, update and sync every necessary documents. Update [CHANGELOG.md](docs/CHANGELOG.md) and [MILESTONES.md](docs/MILESTONES.md) to appends the date, time, what has been done, hasn't been done, and expected next phase. Document every single run here.
```

## How to use this document

This is the living execution tracker, not a substitute for the detailed research and experiment specifications.

- Mark a task `[x]` only when evidence exists.
- Use `[ ]` for not started and `[-]` for in progress or blocked.
- Add a short evidence pointer beside completed tasks.
- Record important decisions and changes in `docs/CHANGELOG.md`.
- Keep the authoritative detail in `RESEARCH.md`, `LITERATURE.md`, or `EXPERIMENT.md`; do not copy entire sections here.
- At the end of each phase, review earlier phases. If new evidence changes an earlier decision, reopen the affected task, update the relevant specification, and record why.
- A phase is complete only when its exit criteria are met and Axel approves the gate.
- The sequence is a working order, not a prohibition on parallel preparation. Do not start dependent main experiments before their prerequisites are frozen.

## Status legend

- `[ ]` Not started
- `[-]` In progress / blocked
- `[x]` Completed with evidence
- `[!]` Requires decision or researcher approval
- `[N/A]` Explicitly not applicable, with reason recorded

## Project-wide rules

- Axel is the researcher and final decision-maker.
- Agents may recommend and implement approved decisions but may not silently alter methodology.
- Pilot results inform feasibility and protocol selection; they are not automatically main-experiment evidence.
- Preserve historical code/results separately from the active experiment pipeline.
- Keep original reward, shaping reward, and shaped training reward distinguishable.
- Final evaluation uses the original, unshaped environment reward.
- All main configurations must use the same selected environment and a documented, fair training/evaluation budget.
- Maintain portable project files across Linux machines. Do not transfer virtual environments or caches.
- Record every material handoff in `docs/CHANGELOG.md`.

---

# Phase 0 — Repository and literature preparation

**Objective:** Establish a clean, portable repository and a trustworthy paper corpus without losing useful historical evidence.

### Stage 0.1 — Repository audit and preservation

- [x] Inspect current Git status, branches, remotes, commit history, and tracked/untracked files. (Verified `main`, `origin` remote URL `git@github.com-personal:edgiaxel/Thesis.git`, initial empty history -> root signed commit `439bad39a3b06b0c6200e9021dca3a18410b6694`.)
- [x] Confirm which repository is the clean active repository and which previous repository is historical. (Checked parent directory `/home/axel/Development/`; `/home/axel/Development/Thesis` is the active repository and no separate old thesis folder exists locally.)
- [x] Create or verify a backup/tag of the previous working tree before destructive changes. (Created signed commit `439bad39a3b06b0c6200e9021dca3a18410b6694` and annotated tag `backup/pre-phase0-cleanup`.)
- [x] Inventory existing source documents in `docs/`. (All 11 `docs/*.md` files inspected and mapped in `RESEARCH.md` §13.)
- [x] Identify historical experiment code, logs, checkpoints, figures, and reports. (Confirmed none exist in workspace outside `docs/DRAFT_REPORT_ORIGINAL.md` and `papers/`.)
- [x] Separate obsolete implementation from potentially useful historical evidence. (Authority hierarchy recorded in `RESEARCH.md` §13 and `README.md`.)
- [-] Do not delete old results until their contents and retention decision are recorded. (No historical results removed; `DRAFT_REPORT_ORIGINAL.md` preserved byte-for-byte.) (Reopened 2026-12-06 Pass 1: `docs/DRAFT_REPORT_ORIGINAL.{md,docx,pdf}` deleted in working tree since commit `84e520d`, recoverable from Git.)
- [x] Confirm the active repository can be cloned/pulled on both the PC and laptop. (Verified on PC `92b2844` push to `origin/main` and laptop pull on `Debian GNU/Linux 13 (trixie)`, matching `main...origin/main`.)
- [x] Verify Git line-ending and filename portability. (Added `.gitattributes` and `.gitignore`; verified `.venv/` ignored via `git check-ignore`; enforced ASCII filenames in `papers/`.)
- [x] Check large files and decide whether Git LFS is necessary. (Audited `papers/` ~124 MB; largest PDF ~14.98 MB `Huang_2024_OpenRLBenchmark.pdf`, below 50/100 MB limits; Git LFS unnecessary for Phase 0 and deferred until Phase 3/4 checkpoints.)
- [x] Create the agreed folder structure only where needed. (Verified no empty `src/`, `configs/`, `experiments/`, `results/`, or `reports/` directories created prematurely.)

**Exit evidence:** Signed baseline commit `439bad39`, tag `backup/pre-phase0-cleanup`, verified `.gitignore`/`.gitattributes`, and authority tree in `README.md`; second-machine clone/pull (`[-]`) remains open pending remote push by Axel.

### Stage 0.2 — Paper inventory and deduplication

- [x] Enumerate every PDF in `papers/`. (103 original PDFs enumerated in `docs/LITERATURE.md` §1.3.)
- [x] Record file size and SHA-256 hash. (Full 64-char SHA-256 digests and exact byte sizes recorded for all 103 entries.)
- [x] Detect exact duplicates by hash. (Removed 1 byte-identical duplicate: `Implementation Matters in Deep Policy Gradients.pdf` matched `Henderson_2018_DeepRLThatMatters.pdf`.)
- [x] Detect likely duplicates with different filenames by comparing title, authors, year, DOI, and content. (Removed 4 Ghostscript re-encoded duplicates matching retained originals in text, pages, and DOI/arXiv identity.)
- [x] Inspect suspicious pairs manually before removing anything. (Verified `pdftotext`, `pdfinfo`, and identity on every deleted duplicate; documented in `docs/LITERATURE.md` §1.2.)
- [x] Identify malformed, unreadable, incomplete, or unrelated papers. (Flagged `Ng_1999` missing ToUnicode CMap after visual read of all 10 rendered pages; isolated `Sutton_1998` 10-page Index excerpt in §2.2; labeled 15 unrelated domain PDFs as `Peripheral`.)
- [x] Verify bibliographic metadata from the paper itself or a reliable publication record. (Verified from PDF page headers/extracts; unprinted volume/page/DOI values tagged `[VERIFY]`.)
- [-] Rename verified papers using `Author_Year_ShortTitle.pdf`. (All 98 retained PDFs renamed cleanly.) (Reopened 2026-12-06 Pass 1: `4` untracked PDFs present in `papers/` outside `LITERATURE.md` 98-PDF mapping.)
- [-] Use portable filenames (avoid Windows-invalid characters and control characters). (Verified zero spaces, colons, newlines, or non-ASCII characters across all 98 PDFs.) (Reopened 2026-12-06 Pass 1: `4` untracked PDFs in `papers/` contain spaces and colons.)
- [x] Preserve a mapping from old filename to new filename. (Full 103-row mapping recorded in `docs/LITERATURE.md` §1.3.)
- [x] Record removed duplicates and their retained canonical file. (Recorded in `docs/LITERATURE.md` §§1.1-1.3.)
- [x] Do not remove relevant but weakly related papers without recording the reason. (Retained 15 peripheral papers pending Axel's pruning approval.)

**Exit evidence:** Clean `papers/` directory (`98` verified PDFs) and complete 103-row inventory in [`LITERATURE.md`](LITERATURE.md).

### Stage 0.3 — Bibliography records

- [x] Create one consolidated bibliography in `docs/LITERATURE.md`. (All records consolidated in `docs/LITERATURE.md` §2.)
- [x] Record every retained paper using APA 7th edition reference formatting. (97 full records in §2.1 sorted A-Z; incomplete `Sutton_1998` in §2.2; missing `Engstrom et al., 2020` in §2.3; software refs in §2.4.)
- [x] Include DOI or stable publisher URL when available. (Verified DOIs/arXiv URLs included; missing metadata tagged `[VERIFY]`.)
- [x] Include abstract or a clearly labeled concise abstract summary. (Included in every §2.1 record.)
- [x] Record objective, method, findings, limitations, and relevance. (Recorded for all 97 §2.1 entries, distinguishing author-stated vs observed limitations.)
- [x] Mark uncertain metadata rather than guessing. (`[VERIFY]` markers applied explicitly where publisher pagination/DOIs were absent from PDFs.)
- [x] Use APA author-date in-text citations in all synthesis prose. (Enforced across `docs/LITERATURE.md` §§3-5 with zero `P01`-style internal IDs.)
- [x] Check that every in-text citation has a matching reference and vice versa. (Cross-checked against §2.1 and §2.4; missing `Engstrom et al., 2020` excluded from narrative claims.)

**Exit evidence:** Auditable APA 7th bibliography and 97 structured records in [`LITERATURE.md`](LITERATURE.md) §2, with unprinted metadata flagged `[VERIFY]`.

### Stage 0.4 — Literature extraction and synthesis

- [x] Extract foundational RL theory. (`LITERATURE.md` §3.1)
- [x] Extract deep RL theory. (`LITERATURE.md` §3.2)
- [x] Extract DQN theory, mechanics, and relevant limitations. (`LITERATURE.md` §3.3)
- [x] Extract PPO theory, mechanics, and relevant limitations. (`LITERATURE.md` §3.4)
- [x] Extract reward engineering and reward specification literature. (`LITERATURE.md` §3.5)
- [x] Extract PBRS theory, policy-invariance conditions, and applied work. (`LITERATURE.md` §3.6)
- [x] Extract autonomous-driving RL literature. (`LITERATURE.md` §§3.5, 3.7)
- [x] Extract highway simulator/environment literature. (`LITERATURE.md` §3.7)
- [x] Extract hyperparameter tuning and HPO literature. (`LITERATURE.md` §3.8)
- [x] Extract experimental design, benchmarking, evaluation, and reproducibility literature. (`LITERATURE.md` §3.9)
- [x] Distinguish theoretical papers, surveys, empirical studies, and implementation/framework papers. (Labeled per record in §1.3, §2.1, and §4 synthesis matrix.)
- [x] Record study settings and metrics when discussing empirical results. (Concrete settings, seeds, speeds, crash rates, fANOVA shares recorded in §§2.1, 3, and 4.)
- [x] Identify agreements, disagreements, methodological limitations, and evidence gaps. (Synthesized across §§3.1-3.9.)
- [x] Build a literature synthesis rather than a sequence of disconnected paper summaries. (`LITERATURE.md` §§3-4, 45-row synthesis matrix.)
- [x] Draft a candidate research-gap argument with citations. (`LITERATURE.md` §5, 6-step argument marked candidate pending approval.)
- [x] Verify that each claimed gap is genuinely supported by the reviewed corpus. (Anchored directly in verified §2 records.)

**Exit evidence:** Thematic synthesis (§3), 45-study synthesis matrix (§4), and candidate 6-step research-gap argument (§5) in [`LITERATURE.md`](LITERATURE.md).

### Phase 0.5 — Existing document reconciliation

- [x] Inspect `ALGORITHMS.md`. (Read lines 1-964; mapped as reference in `RESEARCH.md` §13.)
- [x] Inspect `AUTHOR_WRITING_STYLE.md`. (Read lines 1-345; preserved as writing authority.)
- [x] Inspect `DRAFT_REPORT_ORIGINAL.md`. (Read lines 1-226; documented scope/APA discrepancies in `RESEARCH.md` §13.)
- [x] Inspect `HIGHWAY_ENV.md`. (Read lines 1-1012; reconciled `offscreen_rendering` and `neighbour_vehicles_connected_lanes` against `highway-env 1.12.1` in `EXPERIMENT.md` §2.)
- [x] Inspect `HYPERPARAMETER.md`. (Read lines 1-147; reconciled `learning_starts=100` and `n_steps=1` against `stable-baselines3 2.9.2` in `EXPERIMENT.md` §4.)
- [x] Inspect `THESIS_GUIDE_2025.md`. (Read lines 1-347; logged institutional formatting/citation advisor items in `RESEARCH.md` §13.)
- [x] Identify which documents remain authoritative references and which are historical. (Recorded in `RESEARCH.md` §13 and `README.md`.)
- [-] Preserve the original draft; do not silently overwrite it. (Diff against `backup/pre-phase0-cleanup` verified empty.) (Reopened 2026-12-06 Pass 1: `docs/DRAFT_REPORT_ORIGINAL.{md,docx,pdf}` deleted in working tree since commit `84e520d`; recoverable from `backup/pre-phase0-cleanup`.)
- [x] Map existing content into `RESEARCH.md`, `LITERATURE.md`, and `EXPERIMENT.md` where appropriate. (Reconciled in `RESEARCH.md` §§8, 13 and `EXPERIMENT.md` §§2-4.)
- [x] Resolve conflicting values by inspecting source evidence, not by choosing whichever value appears newest. (Verified directly against installed `.venv` `highway-env 1.12.1` and `stable-baselines3 2.9.2` source code and PDF headers.)
- [x] Keep `AUTHOR_WRITING_STYLE.md` as the writing-style authority; do not create a duplicate writing guide. (Verified preserved untouched.)

- [x] **Exit gate:** Approved by Axel on 2026-11-30 (all 98 PDFs in `papers/` retained untouched pending any explicit pruning instruction, authority map accepted, and `main` queued for push to `origin`; Stage 0.1 laptop clone/pull check remains `[-]` pending laptop verification).

---

# Phase 1 — Research discovery and theoretical foundation

**Objective:** Formalize the research rationale and theoretical foundation using the cleaned literature corpus.

### Stage 1.1 — Research problem and background

- [x] Review the existing Chapter I draft. (Audited `docs/DRAFT_REPORT_ORIGINAL.md` L1-226 line by line in [`RESEARCH.md` §2.1](RESEARCH.md#21-audit-of-docsdraft_report_originalmd-chapters-i-and-ii).)
- [x] Extract the current problem statement and background. (Extracted and dispositioned in `RESEARCH.md` §2.1.)
- [x] Verify background claims against literature. (Cross-checked against verified `papers/` records in `LITERATURE.md`; corrected absent `Sutton & Barto (1998)`, A2C/Huang et al. (2022) omission, and `Ghasemi`/`Agarwal`/`Henderson`/`Kwiatkowski` metadata.)
- [x] Explain the highway-driving problem and why RL is relevant. (`RESEARCH.md` §2.2 citing `Sutton & Barto, 2016`; `Leurent, 2018`; `Kiran et al., 2021`; `Li et al., 2026`.)
- [x] Explain the reward-design problem relevant to the study. (`RESEARCH.md` §2.2 citing `Abouelazm et al., 2024`; `Ibrahim et al., 2024`; `Laidlaw et al., 2025`; `Ng et al., 1999`; `Grześ, 2017`; `Müller & Kudenko, 2025`.)
- [x] Identify what is known and what remains uncertain. (Explicit `Known vs Uncertain` matrix in `RESEARCH.md` §2.2.)
- [x] Draft a coherent problem narrative. (`RESEARCH.md` §2.2.)
- [x] Avoid presenting the proposed solution as a proven improvement. (Explicit neutral two-sided framing maintained in §§2.2, 4.4, and 6.4.)

### Stage 1.2 — Theoretical foundation for Chapter II

- [x] Define the RL problem and Markov decision process. (`RESEARCH.md` §7.2.)
- [x] Explain state, action, reward, transition, policy, return, and discount factor. (`RESEARCH.md` §§7.1-7.2.)
- [x] Explain value functions and policy learning at the required thesis depth. (`RESEARCH.md` §7.3.)
- [x] Explain deep reinforcement learning and function approximation. (`RESEARCH.md` §7.4.)
- [x] Explain DQN: Q-learning, neural Q-function, replay buffer, target network, and relevant exploration mechanism. (`RESEARCH.md` §7.5 verified directly against `SB3 2.9.2` `DQN.train` and `ALGORITHMS.md` L17.)
- [x] Explain PPO: policy-gradient/actor-critic basis, advantage estimation, clipped objective, and update behavior. (`RESEARCH.md` §7.6 verified against `SB3 2.9.2` `PPO.train`, `RolloutBuffer.compute_returns_and_advantage`, and `Huang et al., 2022`.)
- [x] Explain reward engineering and the distinction between environment reward and shaping reward. (`RESEARCH.md` §7.7.)
- [x] Explain PBRS mathematically and its policy-invariance motivation/conditions. (`RESEARCH.md` §7.8 covering `Ng et al., 1999`, telescoping return, `Grześ, 2017` terminal zeroing, `Devlin & Kudenko, 2012`, `Wiewiora, 2003`, `Müller & Kudenko, 2025`, `Gupta et al., 2023`, and unapproved `speed_headway_exp`.)
- [x] Explain hyperparameters and the distinction between manual tuning and HPO. (`RESEARCH.md` §7.9.)
- [x] Explain Optuna's study/trial/objective/search-space concept at the level needed by the thesis. (`RESEARCH.md` §7.10 covering Study, Trial, Define-by-Run Search Space, Objective, TPE Sampler, and Pruner caveats.)
- [x] Explain the selected highway environment and its task mechanics. (`RESEARCH.md` §7.11 documenting IDM/MOBIL, `highway-env 1.12.1` `(5, 5)` `Kinematics`, `Discrete(5)`, `_rewards`/`_reward`, `_is_terminated`/`_is_truncated`, and `highway-v0` vs `highway-fast-v0` candidates pending pilot.)
- [x] Explain evaluation and reproducibility concepts relevant to this study. (`RESEARCH.md` §7.12.)
- [x] Use APA 7th citations for sourced claims. (Verified across `RESEARCH.md` against `LITERATURE.md` §§2.1 & 2.4.)
- [x] Ensure every equation's symbols are defined and consistent. (Unified Symbol & Notation Table in `RESEARCH.md` §7.1 separating $\epsilon$ and $\varepsilon_{\text{clip}}$.)

### Stage 1.3 — Research gap and contribution

- [x] Compare relevant prior PBRS studies. (15-study comparative matrix in `RESEARCH.md` §6.1.)
- [x] Compare relevant DQN/PPO autonomous-driving studies. (14-study driving & HPO matrix in `RESEARCH.md` §6.2.)
- [x] Identify what prior work has and has not compared. (`RESEARCH.md` §§6.1-6.3.)
- [x] Investigate the gap concerning reward shaping across DQN/PPO and hyperparameter strategies. (`RESEARCH.md` §6.3 causal analysis: off-policy Q-bootstrapping vs clipped GAE updates, plus hyperparameter-reward co-dependence.)
- [x] Avoid claiming novelty solely because the exact combination is uncommon. (`RESEARCH.md` §6.3 explicitly rejects "novelty by rarity" and frames mechanistic hypotheses.)
- [x] State the intended empirical contribution and its boundaries. (`RESEARCH.md` §6.4 intended contribution and explicit non-claims.)
- [x] Obtain Axel's approval of the gap statement. (Approved by Axel on 2026-11-30; [`RESEARCH.md`](RESEARCH.md) §§6, 10.)

### Stage 1.4 — Research questions, objectives, and hypotheses

- [x] Draft the main research question. (`RQ0` in `RESEARCH.md` §4.1.)
- [x] Draft sub-questions covering algorithm, reward, and hyperparameter strategy. (`RQ1`-`RQ4` in `RESEARCH.md` §4.2.)
- [x] Define the research objectives. (`RO1`-`RO4` aligned 1-to-1 with `RQ1`-`RQ4` in `RESEARCH.md` §4.3; revised from `RO1`-`RO6` on 2026-12-01.)
- [x] Define hypotheses or explicitly justify an exploratory question where a directional hypothesis is not defensible. (`H1`-`H4` framed as two-sided working hypotheses with mechanistic justification in `RESEARCH.md` §4.4.)
- [x] Define the scope and exclusions (including A2C exclusion). (`RESEARCH.md` §§5.1-5.2 with qualified `Huang et al., 2022` A2C rationale.)
- [x] Define limitations and assumptions. (`RESEARCH.md` §5.3.)
- [x] Ensure questions, objectives, hypotheses, variables, and analysis plan align. (1-to-1 Alignment Matrix in `RESEARCH.md` §4.5, cross-linked in `EXPERIMENT.md` §1.)
- [x] Update Chapter I planning and Chapter II theory outline. (`RESEARCH.md` §8 aligned to `AUTHOR_WRITING_STYLE.md` and `THESIS_GUIDE_2025.md` §1.4 Form 4.)

- [x] **Exit gate:** Approved by Axel on 2026-11-30 (`RESEARCH.md` §10 checklist signed off; final institutional title and `THESIS_GUIDE_2025.md` alignment retain advisor confirmation prior to manuscript submission).

---

# Phase 2 — Research design and evidence planning

**Objective:** Convert the research rationale into a testable, defensible methodology.

### Stage 2.1 — Main factorial design

- [x] Confirm the three main factors: algorithm, reward condition, hyperparameter strategy. (`EXPERIMENT.md` §1.)
- [x] Confirm two levels per factor: DQN/PPO, Original/PBRS, Fixed/Optuna. (`EXPERIMENT.md` §1.)
- [x] Confirm the resulting eight main configurations. (`E01`-`E08` permanent IDs in `EXPERIMENT.md` §§1, 9.)
- [x] Define the independent variables, dependent variables, and controlled variables. (`EXPERIMENT.md` §1.1.)
- [x] Define the unit of analysis (independent trained run/seed, not individual evaluation episode). (`EXPERIMENT.md` §1.2.)
- [x] Define how interaction effects will be investigated. (`EXPERIMENT.md` §§1.3, 8.1.)
- [x] Document why environment variant is selected during pilot rather than included as a fourth main factor. (`EXPERIMENT.md` §1.4.)
- [x] Obtain researcher approval of the design. (Approved by Axel on 2026-11-30; [`EXPERIMENT.md`](EXPERIMENT.md) §§1, 10.)

### Stage 2.2 — Fairness and hyperparameter rationale

- [x] Document SB3 defaults as starting/reference settings, not automatically fair optimal settings. (`EXPERIMENT.md` §4.)
- [x] Define the role of default-setting baseline runs. (`EXPERIMENT.md` §§4, 5.1 Pilot P1 reference.)
- [x] Define the manual tuning procedure and what evidence is needed to freeze a fixed configuration. (`EXPERIMENT.md` §5.1.)
- [x] Use algorithm-specific fixed configurations where justified. (`EXPERIMENT.md` §5.1; `RESEARCH.md` §5.2.)
- [x] Keep fixed configurations identical between Original and PBRS conditions within the same algorithm. (`E01==E02` and `E05==E06` rule in `EXPERIMENT.md` §5.1.)
- [x] Define independent Optuna optimization for each algorithm × reward condition, subject to compute feasibility. (`EXPERIMENT.md` §5.2.)
- [x] Define a fair and equal HPO trial or compute budget within each comparable algorithm condition. (`Budget(E03)==Budget(E04)` and `Budget(E07)==Budget(E08)` rule + numeric range calibration protocol in `EXPERIMENT.md` §5.2.)
- [x] Define algorithm-specific search spaces from literature, SB3 implementation, and pilot evidence. (Candidate DQN & PPO spaces grounded in `Ito et al. (2026)`, `Becktepe et al. (2026)`, `Andrychowicz et al. (2021)`, `Ghasemi (2025)`, and `SB3 2.9.2` in `EXPERIMENT.md` §5.2.)
- [x] Decide whether the HPO objective uses unshaped evaluation return and how safety is handled. (Unshaped `mean_R_env` mandated; Option A recommended primary vs Option B safety fallback posed for Axel's decision in `EXPERIMENT.md` §5.2.)
- [x] Prevent HPO from optimizing the shaped reward in a way that makes PBRS conditions incomparable. (Shaped return selection explicitly prohibited in `EXPERIMENT.md` §5.2 item 3.)
- [x] Freeze PBRS potential parameters outside HPO for the initial study. (`EXPERIMENT.md` §5.2 item 4; `MILESTONES.md` D06.)
- [x] Explain what the fixed-versus-HPO contrast can and cannot establish. (`EXPERIMENT.md` §5.3.)
- [x] Obtain Axel's approval. (Approved by Axel on 2026-11-30 with Option A primary / Option B fallback; [`EXPERIMENT.md`](EXPERIMENT.md) §§5, 10.)

### Stage 2.3 — Environment selection protocol

- [x] Verify exact installed highway-env version. (`highway-env 1.12.1`, `EXPERIMENT.md` §2.1.)
- [x] Verify exact IDs and registration behavior for Highway-v0 and Highway-fast-v0. (`HighwayEnv` & `HighwayEnvFast`, `max_episode_steps=None`, `EXPERIMENT.md` §2.2.)
- [x] Extract actual configuration values from the installed package/source. (Full 29-key config & `(5, 5)` / `Discrete(5)` / `_rewards` extracted in `EXPERIMENT.md` §2.2.)
- [x] Compare simulation frequency, policy frequency, lane count, traffic count, duration, spacing, observation, action space, reward, and termination conditions. (Full comparison & 5-parameter diff documented in `EXPERIMENT.md` §2.2.)
- [x] Identify which differences change task difficulty or semantics. (Semantic impacts across physics tempo, lane geometry, `right_lane_reward`, traffic count, return cap, and initial gap documented in `EXPERIMENT.md` §2.2.)
- [x] Define a pilot comparison protocol with controlled agent settings where possible. (Pilot P5 protocol specified in `EXPERIMENT.md` §2.4.)
- [x] Measure wall-clock throughput and estimate training duration under a common timestep budget. (Pre-pilot IDLE stepping `11.53x` plus Pilot P5 `10,000`-step RL training runs: `highway-fast-v0` `69.58`/`61.07` vs `highway-v0` `6.72`/`5.47` nominal `steps/s` -> `10.35x` DQN / `11.16x` PPO speedup in `EXPERIMENT.md` §2.4.)
- [x] Compare behavior, collision rate, speed, and learning feasibility. (`results/processed/pilot/p5/p5_comparison_summary.json`: `DQN` `8.325` vs `10.883` ret at `1.00` crash/`10k` steps; `PPO` `21.320` vs `28.383` at `0.00` crash/`1.00` success; `close_following` `0.346`/`0.187` on `highway-fast-v0`.)
- [x] Select one environment based on task suitability and computational feasibility. (Locked **`highway-fast-v0`** in `configs/environments/highway_fast_v0.yaml` and `configs/experiments/experiment_matrix.yaml`; `highway-v0` projects `~136-229 h` 2-parallel compute.)
- [x] Document the selection rationale and limits on generalization. (Recorded in `EXPERIMENT.md` §2.4 and `RESEARCH.md` §§3, 7.11; claims restricted to `highway-fast-v0`.)
- [x] Update Phase 2 if pilot evidence requires it. (Updated `EXPERIMENT.md` §§2-10 with frozen `T_train=100k`, `N=10`, `eval_freq=10k`, `checkpoint_freq=25k`, `tau_R=20.0`, `tau_c=0.10`, and `src.train`/`src.hpo` post-`train()` eval parity fix.)

### Stage 2.4 — PBRS methodological specification

- [x] Review canonical PBRS theory and policy-invariance conditions. (`EXPERIMENT.md` §3.1; `RESEARCH.md` §7.8.)
- [x] Define the candidate state potential function. (`EXPERIMENT.md` §3.2.)
- [x] Investigate the candidate `speed_headway_exp` potential and its exact mathematical definition. (Specified explicit proposed equation without reconstructing unrecorded formulas in `EXPERIMENT.md` §3.2.)
- [x] Define speed-alignment and forward-headway terms precisely. (Gaussian speed term + exponential headway clearance + clear-lane continuity fallback specified in `EXPERIMENT.md` §3.2.)
- [x] Verify that all potential inputs are available from the environment observation/state. (Exact `(5, 5)` `Kinematics` inverse scaling & verified `Vehicle.MAX_SPEED`/`PERCEPTION_DISTANCE`/`AbstractLane.DEFAULT_WIDTH` in `EXPERIMENT.md` §3.2.)
- [x] Verify whether the observation is Markov-sufficient for the chosen potential. (Documented representation consistency and the 4-neighbor occlusion boundary note in `EXPERIMENT.md` §3.3.)
- [x] Define scaling, bounds, and numerical behavior. ($\Phi \in [0, \alpha]$, $F \in [-\alpha, \gamma\alpha]$, scale $\alpha=0.5$, $Q_{\text{init}}$ bias guidance $b$ per `Müller & Kudenko (2025)` in `EXPERIMENT.md` §3.3.)
- [x] Define shaping discount factor and its consistency with the algorithm/environment setup. ($\gamma_{\text{shaping}} \equiv \gamma_{\text{algo}}$ enforced across Fixed & Optuna runs in `EXPERIMENT.md` §3.3.)
- [x] Define terminal-state and truncation handling. (`terminated=True` -> $\Phi_{\text{next}}=0$ per `Grześ (2017)`; `truncated=True` preserves $\Phi(o_{t+1})$ per `Kwiatkowski et al. (2025)` in `EXPERIMENT.md` §3.3.)
- [x] Preserve original environment reward and add only the PBRS shaping term. (`EXPERIMENT.md` §§3.1, 3.4.)
- [x] Define logging for original reward, shaping term, and shaped reward. (`info["pbrs"]` dict & episode summary fields in `EXPERIMENT.md` §3.4.)
- [x] Obtain Axel's approval before implementation is treated as final. (Approved by Axel on 2026-11-30 for Stage 3.2 implementation and Pilot P3 verification; [`EXPERIMENT.md`](EXPERIMENT.md) §§3, 10.)

### Stage 2.5 — Evaluation and statistical plan

- [x] Define final unshaped return. (`EXPERIMENT.md` §7.1.)
- [x] Define collision-free success rate. (`EXPERIMENT.md` §7.2.)
- [x] Define collision rate. (`EXPERIMENT.md` §7.2 mutually exclusive `crashed` / `offroad` / `success` classification.)
- [x] Define mean speed and its measurement window. (Step-weighted mean across full evaluation steps + survival steps in `EXPERIMENT.md` §7.1.)
- [x] Define learning curves and evaluation checkpoints. (`EXPERIMENT.md` §§6.1, 7.3.)
- [x] Define the performance threshold for timesteps-to-threshold before main runs. (Pre-registration rule, dual `tau_R`/`tau_c` condition, and right-censoring protocol defined in `EXPERIMENT.md` §7.3.)
- [x] Define stability metrics: mean, standard deviation, median, IQR. (Plus IQM across independent seeds in `EXPERIMENT.md` §7.4.)
- [x] Define 95% confidence interval method and what population/quantity it represents. (`B=10,000` bootstrap 95% CI estimating sampling uncertainty of expected condition-level seed performance in `EXPERIMENT.md` §7.4.)
- [x] Define training wall-clock cost and throughput. (`EXPERIMENT.md` §7.5.)
- [x] Define evaluation episode count for pilot and main evaluation. (`10` pilot; `20`-`30` main in `EXPERIMENT.md` §§6.1, 7.)
- [x] Define independent training seed count. (Disjoint partitions `{100-109}`, `{200-209}`, `N=5` minimum `{1000..1004}` vs `N=10` target `{1000..1009}`, `{5000-5029}` in `EXPERIMENT.md` §6.1.)
- [x] Define factorial main-effect and interaction analysis. (Estimation-first workflow in `EXPERIMENT.md` §8.1: per-seed outcomes, Mean/SD/Median/IQR/IQM, 10,000-resample 95% bootstrap CIs, direct contrasts, and difference-in-differences `Reward x HPO` comparisons; ART ANOVA and Welch/Mann-Whitney/Holm-Bonferroni/permutation tests removed per Axel.)
- [x] Check statistical assumptions and sample-size limitations. (Non-parametric distribution summaries and bootstrap intervals avoid normality/homoscedasticity assumptions; `20` seeds justified against 3-5 seed random noise instability in `EXPERIMENT.md` §8.1 without analytical power claims.)
- [x] Define treatment of failed runs and missing data before analysis. (`failed_infra` vs `failed_nan` policy with zero silent replacement or imputation in `EXPERIMENT.md` §8.2.)
- [x] Ensure evaluation uses the original unshaped reward. (`EXPERIMENT.md` §§7, 7.1.)
- [x] Obtain Axel's approval. (Approved by Axel on 2026-11-30; [`EXPERIMENT.md`](EXPERIMENT.md) §§6-8, 10.)

- [x] **Exit gate:** Phase 2 Stages 2.1-2.5 methodology and Pilot-to-Main freeze criteria approved by Axel on 2026-11-30 (`EXPERIMENT.md` §10); empirical pilot-dependent Stage 2.3 and Pilot P1-P6 locks remain open until Phase 4 completes.

---

# Phase 3 — Technical architecture and experimental preparation

**Objective:** Implement the approved design with reproducible software, configurations, logging, and tests.

### Stage 3.1 — Software and hardware inventory

- [x] Record OS and machine used for experiments. (`Ubuntu 26.04.1 LTS`, `Linux 7.0.0-44-generic x86_64`; recorded in `EXPERIMENT.md` §2.1.)
- [x] Record Python version. (`3.12.16` verified in `.venv` and clean venv test; `pyproject.toml`, `EXPERIMENT.md` §2.1.)
- [x] Record PyTorch version and CUDA availability/version where applicable. (`torch 2.15.0+cu132`, `cuda_available=True`, CUDA `13.2`, cuDNN `9.26.0.51`; `EXPERIMENT.md` §2.1.)
- [x] Record Stable-Baselines3 version. (`stable-baselines3 2.9.2` pinned in `pyproject.toml` and `requirements-lock.txt`.)
- [x] Record Gymnasium version. (`gymnasium 1.4.0` pinned in `pyproject.toml` and `requirements-lock.txt`.)
- [x] Record highway-env version. (`highway-env 1.12.1` pinned in `pyproject.toml` and `requirements-lock.txt`.)
- [x] Record Optuna version. (`optuna 5.1.0` pinned in `pyproject.toml` and `requirements-lock.txt`.)
- [x] Record NumPy, pandas, plotting, and statistical package versions. (`numpy 2.5.4`, `pandas 3.1.1`, `scipy 1.18.1`, `matplotlib 3.11.2`, `tensorboard 2.21.0`; `seaborn`/`statsmodels`/`scikit-learn` absent; `EXPERIMENT.md` §2.1.)
- [x] Record GPU/CPU/RAM context relevant to runtime. (`AMD Ryzen 3 3100` 8 logical threads, `31.26 GiB` RAM, `NVIDIA GeForce RTX 3050` 6144 MiB / driver `595.99.02`; `EXPERIMENT.md` §2.1.)
- [x] Verify the same project can be recreated on laptop and PC. (PC clean Python `3.12` venv tested in Stage 3.1; laptop `.venv` built on `Debian 13` / Python `3.12.16` from `requirements-lock.txt` with clean `pip check` and `38/38` pytest pass on 2026-11-30.)
- [x] Create pinned dependency specification/lockfile. (`pyproject.toml`, `requirements.txt`, and 67-package `requirements-lock.txt`.)
- [x] Test clean environment installation. (`python3.12 -m venv /tmp/thesis-clean-venv-test`, `pip install -r requirements.txt`, `pip check` clean, and 12/12 `tests/test_environment.py` passing.)

### Stage 3.2 — Code architecture

- [x] Define environment factory. (`src/environments/factory.py`: `make_env`, `make_eval_env`, `make_vec_env`, `extract_env_metadata`.)
- [x] Define algorithm construction/configuration layer. (`src/algorithms/factory.py`, `configs/algorithms/dqn_sb3_default.yaml`, `configs/algorithms/ppo_sb3_default.yaml`.)
- [x] Define reward wrapper module. (`src/rewards/pbrs.py`: `PBRSRewardWrapper` and `compute_speed_headway_exp_potential`.)
- [x] Define training entry point. (`src/train.py` supporting `--dry-run`, separated telemetry, periodic unshaped eval, and checkpointing.)
- [x] Define evaluation entry point. (`src/evaluate.py` and `src/evaluation/evaluator.py` strictly using `make_eval_env`.)
- [x] Define experiment configuration schema. (`src/utils/config.py`, `configs/environments/*.yaml`, `configs/experiments/*.yaml`.)
- [x] Define result/logging schema. (`src/utils/logging_schema.py` and `src/utils/metadata.py` with `RunManifest` and CSV column contracts.)
- [x] Define checkpoint manager. (`src/utils/checkpoints.py`: `CheckpointManager` with SB3 model zip plus optional replay buffer state.)
- [x] Define analysis pipeline. (`src/evaluation/analysis.py` and `src/analyze.py` for IQM, bootstrap CIs, effect sizes, Holm-Bonferroni, and run summaries.)
- [x] Keep research logic out of ad hoc notebooks/scripts where practical. (All modules organized under `src/`, `configs/`, and `tests/`; zero notebooks or ad hoc scripts.)
- [x] Document commands to run pilot and main experiments. (`README.md` Environment setup and Run commands sections.)

### Stage 3.3 — Environment verification

- [x] Instantiate the selected environment. (Both Pilot P5 candidates `highway-v0` and `highway-fast-v0` verified via `src/environments/verify.py`; final single-variant selection awaits Pilot P5.)
- [x] Print/record observation space and action space. (`Box(shape=(5, 5), dtype=float32)` and `Discrete(5)` recorded in `src/environments/verify.py` and `tests/test_environment.py`.)
- [x] Verify observation shape, dtype, feature meaning, and normalization. (`['presence','x','y','vx','vy']`, `normalize=True`, `clip=True`, `y` ranges `[-16,16]`/`[-12,12]`, inverse speed matching `info["speed"]`.)
- [x] Verify action mapping. (`{0: 'LANE_LEFT', 1: 'IDLE', 2: 'LANE_RIGHT', 3: 'FASTER', 4: 'SLOWER'}` asserted.)
- [x] Verify reward components and configuration. (All 29 config keys, 24-shared/5-diff comparison, and 4 `info["rewards"]` keys asserted.)
- [x] Verify reset/step behavior. (Reset and all 5 discrete actions verified finite in `[0, 1]` reward bounds across both variants.)
- [x] Verify terminated and truncated flags. (Collision `terminated=True` and horizon `truncated=True` verified on `highway-fast-v0` in `verify.py` and `tests/test_environment.py`.)
- [x] Verify rendering is not required for headless training. (Subprocess test with `DISPLAY=""` and `SDL_VIDEODRIVER="dummy"` exited 0.)
- [x] Verify deterministic behavior under fixed seeds where expected. (Bit-for-bit equality across independent seeded instances and divergence on seed `42` vs `43` asserted.)
- [x] Add environment smoke tests. (`tests/test_environment.py`: 12/12 passing on PC `.venv`, clean Python 3.12 venv, and laptop `Debian 13` Python `3.12.16` `.venv` on 2026-11-30.)

### Stage 3.4 — Algorithm verification

- [x] Instantiate DQN using the selected SB3 version. (Verified in `tests/test_algorithms.py::test_algorithm_instantiation_and_space_compatibility[DQN]` with `stable-baselines3 2.9.2`.)
- [x] Instantiate PPO using the selected SB3 version. (Verified in `tests/test_algorithms.py::test_algorithm_instantiation_and_space_compatibility[PPO]` with `stable-baselines3 2.9.2`.)
- [x] Verify observation/action compatibility. (Verified `(5, 5) float32` Box and `Discrete(5)` spaces plus discrete action prediction in `tests/test_algorithms.py`.)
- [x] Verify both can collect transitions and update. (Verified `model_n_updates > 0` in `test_dqn_smoke_train_updates_and_logs` and `test_ppo_smoke_train_updates_and_logs`.)
- [x] Verify training logs and episode boundaries. (Verified `train_episodes.csv`, `eval_episodes.csv`, `eval_summary.csv`, mutually exclusive outcome rates, and separated PBRS logging in `tests/test_algorithms.py`.)
- [x] Verify save/load behavior. (Verified exact weight and optimizer state equality via `CheckpointManager.load_checkpoint` and `load_algorithm` in `test_save_load_and_deterministic_eval_cli`.)
- [x] Verify deterministic evaluation mode. (Verified bit-for-bit identical `evaluate_policy_unshaped(..., deterministic=True)` before/after reload and via `src.evaluate` CLI.)
- [x] Record default configurations as a baseline reference. (`configs/algorithms/dqn_sb3_default.yaml`, `ppo_sb3_default.yaml`, and `EXPERIMENT.md` §4 verified against `get_sb3_default_hyperparameters()` in `test_sb3_default_configs_match_installed_sb3`.)
- [x] Add algorithm smoke tests. (`tests/test_algorithms.py`: 9/9 passing on 2026-11-30.)

### Stage 3.5 — PBRS wrapper verification

- [x] Implement wrapper without modifying the environment's original reward implementation. (`src/rewards/pbrs.py`: `PBRSRewardWrapper` verified against unmodified `HighwayEnv._reward` and `_rewards`.)
- [x] Calculate potential from the approved state/observation information. (`compute_speed_headway_exp_potential` verified analytically on `lanes_count=3` and `4` in `test_potential_closed_form_and_shaping_equation` and `test_clear_lane_and_lane_filtering`.)
- [x] Calculate shaping term using the approved discount factor. (Verified `gamma_shaping == gamma_algo` enforcement and missing/mismatch rejection in `test_gamma_parity_and_missing_gamma_rejection`.)
- [x] Handle terminal and truncated transitions according to the approved episodic formulation. (Verified `terminated -> Phi=0`, `truncated -> Phi(s_T)`, and telescoping identities on mock and live `highway-fast-v0` in `test_terminal_vs_truncated_and_telescoping_sums`.)
- [x] Expose original reward, potential values, shaping term, and shaped reward in logs/info as appropriate. (Verified `info["pbrs"]` and `info["pbrs_episode"]` keys in `tests/test_pbrs.py` and `train_episodes.csv` in `tests/test_algorithms.py`.)
- [x] Unit-test the shaping equation on known transitions. (`tests/test_pbrs.py::test_potential_closed_form_and_shaping_equation`.)
- [x] Test zero-potential or disabled-shaping behavior against original reward. (`tests/test_pbrs.py::test_disabled_and_zero_potential_equal_original_reward`.)
- [x] Test terminal transitions. (`tests/test_pbrs.py::test_terminal_vs_truncated_and_telescoping_sums`.)
- [x] Test numerical stability and finite values. (`tests/test_pbrs.py::test_numerical_stability_bounds_and_nonfinite_rejection`.)
- [x] Verify wrapper does not alter observations, actions, or environment dynamics. (`tests/test_pbrs.py::test_wrapper_preserves_obs_actions_dynamics_and_original_reward`.)
- [x] Verify Original condition truly uses the unmodified reward path. (`tests/test_pbrs.py::test_original_condition_unwrapped_and_pbrs_info_schema`.)

### Stage 3.6 — Reproducibility and run management

- [x] Define permanent experiment IDs E01–E08. (`configs/experiments/experiment_matrix.yaml`, `EXPECTED_MAIN_EXPERIMENT_IDS`, and `load_experiment_matrix()` verified in `tests/test_reproducibility.py`.)
- [x] Define seed list and seed propagation. (`src/utils/seeding.py` `SEED_PARTITIONS`, `set_global_seed`, `derive_env_seeds`, and disjointness check verified in `tests/test_reproducibility.py`.)
- [x] Define configuration serialization. (`resolved_config.yaml` and `config_sha256` verified in `test_planned_to_completed_metadata_and_config_serialization`.)
- [x] Define run metadata schema. (`RunManifest`, `run_id`, `attempt_index`, `config_sha256`, `system`, `packages`, `git` verified in `tests/test_reproducibility.py`.)
- [x] Define logging fields and filenames. (`src/utils/logging_schema.py` filename and CSV column constants verified in `tests/test_reproducibility.py`.)
- [x] Define checkpoint interval after pilot runtime measurements. (Frozen post-Pilot P6 at `checkpoint_freq = 25,000` (`step_0025000`, `step_0050000`, `step_0075000`, `final`) in `configs/experiments/experiment_matrix.yaml` and `configs/main/*.yaml`; `EXPERIMENT.md` §6.1.)
- [x] Verify what state is required for resumable training. (Verified DQN `model.zip` + `replay_buffer.pkl` and PPO `model.zip` save/load, plus factual `env_and_rng_state_saved=False` disclosure in `test_sb3_resumable_state_inventory_dqn_and_ppo`.)
- [x] Verify interrupted-run behavior. (Verified emergency `checkpoints/interrupted/` save, `run_status="interrupted"`, and non-doubled `--resume-from` continuation in `test_interrupted_run_and_resume_continuation`.)
- [x] Define run status (planned/running/completed/failed/interrupted). (`VALID_RUN_STATUSES` lifecycle verified across `planned`, `completed`, `interrupted`, and `failed_nan` in `tests/test_reproducibility.py`.)
- [x] Define raw result retention. (`RAW_RUN_ARTIFACTS` contract and `FileExistsError` silent-overwrite refusal verified in `test_failed_nan_and_duplicate_restart_protection`.)
- [x] Define how duplicate/restarted runs are identified. (`run_id`, `attempt_index`, `attempt_history`, `resumed_from`, `restarted_from`, `--allow-restart` `seed_<SEED>_attempt_<NN>` dirs, and `aggregate_experiment_runs` tracking verified in `tests/test_reproducibility.py`.)
- [x] Add a reproducibility test that reruns a short configuration. (`tests/test_reproducibility.py::test_short_configuration_reproducibility` passing for both DQN and PPO on 2026-11-30.)

- [x] **Exit gate:** Approved by Axel on 2026-11-30 (Stages 3.1 to 3.6 implemented and verified across PC and laptop, `38/38` pytest tests passing; pilot-dependent numeric `checkpoint_freq` freeze remains deferred to Phase 4 Pilots P5/P6 on the home PC per D13).

---

# Phase 4 — Pilot experiments and protocol validation

**Objective:** Establish that the algorithms, reward wrapper, tuning procedure, and selected environment are suitable before the main experiment.

### Stage 4.1 — Pilot P1: algorithm smoke training

- [x] Run short DQN training on candidate environment(s). (`P1_DQN_Original_Default` seeds `100, 101`, `20k` steps on `highway-fast-v0`, `553.5 s` & `555.1 s`, `experiments/pilot/P1_DQN_Original_Default/`.)
- [x] Run short PPO training on candidate environment(s). (`P1_PPO_Original_Default` seeds `100, 101`, `20k` (`20,480`) steps on `highway-fast-v0`, `592.1 s` & `589.9 s`, `experiments/pilot/P1_PPO_Original_Default/`.)
- [x] Confirm learning updates occur. (`checkpoint_meta.json`: DQN `model_n_updates = 4975`; PPO `model_n_updates = 100`.)
- [x] Confirm no NaN/Inf values or API errors. (`run_status = "completed"` across all 4 P1 seeds; finite `train_episodes.csv` and `eval_summary.csv`.)
- [x] Inspect episode termination and reward logging. (Verified `ep_f_shaping = 0.0`, `ep_r_train == ep_r_env`, mutually exclusive `collision/offroad/success` rates summing to `1.0`.)
- [x] Inspect driving behavior, including speed, lane changes, following, and collisions. (`results/processed/pilot/p1/behavior_*.json`: DQN collapsed to `96%`-`100% FASTER` at `28.5-28.6 m/s`, `1.00` crash, `6.39` return vs random `8.144`; PPO converged to `100% SLOWER` at `20.03 m/s`, `0.00` lane changes, `21.320` return.)
- [x] Record wall-clock throughput. (Single-env CPU: DQN `36.0-36.1 steps/s`, PPO `33.8-33.9 nominal steps/s`.)
- [x] Preserve configs, logs, and checkpoints. (Saved under `configs/pilot/p1_*.yaml`, `experiments/pilot/P1_*`, `results/processed/pilot/p1/`.)
- [x] Decide whether the default SB3 settings are usable as a reference and whether they are adequate as actual fixed settings. (Usable as reference baselines only; inadequate as Fixed settings because DQN `learning_starts=100` + `target_update_interval=10000` crashed `100%` and PPO `ent_coef=0.0` froze at `SLOWER`.)

### Stage 4.2 — Pilot P2: manual tuning and fixed configuration

- [x] Identify the problematic behavior to address for each algorithm. (DQN premature greedy collapse at `ls=100, tu=10000`; PPO `n_steps=2048` single-env cadence and zero exploration `ent_coef=0.0`.)
- [x] Choose a small set of justified hyperparameters to investigate. (`P2_DQN_T1`..`T3` varying `learning_starts/buffer/target_update/eps_frac`, `lr/gamma/net_arch`; `P2_PPO_T1`..`T3` varying `n_envs=4, n_steps=256`, `gamma/ent_coef/net_arch`, `lr/n_epochs/gae_lambda`.)
- [x] Change one parameter or a clearly documented group at a time where feasible. (Documented in `configs/pilot/p2_*_algo.yaml` and `EXPERIMENT.md` §5.1.)
- [x] Record each trial's exact configuration and outcome. (Saved under `experiments/pilot/P2_*` and `results/processed/pilot/p2/`.)
- [x] Avoid declaring a configuration superior from one noisy run. (Tested `2`-`3` seeds `{100, 101, 102}` per P2 variant; aggregated via `results/processed/pilot/leg_a/per_condition_summary.csv`.)
- [x] Check that DQN and PPO both learn meaningful highway behavior. (`P2_DQN_T3` reached `19.851` mean / `20.909` IQM return, `0.83` mean success, `0.50` lane changes/ep; `P2_PPO_T2` reached `21.266` mean return, `0.97` success, `0.17` lane changes/ep.)
- [x] Compare against SB3 default reference runs. (`P2_DQN_T3` improved mean return `+13.46` over `P1_DQN` (`6.390 -> 19.851`) and cut crashes `1.00 -> 0.17`; `P2_PPO_T2` enabled lane-change behavior while matching `gamma=0.95`, `[128, 128]` with DQN.)
- [x] Select algorithm-specific fixed configurations. (Selected `P2_DQN_T3` and `P2_PPO_T2` into `configs/algorithms/dqn_fixed.yaml` and `configs/algorithms/ppo_fixed.yaml`.)
- [x] Freeze those configurations for both Original and PBRS fixed conditions. (`E01 == E02` and `E05 == E06` parity verified in `configs/main/e0{1,2,5,6}_*.yaml` and `p6_audit.json`.)
- [x] Record why each setting was selected and what remains uncertain. (Documented in `EXPERIMENT.md` §5.1; long-horizon `100k` stability across `N=10` seeds stays open to Phase 5.)

### Stage 4.3 — Pilot P3: PBRS functional and learning test

- [x] Test wrapper unit tests independently of training. (`tests/test_pbrs.py`: `9/9` passed.)
- [x] Run short DQN + PBRS training. (`P3_DQN_PBRS_Candidate`, seeds `100, 101`, `20k` steps, `ret = 20.690` & `22.843`, `0.20` & `0.00` crash.)
- [x] Run short PPO + PBRS training. (`P3_PPO_PBRS_Candidate`, seeds `100, 101`, `20k` (`20,480`) steps, `ret = 21.417` & `21.347`, `0.00` crash.)
- [x] Compare original reward, shaping term, and shaped reward logs. (`results/processed/pilot/p3/diag_*.json`: `ep_r_env` `11.357-16.660`, `ep_f_shaping` `-0.505` to `-0.487`, `ep_r_train = ep_r_env + ep_f_shaping` to `<= 2.84e-14`.)
- [x] Verify shaping term is not accidentally double-counted. (`max_step_additive_error = 0.0` across all live audit rollouts; `ep_r_train == ep_r_env + ep_f_shaping`.)
- [x] Inspect behavior and learning curves. (`results/processed/pilot/p3/behavior_*.json`: DQN PBRS reduced close-following `0.346 -> 0.247-0.438` and kept `0.80-1.00` success; PPO PBRS kept `1.00` success.)
- [x] Check for reward-scale domination or unintended incentives. (`|ep_f_shaping| / |ep_r_env|` = `4.37%-4.44%` DQN, `2.93%-2.95%` PPO; untrained `Q_init = -0.0740` vs `Phi = 0.2778` (`0.375` of step `r_env = 0.7408`).)
- [x] Review terminal/truncation handling. (`terminated_phi_next_nonzero_count = 0` on DQN live crashes; `truncated` ends preserved `Phi = 0.1973-0.2178`; occlusion dropped `d_front` on `4.15%-6.00%` steps with `0.00028-0.00043` mean `Phi` diff.)
- [x] Decide whether the candidate potential is meaningful and implementable. (`speed_headway_exp` with `alpha = 0.5, bias = 0.0` is finite, conservative, and avoids dominating `R_env`.)
- [x] Revise PBRS specification if needed and obtain Axel's approval. (Frozen unchanged per Axel's 2026-12-01 Phase 4 completion instruction; `EXPERIMENT.md` §3.5.)

### Stage 4.4 — Pilot P4: Optuna pipeline validation

- [x] Explain Optuna study, trial, objective, sampler, and pruning to Axel. (`RESEARCH.md` §7.10 and `EXPERIMENT.md` §5.2 approved 2026-11-30.)
- [x] Define algorithm-specific search spaces. (Implemented and validated in `src/hpo.py` and `configs/main/hpo_*.yaml`.)
- [x] Define equal trial/compute budget across Original/PBRS within each algorithm. (`N_trials = 20`, `T_trial = 25,000`, `K_val = 20` identical across `E03==E04` and `E07==E08`.)
- [x] Define a consistent objective based on unshaped evaluation performance. (Both Original and PBRS score strictly on `evaluate_policy_unshaped` `mean_return_raw`.)
- [x] Decide how safety is represented in the objective or selection rule. (`option_a_raw_return` retained over Option B after Pilot P4 showed `21.12` safe vs `8.88-19.47` crashy discrimination while logging `collision_rate`.)
- [x] Test a small number of trials end-to-end. (`P4_{DQN,PPO}_{Original,PBRS}_HPO`: `5` trials x `12k` steps each; DQN `5/5` complete, PPO `4/5` complete + `1` pruned, `0` NaN failures, `results/processed/pilot/p4/p4_hpo_summary.json`.)
- [x] Verify trial parameters, intermediate values, failures, and best-trial metadata are saved. (Verified `optuna_study.db`, `trials.csv`, `resolved_hpo_config.yaml`, `best_trial.json`, `best_algorithm_config.yaml`, plus `7/7` `tests/test_hpo.py`.)
- [x] Verify HPO does not tune PBRS potential parameters in the initial design. (`PBRS_FORBIDDEN_SEARCH_KEYS` enforced by `validate_hpo_config()` and unit-tested.)
- [x] Estimate the full HPO runtime. (`8.18 h` sequential or `~4.1-4.5 h` in 2-parallel pairs across all `4` studies at `20 x 25k` steps.)
- [x] Freeze the HPO protocol only after researcher approval. (Frozen under Axel's 2026-12-01 Phase 4 execution authorization; `configs/main/hpo_*.yaml`, `EXPERIMENT.md` §5.2.)

### Stage 4.5 — Pilot P5: environment comparison and selection

- [x] Run the approved comparison on Highway-v0. (`P5_DQN_Original_HighwayV0` & `P5_PPO_Original_HighwayV0`, seeds `100, 101`, `10k` steps: `1469.9-1506.2 s` DQN, `1825.8-1830.7 s` PPO.)
- [x] Run the approved comparison on Highway-fast-v0. (`P5_DQN_Original_HighwayFastV0` & `P5_PPO_Original_HighwayFastV0`, seeds `100, 101`, `10k` steps: `143.2-144.3 s` DQN, `163.6-163.9 s` PPO.)
- [x] Record actual configuration for each variant. (Saved in `resolved_config.yaml` and `run_metadata.json`, `24` shared / `5` differing keys verified.)
- [x] Compare task semantics and behavior, not only raw speed. (`results/processed/pilot/p5/p5_comparison_summary.json`: `highway-fast-v0` maintains dense following `close_following = 0.346` DQN / `0.187` PPO and `clear_lane = 0.086` / `0.053`, vs `0.410` clear-lane for PPO on `highway-v0`.)
- [x] Measure wall-clock time per fixed number of environment steps. (`highway-fast-v0` `69.58` nominal `steps/s` DQN / `61.07` PPO vs `highway-v0` `6.72` DQN / `5.47` PPO -> `10.35x` DQN and `11.16x` PPO speedup.)
- [x] Estimate duration for proposed training and evaluation budgets. (`highway-fast-v0` `N=10, T=100k` + HPO `20x25k` projects `~21.2-23.9 h` 2-parallel (`42.35 h` seq), vs `~136.4-228.6 h` 2-parallel on `highway-v0`.)
- [x] Compare collision/success behavior and learning feasibility. (`highway-fast-v0` supports full learning to `0.90-1.00` success by `20k` steps in P2/P3 without `>85 h` timeout.)
- [x] Select one environment for the main study. (Selected **`highway-fast-v0`** in `configs/experiments/experiment_matrix.yaml` and `configs/main/*.yaml`.)
- [x] Document why the other variant was not selected. (`highway-v0` rejected because `~136-229 h` 2-parallel compute cannot finish before `2026-12-04 23:59 WIB`; `EXPERIMENT.md` §2.4.)
- [x] Update research design, environment specification, and Chapter III plan where needed. (Updated `EXPERIMENT.md` §2.4, `RESEARCH.md` §§2.2, 3, 7.11, 8.)

### Stage 4.6 — Pilot P6: end-to-end mini-run

- [x] Run at least one short end-to-end example for each of the eight planned conditions if feasible. (Pre-fix P6 caught SB3 callback-before-final-`train()` `1.37-2.87` return gap on `P6_E03/E04`; patched `src/train.py` + `src/hpo.py`, added `test_final_eval_summary_matches_saved_final_checkpoint_parity`, and re-ran all 8 `P6_E01`..`P6_E08` on `seed=103`, `4,000` steps in `60.0-75.3 s`.)
- [x] Verify config -> training -> checkpoint -> evaluation -> result export. (`results/processed/pilot/p6/p6_audit.json`: `8/8` `completed`, `E01==E02` and `E05==E06` HP parity, `gamma_shaping == gamma_algo`, `replay_buffer_saved = True` on `P6_E01..P6_E04`, `src.analyze` exported `8` P6 runs and `39` total pilot runs.)
- [x] Verify all conditions use the selected environment. (`p6_audit.json` confirmed identical 29-key `highway-fast-v0` `env_config` across all 8 conditions.)
- [x] Verify original-reward evaluation is consistent. (Standalone `src.evaluate` matched `eval_summary.csv` final row to `max_eval_parity_diff = 0.00e+00` across all `8` conditions with `collision + offroad + success == 1.0`.)
- [x] Verify results can be regenerated/read on the second machine. (All `56` CSV/JSON files under `results/processed/pilot/`, i.e. `55` exports + `p6_audit.json`, loaded cleanly on the Debian 13 laptop on `2026-12-01`.)
- [x] Estimate total main-experiment runtime. (`Option B`: `~42.4-45.0 h` 2-parallel across `4` HPO `40 x 25k` studies + `160` runs at `N=20, T=100k`; smallest `1`-pair run `~25-30 min`, `1` balanced `8`-cell wave `~1.7-1.9 h`, `1` `5`-seed batch `~8.5-9.0 h`, `1` `10`-trial HPO chunk pair `~1.0-1.1 h`; `EXPERIMENT.md` §§2.4, 6.1.)
- [-] Freeze training budget, evaluation schedule, seed count, checkpoint schedule, and HPO budget. (Updated and frozen for **Option B** in `configs/experiments/experiment_matrix.yaml` and `configs/main/*.yaml`: `T_train=100,000`, `N=20` `{1000..1019}` in 4 batches of 5 seeds, `eval_freq=10,000`, `checkpoint_freq=25,000`, `K_eval=20/30`, `tau_R=20.0`, `tau_c=0.10`, `HPO=40x25k`, `pruner_n_startup_trials=10`.) (Reopened 2026-12-06 Pass 1: post-P6 `buffer_size` `[10000, 20000, 50000]` edit on `2026-12-04`, `P1-13` mixed-source Pilot P2 `Tabel 8`, and unresolved pre-Phase-5 items `1A`-`1D` require Pass 2-4 clearance before Stage 5.1 freeze.)
- [x] Update Phase 2 and Phase 3 decisions based on pilot evidence. (Updated `EXPERIMENT.md`, `RESEARCH.md`, `MILESTONES.md`, `CHANGELOG.md`, `README.md`.)
- [x] Obtain Axel's formal approval to start the main experiment. (Phase 4 Stages 4.1-4.6 completed and Option B scope approved by Axel on `2026-12-01`; paused before Phase 5 Stage 5.1 commit/tag and launch ahead of Chapter III defense.)

**Exit gate:** [-] Reopened (`2026-12-06` Pass 1): originally marked complete `2026-12-01` (`highway-fast-v0` selected, `47/47` pytest passing, `8/8` P6 `0.00e+00` eval parity, `56/56` pilot files verified on Debian 13 laptop); reopened due to post-P6 `buffer_size` edit (`2026-12-04`), `P1-13` Pilot P2 `Tabel 8` mixed-provenance check, and open pre-Phase-5 decisions `1A`-`1D` awaiting Passes 2-4.

---

# Phase 5 — Main experiments and evaluation

**Objective:** Execute the eight approved conditions with independent runs and preserve complete evidence.

### Stage 5.1 — Pre-run freeze

- [ ] Tag or commit the approved code version.
- [ ] Freeze environment configuration.
- [ ] Freeze DQN/PPO fixed configurations.
- [ ] Freeze PBRS formulation and wrapper version.
- [ ] Freeze Optuna search spaces and budgets.
- [ ] Freeze training timesteps.
- [ ] Freeze independent seed list.
- [ ] Freeze evaluation episodes and schedule.
- [ ] Freeze performance threshold.
- [ ] Freeze statistical analysis plan.
- [ ] Verify available disk space and compute availability.
- [ ] Generate the run matrix and expected runtime estimate.

### Stage 5.2 — Execute main runs in controlled batches

Run IDs:

- [ ] E01 — DQN / Original / Fixed
- [ ] E02 — DQN / PBRS / Fixed
- [ ] E03 — DQN / Original / Optuna
- [ ] E04 — DQN / PBRS / Optuna
- [ ] E05 — PPO / Original / Fixed
- [ ] E06 — PPO / PBRS / Fixed
- [ ] E07 — PPO / Original / Optuna
- [ ] E08 — PPO / PBRS / Optuna

For every run:
- [ ] Record run ID and seed.
- [ ] Save exact resolved configuration.
- [ ] Save software/environment metadata.
- [ ] Save training logs and original/shaping/shaped reward components.
- [ ] Save scheduled checkpoints.
- [ ] Record evaluation results at fixed intervals.
- [ ] Record wall-clock duration.
- [ ] Record failures, interruptions, and restarts.
- [ ] Preserve per-seed results.
- [ ] Verify output integrity before marking complete.

### Stage 5.3 — Final evaluation

- [ ] Evaluate final/best selected checkpoints under the frozen evaluation protocol.
- [ ] Use the original, unshaped environment reward.
- [ ] Record collision-free success rate.
- [ ] Record collision rate.
- [ ] Record original cumulative return.
- [ ] Record mean speed.
- [ ] Record learning efficiency.
- [ ] Record training wall-clock cost.
- [ ] Preserve episode-level evaluation data.
- [ ] Verify no condition received a different evaluation protocol.

### Stage 5.4 — Statistical analysis

- [ ] Validate completeness and schema of all run data.
- [ ] Identify failed/missing runs and apply the predeclared handling rule.
- [ ] Calculate per-condition mean and standard deviation.
- [ ] Calculate median and IQR.
- [ ] Calculate 95% confidence intervals with the specified method.
- [ ] Generate learning curves with variability/uncertainty.
- [ ] Calculate timesteps to the predefined performance threshold.
- [ ] Compare collision and success outcomes.
- [ ] Compare wall-clock cost.
- [ ] Analyze factorial main effects.
- [ ] Analyze reward × hyperparameter interaction.
- [ ] Analyze algorithm-related effects/interactions where supported.
- [ ] Check assumptions and sample-size limitations.
- [ ] Report effect sizes and uncertainty where appropriate.
- [ ] Avoid overclaiming statistical significance or generalization.

### Stage 5.5 — Results deliverables

- [ ] Export clean machine-readable raw result tables.
- [ ] Export processed per-seed and per-condition tables.
- [ ] Generate learning-curve figures.
- [ ] Generate performance comparison figures.
- [ ] Generate safety comparison figures.
- [ ] Generate learning-efficiency figures.
- [ ] Generate training-cost figures.
- [ ] Generate factorial effect/interaction figures where appropriate.
- [ ] Generate thesis-ready tables with units, definitions, and sample counts.
- [ ] Ensure all plotted values can be traced to source result files.
- [ ] Write a results interpretation separating observation from explanation.

**Exit gate:** All planned runs are accounted for, results are auditable, statistical analysis is reproducible, and Axel approves the interpretation.

---

# Phase 6 — Thesis reporting and finalization

**Objective:** Produce a thesis whose claims, methodology, and conclusions match the actual evidence.

### Stage 6.1 — Chapter I

- [x] Finalize background. (Simplified plain-word 4-step funnel drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §1.1 with `2 X 2 X 2` notation and zero formulas/internal IDs.)
- [x] Finalize problem identification/formulation. (Drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §1.2 with `Kondisi Reward X Strategi Hyperparameter` `X` notation.)
- [x] Finalize research questions. (Overarching question plus 4 numbered Rumusan Masalah `1.`-`4.` drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §1.2.)
- [x] Finalize objectives. (4 numbered Tujuan Penelitian `1.`-`4.` aligned 1-to-1 with `1.2` drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §1.3.)
- [x] Finalize significance/contribution. (Empirical and methodological contributions drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §1.5.)
- [x] Finalize scope and limitations. (Updated `docs/DRAFT_REPORT.{md,docx,pdf}` §1.4 on `2026-12-01` locking `highway-fast-v0`, zero `[TBD]` left in Bab I-III.)
- [-] Check alignment with final approved research design. (Aligned with Option B frozen specs across Chapters I-III; final check retains thesis-advisor confirmation on title and Bab III/IV subbab headings per `THESIS_GUIDE_2025.md`.)

### Stage 6.2 — Chapter II

- [x] Finalize RL theoretical foundation. (Plain-word conceptual coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §§2.1-2.2.2 using `Sutton & Barto, 2016` and `Kwiatkowski et al., 2025`, zero equations or notation table.)
- [x] Finalize deep RL foundation. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.3.)
- [x] Finalize DQN section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.4 verified against `stable-baselines3 2.9.2`, zero equations.)
- [x] Finalize PPO section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.5 with plain-word GAE, normalized advantage, clipped objective, and `Huang et al., 2022` qualification, zero equations.)
- [x] Finalize reward engineering section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.6.)
- [x] Finalize PBRS section. (Drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.7 with only `F(s, s') = \gamma \Phi(s') - \Phi(s)` and `R'(s, a, s') = R(s, a, s') + F(s, s')` plus plain-word terminal zero potential and `Ng et al., 1999`, `Grześ, 2017`, `Wiewiora, 2003`, `Müller & Kudenko, 2025`, `Gupta et al., 2023`.)
- [x] Finalize HPO section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.8 covering Optuna and seed separation.)
- [x] Finalize highway environment section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.9 verified against `highway-env 1.12.1`, zero formulas.)
- [x] Finalize related-work synthesis and research gap. (Interim Pass 1-3 sync `2026-12-07` removed `H1`-`H4` blocks and renamed `§2.2.11` to `Penelitian Terkait dan Kesenjangan Penelitian` across `docs/DRAFT_REPORT.{md,docx,pdf}` per Axel's `P1-05` override while preserving submitted UAS layout; `§2.1.2` percentile bootstrap and `§2.3.1` `PyTorch 2.15.0+cu132` synced.)
- [-] Verify APA 7th citations and reference list. (65/65 exact 1-to-1 bijection and strict `Becktepe < Bécsi`, `Huang 2024 < 2022`, `Mnih 2016 < 2013` ordering verified across both `docs/DRAFT_REPORT.md` and `docs/DRAFT_REPORT.docx` on `2026-12-07`; remaining corpus `[VERIFY]` metadata fields tracked in `docs/LITERATURE.md` prior to final binding stay open for `Stage 6.5`.)

### Stage 6.3 — Chapter III

- [x] Describe research design and factorial structure. (`docs/DRAFT_REPORT.{md,docx,pdf}` `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` intro, `§3.1` + `Gambar 1`, `§3.3` `Tabel 3` `E01`-`E08`, seed unit of analysis, variable summary table removed per Axel, plus `§§3.4.1-3.4.6` step-by-step Pilot `P1`-`P6` prose answering what was tested, result, and decision across `Tabel 4`-`15`.)
- [x] Describe environment and exact configuration. (`docs/DRAFT_REPORT.{md,docx,pdf}` `§3.4.5` & `§3.5`, `Tabel 13` `highway-v0` vs `highway-fast-v0` parameter comparison in `P5`, split `Tabel 14` speed and `Tabel 15` outcome tables with `10,35x`/`11,16x` speedup, concise `§3.5` referring back to `P5`, and raw unannotated live `highway-fast-v0` capture `Gambar 3`.)
- [x] Describe software/hardware and versions. (`docs/DRAFT_REPORT.{md,docx,pdf}` `§3.2` command-line overview leading into primary Ubuntu RTX 3050 PC hardware `Tabel 1` (`OMP_NUM_THREADS = 1`, `MKL_NUM_THREADS = 1`) and one-library-per-row `requirements-lock.txt` inventory `Tabel 2` with vertically merged categories.)
- [x] Describe DQN/PPO implementations. (`docs/DRAFT_REPORT.{md,docx,pdf}` `§3.6`, plain-first SB3 `2.9.2` vanilla 1-step DQN vs clipped PPO on `n_envs=4` CPU plus `Tabel 16` and `Tabel 17` moved into `§3.6`.)
- [x] Describe original reward and PBRS formulation. (`docs/DRAFT_REPORT.{md,docx,pdf}` `§3.4.3` & `§3.7`, plain-language `HighwayEnv` original reward weights, canonical PBRS equations + symbol list with English `*discount factor*`, `speed_headway_exp` intuition + `Tabel 18` constants, `Gambar 2` `Agen RL` <-> `PBRS Wrapper` <-> `HighwayEnv` loop introduced in `P3` and referenced in `§3.7.2`, terminal `Phi=0` vs truncation bootstrapping, and partial-observability caveats.)
- [x] Describe fixed hyperparameter procedure. (`docs/DRAFT_REPORT.{md,docx,pdf}` `§3.4.2` `Tabel 6`-`9` with `SD` and lane-change columns explaining `DQN T3` & `PPO T2` selection, plus `§3.6` `Tabel 16`-`17` comparing SB3 defaults vs frozen `Fixed` configs, `E01 = E02`, `E05 = E06`.)
- [-] Describe Optuna search procedure. (Interim Pass 1-3 sync `2026-12-07` updated `§1.4`, `§3.4.4`, `§3.8`, `Tabel 19`, and `Tabel 20` in `docs/DRAFT_REPORT.{md,docx,pdf}` to enacted Pass 3 settings: `30 trials`, `train_seeds = [200, 201]`, `warmup = 60%` (`15k`), `gradient_steps = 1`, `train_freq {1; 2; 4}`, PPO `ent_coef >= 1e-3`, `hpo_study_id`/`best_trial_id` auto-inheritance, and `--n-trials` duration/trial accounting; remains `[-]` pending Pass 4 `R4-01` `P4v2` table numbers.)
- [-] Describe seeds, training budget, checkpoints, and evaluation. (Interim Pass 1-3 sync `2026-12-07` updated `§3.9` and `Tabel 21` in `docs/DRAFT_REPORT.{md,docx,pdf}` to split disjoint `eval_seeds = 5000-5019` and `final_eval_seeds = 6000-6029`, note `100-103` from `100-109`, report `22.0M` nominal / `22.11M` actual env steps with `43.8-51.0 h` `2`-parallel / `61.0-71.0 h` solo runtime across 4 batches; remains `[-]` pending Pass 4 `R4-02` `P6v2` integration summary in `§3.4.6`.)
- [-] Describe metrics and statistical analysis. (Interim Pass 1-3 sync `2026-12-07` updated `§3.10` and `Tabel 22` in `docs/DRAFT_REPORT.{md,docx,pdf}` to enacted `tau_R >= 23,0` (`22,5` fallback), `90.000` AUC span, `6000-6029` final eval, `seed = 42` independent-group percentile bootstrap IQM CIs, and `Rumusan Masalah 1`-`4` replacing dangling `§2.2.11` / `Hipotesis 1`-`4` references.)
- [x] Include a reproducible workflow diagram. (`variation_d_two_level_architecture.png` as `Gambar 1` in `§3.1`, `ch3_pbrs_architecture.png` as `Gambar 2` in `§3.4.3`, and `ch3_highway_fast_env.png` as `Gambar 3` in `§3.5`; Pass 1 `P1-23` prose alignment to the two-level workflow architecture applied across `docs/DRAFT_REPORT.{md,docx,pdf}` on `2026-12-07`.)
- [-] Ensure every statement matches the frozen protocol actually executed. (Interim Pass 1-3 sync `2026-12-07` aligned `docs/DRAFT_REPORT.{md,docx,pdf}` (`CANONICAL` removed, `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` synced across `§1.6`/TOC/heading, `Tabel 8`-`9` 6-col `SD Return` + `P1-13` `P2` parity disclosure, `Tabel 16` `n_steps`/`tau` rows, `Tabel 18` `(0,0; 0,5]`, `P5` `457,4 h` / `10.240`-step note, `P6` `47` -> `53` tests, `50/50` TOC parity, `0` `<w:shd>` across `22` tables, `65/65` APA); remains `[-]` until Pass 4 desktop `pilot_v2/` reruns update `P4v2`/`P6v2` pilot data.)

### Stage 6.4 — Chapter IV

- [ ] Present experiment execution summary.
- [ ] Present descriptive results.
- [ ] Present learning curves.
- [ ] Present performance and safety results.
- [ ] Present learning efficiency and stability.
- [ ] Present statistical/factorial analysis.
- [ ] Discuss unexpected outcomes and limitations.
- [ ] Ensure every table/figure is referenced and explained.

### Stage 6.5 — Chapter V and final quality assurance

- [ ] Answer each research question.
- [N/A] State which hypotheses were supported, unsupported, or inconclusive. (Marked N/A 2026-12-06 per Axel's `P1-05` decision to exclude formal working hypotheses; Chapter V answers `RQ0`-`RQ4` and the four factorial contrasts directly.)
- [ ] Distinguish evidence from speculation.
- [ ] State limitations and threats to validity.
- [ ] Provide future-work recommendations.
- [ ] Verify all citations and references.
- [ ] Verify formatting against the college guide.
- [ ] Verify figure/table numbering and captions.
- [ ] Proofread using `AUTHOR_WRITING_STYLE.md`.
- [ ] Preserve final source files and reproducibility artifacts. (Includes preparing `LAMPIRAN` source code listings and a lightweight visual policy-replay presentation aid for final sidang demo alongside pure CLI experimental runs.)
- [ ] Obtain final researcher approval.

**Exit gate:** Final thesis is internally consistent, evidence-backed, formatted, and approved for submission.

---

# Post-Submission Review & Execution Roadmap

These six passes govern post-submission review, experimental validation, technical auditing, pilot synchronization, presentation preparation, and learning-tool development after the December 4, 2026 UAS submission. Passes 1-6 are review and preparation workstreams. They do not replace or renumber Phases 0-6, and earlier `[x]` tasks in Phases 0-4 and Stages 6.1-6.3 may be reopened whenever audit evidence invalidates a prior completion claim.

### Authoritative document references (verified 2026-12-06)

| Document role | Authoritative file path(s) | Verified state and handling rule |
|---|---|---|
| **Submitted UAS (immutable historical reference)** | `docs/UAS_Edgi Axel_2023130007.docx` | `1,094,234` bytes (`SHA-256: 002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`), currently untracked in Git. Historical record for the December 4, 2026 submission; never modify or replace it. |
| **Revised working draft** | `docs/DRAFT_REPORT.md` (`132,023` bytes, `SHA-256: 2daf4c2fc0b868c6...`) and exports `docs/DRAFT_REPORT.docx` (`1,040,726` bytes, `SHA-256: c578b49194841eab...`), `docs/DRAFT_REPORT.pdf` (`77` A4 pages, `1,179,346` bytes, `SHA-256: e41a5e10c61bfc37...`) | Synced on `2026-12-07` to all Pass 1-3 updates (`P1-01`..`P1-24` with Axel's overrides, `M2-01`..`M2-07`, `T3-01`..`T3-10`, plus `P1-13` `P2` checkpoint-parity note; `50/50` TOC entries match PDF pages, dynamic Roman footers `iii`/`iv` intact, `65/65` APA ordering/bijection in both `.md` and `.docx`, `0` `<w:shd>` tags across all `22` tables). Keeps Axel's submitted UAS section/table structure while excluding formal hypotheses (`P1-05`) and `IV`/`DV`/`CV` tables (`P1-06`). Pass 4 `pilot_v2/` (`P4v2`/`P6v2`) table updates remain pending desktop runs. |
| **Authoritative technical specifications** | `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `docs/LITERATURE.md`, `AGENTS.md` | Governance, research design, bibliography, and experimental protocol specifications. Keep synchronized after Axel approves any change. |

Repository state note (`2026-12-06`): Axel confirmed that `docs/DRAFT_REPORT_SUBMIT_REVISED.docx` (December 4) was renamed to `docs/DRAFT_REPORT.docx` after the last December 4 revision (and the corresponding intermediate `.pdf` removed), while `docs/UAS_Edgi Axel_2023130007.docx` is the actually submitted UAS file. `docs/DRAFT_REPORT_ORIGINAL.{md,docx,pdf}` remain deleted in the working tree (`git status: D`, recoverable from commit `84e520d` and tag `backup/pre-phase0-cleanup`).

### Governance rules, dependencies, and bridge to Phases 5 and 6

1. Axel remains the researcher and final decision-maker.
2. Do not silently change the approved research methodology.
3. Document the supporting reason and evidence for every methodological or configuration change.
4. Preserve historical documents, configurations, pilot results, and experiment outputs.
5. Reopen earlier milestones when new evidence invalidates a prior completion claim.
6. Keep `docs/UAS_Edgi Axel_2023130007.docx` immutable.
7. Keep authoritative research and experiment specifications synchronized.
8. Record meaningful changes in `docs/CHANGELOG.md`.
9. Update `docs/MILESTONES.md` with progress, blockers, evidence, and the next expected action.
10. Do not launch the Phase 5 main experiment until Axel reviews and approves the technical and methodological gates.

**Dependency order and phase integration:** Pass 1 begins first. Pass 2 builds on Pass 1 findings. Pass 3 audits the source code, configurations, and installed libraries. Pass 4 responds to confirmed code or configuration changes with the minimum necessary pilot reruns. Pass 5 (presentation preparation) may overlap with Passes 1-4 while excluding unverified claims or extra methodological scope. Pass 6 (interactive HTML learning app) uses the finalized research and technical explanations from Passes 1-5. Passes 1-4 gate **Phase 5 Stage 5.1 (Pre-run freeze)** and controlled batch execution (**Stages 5.2-5.5**). Pass 1's final-thesis correction list, Pass 5's presentation clarifications, and Phase 5's results feed **Phase 6 (Stages 6.1-6.5)** thesis completion.

## Pass 1: Submitted document consistency audit

**Status:** [x] Complete (2026-12-06; approved by Axel with explicit overrides)  
**Objective:** Audit `docs/UAS_Edgi Axel_2023130007.docx` against `docs/DRAFT_REPORT.{md,docx,pdf}` and authoritative specifications (`RESEARCH.md`, `EXPERIMENT.md`, `LITERATURE.md`) to identify contradictions, missing explanations, numerical mismatches, and methodological weaknesses without modifying the submitted UAS.

- [x] Extract and map the contents of `docs/UAS_Edgi Axel_2023130007.docx` section by section without modifying the file. (Extracted `337` body paragraphs/SDTs, `22` tables, `4` media images, `6` footers, and `65` bibliography rows; post-edit `SHA-256` unchanged at `002a510a6e1215db6009c08e64d4ada0f1b62a6479a29f41cf79add9c481217b`.)
- [x] Compare the submitted UAS against `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, and `docs/LITERATURE.md`, evaluating working-draft additions critically rather than assuming all edits should stay. (`138`-line structural diff vs `DRAFT_REPORT.docx` plus source/spec audit caught working-draft errors in `P1-05`, `P1-20`, and `P1-24`, plus `EXPERIMENT.md` drift in `P1-18` and `P1-20`.)
- [x] Inspect research title, objectives, research questions, and scope across submitted and authoritative documents. (Logged `P1-01`, `P1-02`, `P1-04`, `P1-05`.)
- [x] Inspect research variables and experimental factors. (Logged `P1-01`, `P1-06`.)
- [x] Inspect the 2x2x2 factorial design and its eight conditions (`E01`-`E08`). (Verified `Tabel 3` `E01`-`E08`, seed unit of analysis, and A2C/environment exclusions; logged `P1-06`.)
- [x] Inspect DQN and PPO configurations. (Verified against `configs/algorithms/*.yaml`; logged `P1-07`, `P1-08`.)
- [x] Inspect original reward and PBRS implementation descriptions. (Verified `§3.7.1`-`§3.7.2` against `EXPERIMENT.md` §3 and `src/rewards/pbrs.py`; logged `P1-10`.)
- [x] Inspect the `speed_headway_exp` potential function and mathematical formulation. (Audited `§3.7.3` prose and `Tabel 18` against `src/rewards/pbrs.py:14-53`; logged `P1-09`.)
- [x] Inspect `gamma` and `gamma_shaping` values and their roles. (Verified `gamma = 0.95` Fixed alignment and `src/hpo.py:486` dynamic `gamma_shaping` binding in `E04`/`E08`.)
- [x] Inspect fixed hyperparameters versus Optuna search spaces. (Audited `Tabel 16`-`20` and `§3.8` `[461-470]` against `configs/main/hpo_*.yaml` and `src/hpo.py`; logged `P1-08`, `P1-11`, `P1-12`.)
- [x] Inspect pilot descriptions (`P1`-`P6`) and numerical results. (Cross-checked `Tabel 4`-`15` and `§3.4.1`-`§3.4.6` against `results/processed/pilot/` CSV/JSON outputs; logged `P1-10`, `P1-13`, `P1-14`, `P1-15`, `P1-16`.)
- [x] Inspect training timesteps, evaluation frequency, seeds, and trial counts. (Audited `§3.8`-`§3.9` and `Tabel 21` against `experiment_matrix.yaml`; logged `P1-17`.)
- [x] Inspect performance and safety metrics. (Audited `§3.10` and `Tabel 22` against `src/evaluation/analysis.py`; logged `P1-18`, `P1-19`.)
- [x] Inspect the statistical analysis methodology. (Audited `§2.1.2` and `§3.10` against `src/evaluation/analysis.py:37-160`, `RESEARCH.md` §4.5, and `EXPERIMENT.md` §7.4; logged `P1-20`.)
- [x] Inspect hardware and software specifications. (Audited `§2.3.1` and `Tabel 1`-`2` against `requirements-lock.txt` and `EXPERIMENT.md` §2.1; logged `P1-21`.)
- [x] Inspect runtime estimates and computational feasibility claims. (Audited `§3.4.5` `[398]` and `§3.9` `[478]` against `p5_comparison_summary.json` and `EXPERIMENT.md` §2.4; logged `P1-22`.)
- [x] Inspect figures, diagrams, tables, citations, and references. (Audited `4` embedded images, `Gambar 1`-`3`, `Tabel 1`-`22`, `DAFTAR ISI`, `footer5.xml`, and `65/65` `DAFTAR PUSTAKA` bijection; logged `P1-03`, `P1-23`, `P1-24`.)
- [x] Log every discrepancy in a structured register containing: (1) location in the submitted document, (2) submitted document text, (3) authoritative documentation or implementation state, (4) why the difference matters, (5) classification (genuine contradiction, incomplete explanation, harmless editorial difference, or unresolved decision), and (6) recommended correction or presentation clarification. (Recorded all `24` findings `P1-01` to `P1-24` in the Pass 1 Discrepancy Register below.)
- [x] Separate items requiring correction in the final thesis manuscript from items needing only oral clarification during the presentation, without silently rewriting the methodology. (Documented in `Pass 1 separated action lists` below.)
- [x] Reopen affected tasks in Phases 0-4 or Stages 6.1-6.3 wherever Pass 1 evidence invalidates an earlier completion claim. (Reopened Stage 0.1, Stage 0.2, Stage 0.5, Stage 4.6 / Exit gate, Stage 6.2, and Stage 6.3 tasks.)
- [x] **Pass 1 exit gate:** Approved by Axel on 2026-12-06 ("For all P1, do as recommended" with explicit overrides: `P1-01` keep exact submitted UAS title without `CANONICAL` or Fixed/Optuna HPO; `P1-02` fill front-matter blanks after final print in Stage 6.5; `P1-04` lock Chapter III title to `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`; `P1-05` do not add formal working hypotheses `H1`-`H4`; `P1-06` do not add `IV`/`DV`/`CV` variable summary tables; keep submitted UAS section/table structure while syncing final thesis content through Chapter V to validated experiments).

**Exit criteria:** Documented discrepancy register and an Axel-approved correction and clarification plan.

### Pass 1 discrepancy register (`P1-01` to `P1-24`, audited `2026-12-06`)

| ID | Submitted UAS location | Submitted UAS text | Authoritative doc or code state | Why it matters | Classification | Recommended action |
|---|---|---|---|---|---|---|
| `P1-01` | Cover `[0]`, Lembar Pengesahan `[31]` | Title: `EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV` (omits `CANONICAL` and HPO). | `DRAFT_REPORT.md` L1 includes `CANONICAL`; `RESEARCH.md` §1 working topic explicitly includes fixed vs Optuna HPO and leaves final title open for advisor confirmation. | Title omits the third factorial factor (HPO) and differs from `DRAFT_REPORT.md` wording. | Unresolved decision | Thesis correction (after advisor sign-off) + Presentation clarification: keep submitted title on cover slide and state canonical PBRS + Fixed vs Optuna HPO on opening slide. |
| `P1-02` | Front matter `FM[28,46,63,65-86]`, `SDT[87]` | `SURAT PERNYATAAN BEBAS PLAGIAT` has `7` blank underscore fields; cover/approval year says `2027`; `ABSTRAK`, `KATA PENGANTAR`, `DAFTAR GAMBAR`, `DAFTAR TABEL`, `DAFTAR SIMBOL` omitted. | `DRAFT_REPORT.md` holds placeholders for omitted lists; `THESIS_GUIDE_2025.md` requires complete front matter for final binding. | Acceptable for UAS proposal submission, incomplete for final thesis binding. | Incomplete explanation | Thesis correction: fill all front-matter forms, confirm `2027` year, and populate all lists after Chapters IV-V. |
| `P1-03` | `DAFTAR ISI` (`SDT[87]`), `word/footer5.xml` | TOC omits `BAB I`-`III` and `DAFTAR PUSTAKA`, merges `2.2.10Evaluasi Kinerja, Efisiensi, Stabilitas...` (missing space and `Sampel`), has stale page numbers (`3.10` at p. `57` vs `DRAFT_REPORT.docx` p. `46`), and `footer5.xml` hardcodes static `iii` on both TOC pages. | `DRAFT_REPORT.docx` rebuilt `footer5.xml` with dynamic `PAGE` (`iii`, `iv`) and full 50-entry TOC matching rendered pages. | Visible pagination and navigation error in the submitted DOCX. | Genuine contradiction | Thesis correction: regenerate TOC and dynamic Roman footers cleanly in final build (no slide change needed). |
| `P1-04` | `§1.6` `[139]` vs Chapter III title `[288]` | `§1.6` calls Chapter III `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`, whereas heading `[288]` is `BAB III METODOLOGI PENELITIAN`. | `DRAFT_REPORT.md` L136 and `RESEARCH.md` §8 use the longer title; `DRAFT_REPORT.docx` aligned both `§1.6` and `[288]` to `BAB III METODOLOGI PENELITIAN`. | Direct internal contradiction inside the submitted UAS. | Genuine contradiction | Thesis correction: confirm final Bab III title with advisor and match `§1.6`, TOC, and Bab III heading identically. |
| `P1-05` | `§1.6` `[137,146]`, `§2.2.11` `[244-249]`, `§3.10` `[491-495]` | `§2.2.11` stops after two research gaps with zero working hypotheses (`H1`-`H4`); `§1.6` (`BAB V`) omits hypotheses; `§3.10` lists four plain questions. | `RESEARCH.md` §§4.4-4.5 and `DRAFT_REPORT.md` `§2.2.11` (L238-251) define two-sided `H1`-`H4`. Working-draft bug: `DRAFT_REPORT.docx` `§3.10` cites `"empat hipotesis kerja dari Subbab 2.2.11"` even though `§2.2.11` in `DRAFT_REPORT.docx` contains zero hypotheses. | UAS omits hypotheses specified in `RESEARCH.md`, while `DRAFT_REPORT.docx` introduced a dangling cross-reference to nonexistent `§2.2.11` hypotheses. | Genuine contradiction / Unresolved decision | Thesis correction + Working-draft fix + Presentation clarification: Axel decides whether to restore `H1`-`H4` in `§2.2.11` and `§1.6` (and repair `DRAFT_REPORT.docx` `§2.2.11`/`§3.10` mismatch); present the four planned factorial comparisons neutrally in slides. |
| `P1-06` | `BAB III` intro `[289]`, `§3.3` `[311-319]` | `§3.3` describes `IV`/`DV`/`CV` in prose without a variable summary table (`Tabel 4` removed); `[289]` omits contrast against Waterfall/Scrum/CRISP-DM. | `EXPERIMENT.md` §1.1 tabulates `IV`/`DV`/`CV`; `MILESTONES.md` Stage 6.3 records intentional removal of `Tabel 4`; `DRAFT_REPORT.docx` `[289]` adds Waterfall/Scrum/CRISP-DM distinction. | Deliberate simplification, though STMIK LIKMI examiners often ask why no SDLC/UML/ERD appears. | Harmless editorial difference | Presentation clarification: explain in Methodology slide why comparative RL design replaces Waterfall/Scrum/UI modeling; optionally keep `[289]` sentence in final thesis. |
| `P1-07` | `§3.6` `Tabel 16` | Lists 13 DQN parameters and omits `tau = 1.0` and `n_steps = 1` (new in `SB3 2.9.2`). | `configs/algorithms/dqn_{sb3_default,fixed}.yaml` and `EXPERIMENT.md` §4 explicitly declare `tau: 1.0` and `n_steps: 1`. | Minor reproducibility gap when cross-checking `Tabel 16` against YAML configs. | Incomplete explanation | Thesis correction: add `tau = 1.0` and `n_steps = 1` rows to `Tabel 16` in final thesis. |
| `P1-08` | `§3.6` `Tabel 16`, `§3.8` `[461, 466]` | Fixed DQN uses `gradient_steps = 1` (`train_freq = 1`, UTD `0.25`), while `§3.8` `[466]` discloses Optuna DQN locks `gradient_steps = 4` across `train_freq in {1, 4, 8}` (UTD `1.00`, `0.25`, `0.125`). | Verified in `configs/algorithms/dqn_fixed.yaml` (`gradient_steps: 1`) and `src/hpo.py:295` (`"gradient_steps": int(n_envs)`). Open decision `1B`. | If Optuna picks `train_freq = 1`, Optuna DQN executes 4x more gradient updates per step than Fixed DQN, confounding HPO with compute intensity. | Unresolved decision | Presentation clarification + Pass 2/3 resolution: disclose transparently as an audited pre-Phase-5 fairness item; finalize decision `1B` before Phase 5 freeze. |
| `P1-09` | `§3.7.3` `[440]`, `Tabel 18` | Describes `speed_headway_exp` in 3 prose sentences without equations or inverse-scaling formulas; `Tabel 18` states range `[0, 0,5]`. | `src/rewards/pbrs.py:14-53`, `EXPERIMENT.md` §3.2, `DRAFT_REPORT.md` L619-642, and `DRAFT_REPORT.docx` give exact equations (`vx, vy, v_ego, phi_speed, dx, dy, I_front, d_front, phi_headway, Phi`) and strict non-terminal range `(0,0; 0,5]`. | Readers cannot reproduce `speed_headway_exp` from the submitted UAS alone; non-terminal `Phi > 0` strictly since `phi_speed >= exp(-18)`. | Incomplete explanation | Thesis correction + Presentation clarification: keep full code-verified equations and `(0,0; 0,5]` bound in final thesis; keep a concise visual breakdown ready for Q&A. |
| `P1-10` | `§3.4.3` `[370]` | Cites only episode-level `abs(ep_f_shaping) / abs(ep_r_env)` (`4,37%-4,44%` DQN, `2,93%-2,95%` PPO) to show shaping does not dominate `r_env`. | `results/processed/pilot/p3/diag_*.json`, `DRAFT_REPORT.md`, and `DRAFT_REPORT.docx` explain PBRS telescoping cancellation in episode sums and report step-level `f_shaping` SD (`0.0254-0.0290` DQN; `0.0194-0.0195` PPO) and extremes (`-0.204` to `+0.128` DQN; `-0.126` to `+0.023` PPO). | Episode totals hide step-level shaping amplitude due to telescoping. | Incomplete explanation | Thesis correction + Presentation clarification: retain telescoping explanation and step-level P3 diagnostics in final thesis and examiner Q&A. |
| `P1-11` | `§3.8` `Tabel 19` (`R03`) vs `[464]` | `Tabel 19` lists DQN Optuna `buffer_size` as `{50.000; 100.000; 200.000}`, whereas paragraph `[464]` directly below states `E03`/`E04` was already corrected to `{10.000; 20.000; 50.000}`. | `configs/main/hpo_e03_dqn_orig.yaml:31`, `hpo_e04_dqn_pbrs.yaml:31`, `EXPERIMENT.md` L239, `DRAFT_REPORT.md` L676, and `DRAFT_REPORT.docx` `Tabel 19` all use `{10.000; 20.000; 50.000}` (Pilot P4 configs keep `{50.000; 100.000; 200.000}`). | Direct self-contradiction inside the same section of the submitted UAS. | Genuine contradiction | Thesis correction + Presentation clarification: keep `{10.000; 20.000; 50.000}` in `Tabel 19` (noting Pilot P4 history) and clarify the `Tabel 19` typo verbally if asked. |
| `P1-12` | `§3.8` `[468, 470]` | Discloses `exploration_fraction` 4x horizon scaling (`25k` vs `100k`), `learning_starts = 5.000` disadvantage under `10k`-step `MedianPruner`, and single `seed 200` without resolving them. | Matches `configs/main/hpo_*.yaml` and open decision `1C` in `MILESTONES.md`. | Impacts HPO-to-main schedule transfer and survival of `learning_starts = 5000` trials. | Unresolved decision | Presentation clarification + Pass 2/3 resolution: explain as documented bounded-HPO trade-offs; settle `1C` before Phase 5 freeze. |
| `P1-13` | `§3.4.2` `Tabel 8` (`R02-R03`) | Reports `DQN T2`: return `19,35`, crash `36,7%`, success `63,3%`, lane changes `2,27`; `DQN T3`: `19,85`, `16,7%`, `83,3%`, `0,50`. | `results/processed/pilot/leg_a/per_condition_summary.csv` (pre-P6-fix `eval_summary.csv` before final `self.train()`) gives `T2 = 19.346 / 36.7% / 63.3%`, `T3 = 19.851 / 16.7% / 83.3%`; `results/processed/pilot/p2/behavior_*.json` (saved `checkpoints/final` after final `self.train()`, source of `2.27`/`0.50` lane changes) gives `T2 = 20.324 / 23.3% / 76.7%`, `T3 = 19.964 / 16.7% / 83.3%`. | Mixes pre-final-`train()` returns/crashes with post-final-`train()` lane changes in one table; on saved final checkpoints `T2` had slightly higher return (`20.32` vs `19.96`), though `T3` still won clearly on safety (`16.7%` vs `23.3%` crash) and calmer lane changes (`0.50` vs `2.27`). | Genuine contradiction | Thesis correction + Pass 4 review + Presentation clarification: document mixed-source provenance (caused by pre-P6 callback bug), verify P2 checkpoint reconciliation in Pass 4, and emphasize in slides that `DQN T3` won on lower crashes and lane-change stability under both evaluations. |
| `P1-14` | `§3.4.2` `Tabel 8`, `Tabel 9`, `[358]` | `Tabel 8` and `Tabel 9` omit `SD Return` columns, yet `[358]` cites `SD = 0,87` (PPO T3) and `SD = 0,35` (PPO T2) as if shown in `Tabel 9` (and omits DQN T2 `SD = 2.42` vs T3 `SD = 3.73`). | `DRAFT_REPORT.md` `Tabel 8-9` (L425, L433) include `*SD Return*` matching `leg_a/per_condition_summary.csv` (`DQN T3` `SD = 3.73` reflects seed `100` `15.54` vs seeds `101-102` `22.05`/`21.97`). | Prose cites metrics absent from the referenced table and hides DQN T3's 3-seed dispersion. | Incomplete explanation | Thesis correction: restore `SD Return` column in `Tabel 8` and `Tabel 9` and describe DQN T3's bimodal 3-seed spread transparently. |
| `P1-15` | `§3.4.4` `Tabel 12`, `§3.4.5` `Tabel 14`, `§3.4.6` `[403]` | `Tabel 12` merges completed/pruned into `5/0`, `4/1`; `Tabel 14` lists nominal PPO `steps/s` (`61,07` / `5,47` using `10,000` steps) without noting actual `10,240`-step rollout alignment (`62.53` / `5.60`); `[403]` cites `47 uji otomatis pada tahap tersebut`. | `p5_comparison_summary.json` and `EXPERIMENT.md` §2.4 record both nominal and actual PPO `steps/s`; `47` tests was accurate at P6 (`2026-12-01`) before test #48 (`test_bootstrap_contrast_and_did_ci_calculations`) was added on `2026-12-02`. | Minor technical precision gap on PPO rollout multiples (`10,240` vs `10,000`) and evolving test count (`47` -> `48`). | Harmless editorial difference | Thesis correction + Presentation clarification: add a footnote in `Tabel 14` distinguishing nominal vs actual `10,240`-step PPO throughput and update test count after Pass 3/4. |
| `P1-16` | `§3.4.6` `[403]` | States after Pilot P6 that `"seluruh konfigurasi dan pipeline eksperimen resmi dikunci untuk masuk ke fase eksperimen utama"`. | `§3.8` `[464]` reports post-P6 `buffer_size` edits (`2026-12-04`) and `[466]` flags `gradient_steps` for pre-main alignment; `MILESTONES.md` keeps Phase 5 Stage 5.1 freeze open until Passes 1-4 complete. | Overstates freeze finality and contradicts `§3.8` in the same document. | Genuine contradiction | Thesis correction + Presentation clarification: frame P6 as end-to-end pipeline integration validation rather than irreversible final freeze. |
| `P1-17` | `§3.9` `[473, 475, 480]`, `Tabel 21` | `[473]` claims `"enam kelompok seed dipisahkan secara ketat seperti pada Tabel 21"`; `Tabel 21` omits periodic eval seeds (`5000-5019`), while `[480]` uses `5000-5019` (a subset of final eval `5000-5029`). Also `Tabel 21` lists `100-103` (`4` used) vs `experiment_matrix.yaml` `pilot: [100..109]` (`10` reserved). | `DRAFT_REPORT.md` and `DRAFT_REPORT.docx` add the `5000-5019` row and read-only subset disclosure; splitting periodic vs final eval seeds remains open decision `1D`. | Claiming strict separation across all groups while reusing `5000-5019` inside `5000-5029` is inaccurate without explicit subset disclosure or seed splitting. | Genuine contradiction / Unresolved decision | Thesis correction + Presentation clarification: include periodic eval row and read-only disclosure (or updated disjoint seeds if Axel approves `1D`), and note `100-103` used from reserved `100-109`. |
| `P1-18` | `§3.10` `Tabel 22` (`R10`) | Defines `Normalized AUC` as area under the learning curve divided by `100.000` steps. (`EXPERIMENT.md` §7.3 L295 also says `0..T_train divided by T_train`.) | `src/evaluation/analysis.py:250-251` divides `np.trapezoid(returns, steps)` by `steps[-1] - steps[0] = 100,000 - 10,000 = 90,000`. `DRAFT_REPORT.{md,docx}` fixed `Tabel 22` to `90.000`, but `EXPERIMENT.md` §7.3 was not updated. | Direct 10% formula mismatch between UAS / `EXPERIMENT.md` and actual code. | Genuine contradiction | Thesis correction + `EXPERIMENT.md` §7.3 sync + Presentation clarification: align prose to `90,000`-step `[10,000, 100,000]` span (unless Pass 3 adds a `step=0` eval anchor). |
| `P1-19` | `§3.10` `Tabel 22` (`R11`), `[490]` vs `§3.7.1` `[424]` | `§3.7.1` `[424]` proves pure `SLOWER` (`20,03 m/s`, `0,0%` crash) yields `mean raw return = 20,77-21,32` (theoretical right-lane floor `22,0`), yet `§3.10` keeps `tau_R >= 20,0` and `tau_c <= 0,10` with zero caveat. | `DRAFT_REPORT.{md,docx}` `§3.10` adds the passive-`SLOWER` flaw and notes raising `tau_R` above `22.02` (e.g., `>= 23.0`) or adding minimum speed; open decision `1A`. | Passive non-overtaking policies pass `tau_R = 20.0` trivially, weakening learning-efficiency discrimination. | Genuine contradiction / Unresolved decision | Presentation clarification + Thesis correction (after `1A` decision): proactively explain co-reporting `weighted average speed` and lane-change rate alongside `1A` pre-Phase-5 threshold review. |
| `P1-20` | `§2.1.2` `[181]`, `§3.10` `Tabel 22` (`R15`) & `[497]` | `§2.1.2` calls the CI method `"bootstrap berstratifikasi"` (stratified bootstrap); `§3.10` omits whether cross-cell contrast/DiD bootstrap is paired or unpaired and omits RNG seed. | `src/evaluation/analysis.py:37-160` implements single-task non-parametric percentile bootstrap (not multi-task stratified bootstrap), uses unpaired cross-cell resampling (contradicting `RESEARCH.md` §4.5 `"paired/matched"`), and defaults to `seed = 0` (contradicting `DRAFT_REPORT.{md,docx}` `§3.10`/`Tabel 22` which erroneously claim `seed = 42`). `EXPERIMENT.md` §7.4 also retains `"Stratified"`. | Misaligns statistical terminology (`stratified` vs `percentile`, `paired` vs `unpaired`) and introduces a factual RNG seed error (`42` vs `0`) in the working drafts. | Genuine contradiction | Thesis correction + Working-draft & Spec fix + Presentation clarification: remove "stratified" on single-task `highway-fast-v0`, reconcile paired vs unpaired between `RESEARCH.md` §4.5 and `analysis.py` (Pass 3), fix wrong `seed = 42` in `DRAFT_REPORT.{md,docx}` (or pass `seed = 42` in code), and describe as 10,000-resample percentile bootstrap in slides. |
| `P1-21` | `§2.3.1` `[255]` vs `§3.2` `Tabel 2` | `§2.3.1` writes `PyTorch 2.15.0`, whereas `Tabel 2` writes `2.15.0+cu132`. | Live `.venv` wheel is `2.15.0+cu132`, whereas `requirements-lock.txt` pins `torch==2.15.0` without local `+cu132` suffix. | Minor version-tag mismatch between prose, table, and lockfile. | Harmless editorial difference | Thesis correction: standardize version string across `§2.3.1`, `Tabel 2`, and Pass 3 lockfile audit. |
| `P1-22` | `§3.4.5` `[398]`, `§3.9` `[478]` | `§3.9` gives `42,4 sampai 45,0 jam` without stating it is 2-parallel wall-clock (`~84.7 h` sequential); `§3.4.5` compares against `136,4 hingga 228,6 jam eksekusi paralel` for `highway-v0` `"dengan jumlah seed yang lebih kecil"` without specifying `N = 5-10` and `20`-trial HPO. | `EXPERIMENT.md` §2.4 breaks down sequential vs 2-parallel hours for `N=20, 40-trial` (`highway-fast-v0`) vs `N=5-10, 20-trial` (`highway-v0`), plus `~681.7 h` pre-pilot single-env `IDLE` bound (`§2.3`). | Mixing non-equivalent budgets (`N=20/40-trial` vs `N=5-10/20-trial`) and omitting parallel worker count invites examiner confusion on feasibility math. | Incomplete explanation | Pass 2 recalculation + Thesis correction + Presentation clarification: recalculate apples-to-apples wall-clock vs sequential CPU hours in Pass 2 and state worker/seed/trial assumptions explicitly in slides and final thesis. |
| `P1-23` | `§3.1` `[294-297]` & `word/media/image4.png`, `Tabel 4` caption | Embedded `Gambar 1` (`image4.png`, `2048x1445`) accurately shows `variation_d_two_level_architecture.png` (`E01`-`E08` parallel), while `[294]`/`[297]` prose still describes it as a linear chronological sequence; `Tabel 4` caption uses `dan` vs `DRAFT_REPORT` `Melawan`. All `3` figures and `22` tables are cross-referenced. | `DRAFT_REPORT.md` L287 embeds `variation_d_two_level_architecture.png`; `MILESTONES.md` Stage 6.3 L589 previously pointed to old `ch3_experiment_workflow.png`. | Minor caption/prose polish; diagram itself is correct. | Harmless editorial difference | Thesis polish: align `[294]` wording to the two-level parallel matrix architecture cleanly. |
| `P1-24` | `DAFTAR PUSTAKA` (`body[502+]`) | `65/65` citations match in-text (`0` uncited, `0` missing), but contains 3 APA 7th §9.46 ordering errors (`Bécsi` before `Becktepe`, `Huang 2022` before `Huang 2024`, `Mnih 2013/2015` before `Mnih 2016`), 5 incomplete records (`De Moor 2022`, `Henderson 2018`, `Ibrahim 2024`, `Ito 2026`, `Sutton & Barto 2016`), and corpus `[VERIFY]` metadata gaps. | `DRAFT_REPORT.docx` fixed all 3 ordering errors and 5 records; `DRAFT_REPORT.md` still has `Huang (2022)` before `Huang (2024)` (L844-846) and `Mnih (2013/2015)` before `Mnih (2016)` (L876-880). | APA 7th alphabetical sorting and complete publication details are checked during thesis review. | Genuine contradiction / Incomplete explanation | Thesis correction + Working-draft fix: apply all 3 APA sorting fixes (including in `DRAFT_REPORT.md`), 5 verified metadata completions, and final `[VERIFY]` resolution before submission. |

### Pass 1 separated action lists (approved by Axel on 2026-12-06 with overrides)

#### Final-thesis correction list (manuscript, working draft, and specifications)
- `P1-01`: Keep exact submitted UAS Indonesian title (`EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV`) without `CANONICAL` and without Fixed/Optuna HPO; remove `CANONICAL` from `DRAFT_REPORT.md` and sync `RESEARCH.md` §1.
- `P1-02`: Fill `SURAT PERNYATAAN BEBAS PLAGIAT` blanks after final printing/binding (`Stage 6.5`), confirm `2027` year, and populate `ABSTRAK`, `KATA PENGANTAR`, `DAFTAR GAMBAR`, `DAFTAR TABEL`, and `DAFTAR SIMBOL` after Chapters IV-V.
- `P1-03`: Regenerate `DAFTAR ISI` cleanly (all chapters, space in `2.2.10`, updated pages) and use dynamic Roman page numbers (`iii`, `iv`) in `word/footer5.xml`.
- `P1-04`: Lock Chapter III heading to `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` across `§1.6` item 3, `DAFTAR ISI`, Chapter III heading, and `RESEARCH.md` §8.
- `P1-05`: Exclude formal working hypotheses (`H1`-`H4`) across `RESEARCH.md` §4, `DRAFT_REPORT.{md,docx}`, and final Chapters II/III/V; remove the hypothesis block in `DRAFT_REPORT.md` `§2.2.11` and the dangling `DRAFT_REPORT.docx` `§3.10 -> §2.2.11` pointer, framing analysis directly around `RQ0`-`RQ4` and the four factorial contrasts.
- `P1-06`: Keep `IV`/`DV`/`CV` variable summary tables (`Tabel 4`) excluded per Axel's override (`P1-06`), and preserve the submitted UAS section/table structure while syncing final thesis content, equations, and validated numbers through Chapter V.
- `P1-07`: Add `tau = 1.0` and `n_steps = 1` rows to `Tabel 16` (`§3.6`).
- `P1-09`: Retain code-verified `speed_headway_exp` equations (`src/rewards/pbrs.py:14-53`) and `(0,0; 0,5]` non-terminal range (`Tabel 18`) in the final thesis.
- `P1-10`: Retain telescoping explanation and step-level Pilot P3 `f_shaping` diagnostics (`diag_*.json`) in `§3.4.3`.
- `P1-11`: Keep `{10.000; 20.000; 50.000}` in `Tabel 19` (`§3.8`) while recording historical Pilot P4 `{50.000; 100.000; 200.000}` provenance cleanly.
- `P1-13`: Document Pilot P2 `Tabel 8` pre- vs post-final-`train()` evaluation provenance (reconciled in Pass 4).
- `P1-14`: Restore `SD Return` columns in `Tabel 8` and `Tabel 9` (`§3.4.2`) and report `DQN T3`'s 3-seed dispersion accurately.
- `P1-15`: Add nominal vs actual `10,240`-step PPO throughput note in `Tabel 14` (`§3.4.5`) and update the verified test count (`47` -> `48` or post-Pass-3/4 total) in `§3.4.6`.
- `P1-16`: Revise `§3.4.6` wording so P6 reads as pipeline integration validation rather than irreversible final freeze ahead of `§3.8`.
- `P1-17`: Add `5000-5019` periodic evaluation row and disjoint final evaluation seed pool once `M2-05` (`1D`) is settled, plus note `100-103` used from reserved `100-109`.
- `P1-18`: Update `Tabel 22` (`R10`) and `EXPERIMENT.md` §7.3 to match the `90,000`-step `[10,000, 100,000]` `Normalized AUC` span in `src/evaluation/analysis.py:250-251`.
- `P1-19`: Update `§3.10` threshold discussion and `Tabel 22` (`R11`) once Axel approves `M2-01` (`1A`).
- `P1-20`: Remove `"stratified"` on single-task `highway-fast-v0` in `§2.1.2` and `EXPERIMENT.md` §7.4, align `RESEARCH.md` §4.5 to `analysis.py` independent-group resampling, and resolve `seed = 0` vs `seed = 42` in `M2-07`.
- `P1-21`: Standardize `PyTorch` version tags (`2.15.0` vs `2.15.0+cu132`) across `§2.3.1`, `Tabel 2`, and lockfile notes.
- `P1-22`: Replace incomplete runtime comparisons in `§3.4.5` and `§3.9` with Pass 2 recalculated 2-parallel vs true 1-job solo wall-clock hours and apples-to-apples budget assumptions.
- `P1-23`: Polish `§3.1` (`[294]`) prose to match the two-level parallel matrix architecture in `Gambar 1`.
- `P1-24`: Apply all 3 APA 7th §9.46 ordering fixes (`Becktepe` before `Bécsi`, `Huang 2024` before `Huang 2022`, `Mnih 2016` before `Mnih 2013/2015`, including fixing `DRAFT_REPORT.md` L844-846 and L876-880), complete the 5 reference records, and resolve remaining `[VERIFY]` items in `docs/LITERATURE.md`.

#### Presentation clarification list (slides and oral defense; no edit to submitted UAS)
- `P1-01`: Keep the exact submitted UAS title on the cover slide while stating PBRS and Fixed vs Optuna HPO scope cleanly on the opening problem/scope slide.
- `P1-05`: Present `RQ0`-`RQ4` and the four planned factorial comparisons (`PBRS`, `HPO`, `Reward x HPO`, `Algorithm moderation`) neutrally without adding formal hypotheses.
- `P1-06`: Keep `IV`/`DV`/`CV` variable summary tables excluded and explain in the Methodology slide why comparative DRL experimentation replaces Waterfall, Scrum, or UI/ERD software-engineering artifacts.
- `P1-08` & `P1-12`: Explain Fixed vs Optuna DQN `gradient_steps` asymmetry (`1` vs `4`), `exploration_fraction` horizon scaling, `learning_starts = 5000` vs `MedianPruner`, and tuning seed budget as pre-Phase-5 repairs resolved in Passes 2-4.
- `P1-09` & `P1-10`: Keep a concise backup slide or oral explanation covering the `speed_headway_exp` formula, `(0,0; 0,5]` bounds, telescoping cancellation in episode totals, and step-level Pilot P3 `f_shaping` magnitudes.
- `P1-11` & `P1-16`: If examiners spot `{50.000; 100.000; 200.000}` in `Tabel 19` vs `{10.000; 20.000; 50.000}` in `§3.8` prose, clarify that `Tabel 19` held the earlier Pilot P4 choices while `configs/main/hpo_e03`/`e04` already moved to `{10.000; 20.000; 50.000}`, and P6 validated integration rather than locking pre-Phase-5 repairs.
- `P1-13` & `P1-15`: Clarify verbally that `DQN T3` outperformed `T2` on safety and lane-change stability under both pre- and post-final-`train()` evaluations, and distinguish `10,000`-step nominal vs `10,240`-step actual PPO throughput.
- `P1-17` & `P1-19`: Explain periodic vs final evaluation seed handling (`M2-05`) and co-reporting `weighted average speed` and lane-change rate alongside threshold `tau_R` (`M2-01`).
- `P1-18` & `P1-20`: Clarify `Normalized AUC` over the `[10,000, 100,000]` evaluation span (`90,000` width) and present the statistical plan accurately as 10,000-resample non-parametric percentile bootstrap CIs on IQM and difference-in-differences contrasts.
- `P1-22`: State explicitly on the compute/schedule slide that Option B takes `39.6-46.5 h` 2-parallel (`42.5 h` central; `59.2 h` true 1-job solo) on `highway-fast-v0` for `N = 20` and `40`-trial HPO (`46.9 h` 2-parallel under `30 x 2`-seed HPO `M2-03`), versus `~457 h` apples-to-apples 2-parallel on `highway-v0` (`~136-229 h` even at `N = 5-10`, `20`-trial HPO).

## Pass 2: Experimental methodology and feasibility validation

**Status:** [x] Complete (2026-12-06; approved by Axel: "P2 approved, continue as recommended")  
**Objective:** Reassess whether the experimental design in the specifications and working manuscript is logically sound, measurable, reproducible, and practically executable in batches after final-term examinations.

- [x] Review why DQN and PPO are selected and verify the scope boundary excluding A2C. (`RESEARCH.md` §5.1, §§7.5-7.6: off-policy replay TD learning vs on-policy clipped actor-critic isolates asymmetric value-target vs normalized policy-gradient responses to PBRS on `Discrete(5)`; `A2C` excluded strictly for `2 x 2 x 2` budget control with accurate `Huang et al., 2022` non-equivalence caveats.)
- [x] Review why `highway-fast-v0` is selected instead of `highway-v0` and verify generalization limits. (`EXPERIMENT.md` §§2.2, 2.4: source audit proves `5` concurrent differences (`5 Hz` vs `15 Hz`, `3` vs `4` lanes, `20` vs `50` cars, `30 s` vs `40 s`, `1.5` vs `2.0` spacing); `highway-fast-v0` keeps active traffic interaction (`close_following_fraction = 0.346` DQN, `0.187` PPO) at `10.35x`-`11.16x` speedup (`42.5 h` central Option B vs `~457.4 h` apples-to-apples 2-parallel on `highway-v0`), with cross-variant equivalence disclaimed.)
- [x] Review why the study compares Original Reward against PBRS. (`RESEARCH.md` §§2.2, 6.3, 7.7-7.8: tests whether canonical policy-invariant `speed_headway_exp` (`alpha = 0.5`, `bias = 0.0`, `Phi(terminal) = 0`) accelerates, leaves neutral, or hinders finite-budget deep RL without altering `R_env`.)
- [x] Review why Fixed and Optuna hyperparameter strategies are compared and what that contrast establishes. (`RESEARCH.md` §5.2, `EXPERIMENT.md` §5.3: compares pilot manual settings (`E01==E02`, `E05==E06`) against bounded independent TPE optimization (`E03, E04, E07, E08`) on unshaped `R_env`, testing configuration-workflow dependency rather than global optimality; flagged DQN `gradient_steps` UTD confound in `M2-02`.)
- [x] Verify whether the eight experimental conditions (`E01`-`E08`) directly answer `RQ0`-`RQ4` and test `H1`-`H4`. (Aligned with Axel's `P1-05` override in `RESEARCH.md` §4: formal `H1`-`H4` hypothesis blocks removed; `E01`-`E08` answer `RQ0`-`RQ4` and `RO1`-`RO4` directly via main shifts and difference-in-differences contrasts.)
- [x] Verify whether the evaluation metrics measure the intended outcomes (including the passive `SLOWER` return floor relative to `tau_R`). (`EXPERIMENT.md` §7: unshaped return, step-weighted speed, and mutually exclusive crash/offroad/success outcomes track safety-speed balance; `Normalized AUC` spans `[10,000, 100,000]` (`90,000` width, `M2-06`); confirmed passive `100% SLOWER` (`20.03 m/s`, `20.77-21.32` observed, `22.02` right-lane theoretical floor) clears `tau_R = 20.0` trivially, motivating `M2-01` (`tau_R = 23.0`).)
- [x] Review whether the seed allocation (`N = 20` held-out test seeds, tuning seed `200`, validation seeds `300-319`, evaluation seeds `5000-5029`) and training budgets (`100,000` main steps, `40 x 25,000` HPO trials) are sufficient. (`N = 20` test seeds `{1000..1019}` and `T_train = 100,000` (`5x` Pilot `P2/P3`, `>= 3,333` full episodes) suffice; Pass 2 flagged three issues: (`a`) single tuning `seed [200]` + `40%` (`10k`) warmup penalizing `learning_starts = 5000` (`M2-03`), (`b`) `P4_PPO_*_HPO` `4/5` trials collapsing to `100% SLOWER` (`21.12022` at `ent_coef <= 1.77e-4`) and pruning active `T3` (`M2-04`), and (`c`) `5000-5019` vs `5000-5029` overlap (`M2-05`).)
- [x] Verify whether the final evaluation protocol treats every condition fairly. (Deterministic unshaped `R_env` evaluation achieved `0.00e+00` post-P6 parity across all `8` conditions; Pass 2 flagged three fairness/code repairs before freeze: DQN UTD parity (`M2-02`), PPO HPO `ent_coef` floor (`M2-04`), and wiring disjoint `30`-seed `final_eval_seeds` into `src/evaluate.py:44` (`M2-05`).)
- [x] Verify whether the planned estimation-first statistical analysis (per-seed values, Mean/SD/Median/IQR/IQM, 95% bootstrap CIs, difference-in-differences contrasts) matches the 2x2x2 design. (`src/evaluation/analysis.py` implements direct IQM/mean/median contrast and DiD percentile bootstrap CIs (`B = 10,000`) matching the `2 x 2 x 2` factorial design without parametric ANOVA or NHST; synced `"stratified"`/`"paired"` doc text in `RESEARCH.md` & `EXPERIMENT.md` and queued explicit `seed = 42` alignment in `M2-07`.)
- [x] Recompute runtime estimates directly from actual Pilot `P4`, `P5`, and `P6` timings and current execution configurations instead of carrying forward the `~42.4-45.0` hour Option B estimate or earlier ~600-hour `highway-v0` projections unverified. (Audited all `39` pilot `run_metadata.json`/`eval_episodes.csv` logs + `20` P4 `trials.csv`/SQLite timestamps; exposed `1.439x` per-job SMT contention, `P5_PPO` `900`-step eval dilution, and undercounted `100k` DQN / `K_val=20` / `K=30` evals: Option B baseline is `39.6-46.5 h` 2-parallel (`42.5 h` central; `59.2 h` true 1-job solo vs prior mislabeled `84.7 h` worker-hours) and apples-to-apples `highway-v0` Option B is `~457.4 h` 2-parallel / `~635.6 h` solo; `EXPERIMENT.md` §2.4 synced.)
- [x] Document the exact distinction between wall-clock execution time, CPU/GPU resource consumption, total training timesteps, and parallel worker capacity. (Tabulated below and in `EXPERIMENT.md` §2.4: separates 2-parallel vs true 1-job solo wall-clock, worker-hours, physical CPU core-hours, `0` GPU-hours, `<3 GiB` RAM, `~4.5 GB` disk (`~3.52 GB` max replay buffers at `buffer_size <= 50k`), up to `21.69M` total env interactions (`52,800` eval episodes), and `2`-job SMT throughput cap (`1.390x` net speedup).)
- [x] Verify whether executing the main experiment in controlled batches after final-term examinations is realistic on the available hardware. (Verified realistic on RTX 3050 Ubuntu PC: `~25 min` per concurrent `100k` pair, `~1.65 h` per balanced 8-cell wave, `~8.27 h` per 5-seed batch (`40` runs), and `~1.2-2.5 h` per 10-trial SQLite-resumable HPO chunk pair, finishing in `8-10` evening/weekend sessions well before March 2027.)
- [x] Compile all remaining methodological decisions requiring Axel's sign-off. (Compiled `M2-01` to `M2-07` in the Pass 2 decision table below covering `1A`-`1D`, `P1-18`, `P1-20`, and the `P4_PPO_*_HPO` `ent_coef` finding.)
- [x] **Pass 2 exit gate:** Approved by Axel on 2026-12-06 (`"P2 approved, continue as recommended"`), authorizing `M2-01` to `M2-07` (including `30 x 2` HPO seeds `[200, 201]` and `60%` warmup `15k` in `M2-03`) for Pass 3 technical audit, implementation, and verification.

**Exit criteria:** Validated experimental protocol, defensible recalculated runtime estimate, and list of remaining methodological decisions.

### Pass 2 recalculated Option B runtime, resource, and batch budget (`highway-fast-v0`, `2026-12-06`)

Recomputing directly from all `39` pilot runs and `20` P4 HPO trials (including timestamp overlap across `experiments/pilot/` and `optuna_study.db`) resolves `P1-22` and isolates three distortions in the earlier scaling:
1. **SMT contention vs solo runtime:** Solo `P2_PPO_T2/seed_102` (`215.03 s`) vs 2-parallel `seed_100`/`101` (`309.49 s` mean) proves a `1.439x` per-job SMT slowdown (`0.695x` solo per-job ratio, `1.390x` net 2-parallel speedup on the 4-core/8-thread Ryzen 3 3100). Thus the prior `84.69 h` figure measured 2-parallel worker-hours, not true 1-job solo runtime (`55.1-64.8 h`, central `59.2 h`). Paired `20k` `P2`/`P3` checks also verify negligible PBRS overhead (`+0.05%` DQN, `-0.36%` PPO).
2. **`P5_PPO` eval dilution:** `P5_PPO` (`163.76 s` per `10,240` steps) ran `3` evals (`900` eval steps), inflating `10x` scaling to `27.3 min` vs recalculated `24.7 min` central (`23.6-26.4 min`) at `10` periodic evals.
3. **Undercounted DQN eval, `K_val=20` HPO eval, and standalone `K=30` eval:** `P5_DQN` ran only `186` eval steps vs `~4,500-6,000` in converging `100k` DQN (`24.9 min` central, `23.4-26.7 min`); `p4_hpo_summary.json` scaled `P4` (`30` eval eps/trial) by `25/12` instead of `100` eval eps/trial (`K_val=20`, raising 1-seed HPO to `8.8 h` central under ~25% post-startup pruning, range `7.6-10.5 h`); and standalone `src/evaluate.py` `K=30` adds `~0.67 h` 2-parallel (`~1.09 h` solo) across `160` runs.

| Resource Dimension | Option B Baseline (`40 x 1` HPO + `160` Main) | Option B + `M2-03` (`30 x 2` HPO + `160` Main) | Apples-to-Apples `highway-v0` Option B (`10.35x`/`11.16x` P5) | Notes & Post-Exam Batch Equivalence |
|---|---|---|---|---|
| **2-parallel wall-clock** | `39.6-46.5 h` (`42.5 h` mid) | `~43.8-51.0 h` (`46.9 h` mid) | `~457.4 h` (`~19.1` continuous days) | `2` concurrent `n_envs=4` jobs (`OMP_NUM_THREADS=1`) |
| **True 1-job solo wall-clock** | `55.1-64.8 h` (`59.2 h` mid) | `~61.0-71.0 h` (`65.4 h` mid) | `~635.6 h` (`~26.5` continuous days) | `0.695x` per-job solo factor vs 2-parallel SMT |
| **CPU, GPU, RAM, & Disk** | `85.0` worker-h, `158-186` phys core-h (`340` thread-h mid), `0` GPU-h, `<3 GiB` RAM, `~4.5 GB` disk | `~93.8` worker-h, `~175-204` phys core-h, `0` GPU-h, `<3 GiB` RAM, `~4.5 GB` disk | `~915` worker-h, `~1,830` phys core-h | Replay buffers capped at `~3.52 GB` max (`<= 50k`, `54 GB` free PC disk) |
| **Env interactions** | `16.0M`->`16.11M` main + `4.0M` max HPO + `52,800` eval eps (`<= 21.69M` steps) | `<= 16.11M` main + `6.0M` max HPO + `68,800` eval eps (`<= 24.28M` steps) | Same step count, `10.76x` slower per step | PPO `n_steps=256` rounds to `100,352`; Optuna `<= 102,400` |
| **Batch schedule (2-par)** | Pair `~25 min`; 8-cell wave `~1.65 h`; 5-seed batch `~8.27 h`; 10-trial HPO pair `~1.2 h` | Same main batches; 10-trial 2-seed HPO pair `~2.3-2.5 h` | Requires `~76` full days at `6 h/day` (infeasible) | `8-10` evening/weekend sessions (`4-6 h/day`) fit comfortably before March 2027 |

### Pass 2 methodological decision recommendations (`M2-01` to `M2-07`, awaiting Axel's approval)

| ID | Linked Items | Verified Audit Issue | Pass 2 Recommendation | Pass 3 Code / Config Scope | Pass 4 Rerun Impact | Compute Impact |
|---|---|---|---|---|---|---|
| **`M2-01`** | `1A`, `P1-19` | Pure `SLOWER` (`20.03 m/s`, `0.0%` crash) yields `20.77-21.32` observed (`22.02` right-lane floor), beating `tau_R = 20.0` without overtaking. | Raise `tau_R` from `20.0` to **`23.0`** (keeping `tau_c = 0.10`, `consecutive = 2`, strictly above `22.02`; retain `tau_R = 22.5` fallback if Pass 4 `100k` check over-censors). Co-report `step_weighted_mean_speed_mps` and lane changes. | `EXPERIMENT.md` §7.3, `configs/`, `src/analyze.py` default threshold args only | None | `0 h` |
| **`M2-02`** | `1B`, `P1-08` | Fixed DQN sets `gradient_steps = 1` (`train_freq = 1`, UTD `0.25`), whereas `src/hpo.py:295` locks `gradient_steps = 4` (`train_freq in {1,4,8}` -> UTD `1.00/0.25/0.125`), creating up to `4x` gradient-update bias. | Set `gradient_steps = 1` in `src/hpo.py` and change `train_freq` choices in `configs/main/hpo_e03`/`e04.yaml` to `[1, 2, 4]` (UTD `{0.25, 0.125, 0.0625}`, capping UTD at Fixed `0.25` while making `dqn_fixed.yaml` reachable). | `src/hpo.py:295`, `configs/main/hpo_e03_dqn_orig.yaml`, `hpo_e04_dqn_pbrs.yaml`, tests | Targeted short DQN HPO check (`P2`/`P3` Fixed remain valid) | Slightly faster DQN HPO trials |
| **`M2-03`** | `1C`, `P1-12` | Proportional `exploration_fraction` scales `4x` (`25k` vs `100k`); `learning_starts = 5000` has only `5k` gradient steps before `10k` `MedianPruner` cutoff; HPO optimizes on single `seed [200]`. | Keep proportional `exploration_fraction in [0.10, 0.50]` (consistent with Fixed `0.35`); raise `pruner_warmup_fraction` from `0.40` (`10k`) to **`0.60` (`15k`)**; upgrade HPO from `40 x 1` seed (`~8.8 h`) to **`30 trials x 2 seeds [200, 201]`** (`~13.2 h` 2-parallel; alternative: `40 x 2` at `~17.6 h`). | `configs/main/hpo_*.yaml`, `src/utils/seeding.py`, `configs/experiments/experiment_matrix.yaml` | Short `P4` 2-seed smoke verification | `+4.4 h` 2-parallel (`46.9 h` total at `30 x 2`; `51.3 h` at `40 x 2`) |
| **`M2-04`** | **New Pass 2 finding (`P4_PPO`)** | Verified in `experiments/pilot/hpo/P4_PPO_*_HPO/trials.csv`: `4/5` trials tied at exact `21.12022` (`100% SLOWER`, `20.03 m/s`, `ent_coef <= 1.77e-4`), while higher-exploration `T3` was pruned at `8k`. | Raise PPO HPO `ent_coef` lower bound from `1e-5` to **`1e-3`** (`[1e-3, 0.05]` log-uniform, bracketing Fixed `0.01`) and apply `pruner_warmup_fraction = 0.60` (`15k`) while keeping unshaped `option_a_raw_return`. | `configs/main/hpo_e07_ppo_orig.yaml`, `hpo_e08_ppo_pbrs.yaml` | Targeted `P4` PPO HPO check verifying non-`SLOWER` differentiation above `21.12` | Within `M2-03` budget |
| **`M2-05`** | `1D`, `P1-17` + `evaluate.py` gap | `5000-5019` overlaps final `5000-5029`, AND `src/evaluate.py:44` only reads `cfg.evaluation.eval_seeds` (`20` seeds in `configs/main/e01..e08.yaml`), never `30` final seeds. | Separate periodic curve eval (`eval_seeds: [5000..5019]`, `K = 20`) from strictly disjoint standalone final eval (`final_eval_seeds: [6000..6029]`, `K = 30`), wiring `src/evaluate.py` to `final_eval_seeds`. | `src/utils/config.py`, `src/evaluate.py`, `src/utils/seeding.py`, `configs/main/e01..e08.yaml`, tests | Brief `P6` integration/eval parity rerun | `+0.2 h` (`K=30` standalone already budgeted at `~0.67 h`) |
| **`M2-06`** | `P1-18` | `src/evaluation/analysis.py:250-251` normalizes trapezoidal AUC over `[10,000, 100,000]` (`90,000` span), not `0..100,000`. | Retain `[10,000, 100,000]` (`90,000`-step) span (do not add `step = 0` untrained eval); `EXPERIMENT.md` §7.3 synced on `2026-12-06`. | None | None | `0 h` |
| **`M2-07`** | `P1-20` | `"Stratified"` applies to multi-task benchmarks (`Agarwal et al., 2021`); `RESEARCH.md` §4.5 says `"paired/matched"`, `analysis.py` uses independent-group bootstrap (`seed = 0`), and working drafts wrongly stated `seed = 42`. | Drop `"stratified"`, formalize `analysis.py`'s conservative independent-group percentile bootstrap (`B = 10,000`) across `{1000..1019}` (`RESEARCH.md` §4.5 & `EXPERIMENT.md` §7.4 synced), and set bootstrap RNG **`seed = 42`** explicitly in `src/analyze.py` / `analysis.py` during Pass 3. | `src/analyze.py`, `src/evaluation/analysis.py`, `tests/test_analysis.py` (update only RNG seed arg) | None | `0 h` |

## Pass 3: Technical implementation and configuration audit

**Status:** [x] Complete (2026-12-06; closed upon Axel launching Pass 4 on 2026-12-07)  
**Objective:** Audit repository source code, YAML configurations, and installed library behavior (`highway-env`, `stable-baselines3`, `optuna`) to verify faithful alignment with the approved methodology and execute Pass 2 approved repairs (`M2-01` to `M2-07`).

- [x] Inspect environment initialization and configuration (`src/environments/factory.py`, `src/environments/verify.py`, `configs/environments/{highway_v0,highway_fast_v0}.yaml`): verified unshaped `make_eval_env(pbrs_config=None)`, 29-key variant split (`24` shared, `5` diffs), and `python -m src.environments.verify` (`exit 0`).
- [x] Inspect DQN and PPO training pipelines (`src/train.py`, `src/algorithms/factory.py`): verified `ALGORITHM_REGISTRY`, `build_algorithm`, `load_algorithm`, `ThesisTrainingCallback` final-step guard (`src/train.py:168`), and `train --dry-run` on `e01`, `e02`, `e05`, and `e06`.
- [x] Inspect the PBRS wrapper and `speed_headway_exp` potential function (`src/rewards/pbrs.py`, `configs/experiments/pbrs_speed_headway_exp.yaml`, `src/rewards/diagnostics.py`): verified closed-form potential constants (`alpha = 0.5`, `bias = 0.0`, `v_target = 30.0`, `sigma_v = 5.0`, `d0 = 30.0`) and `9/9` passing tests in `tests/test_pbrs.py`.
- [x] Inspect original reward and shaping reward accounting (`r_env`, `f_shaping`, `r_train`): verified single `PBRSRewardWrapper` transformation, unshaped `r_env` preservation, `info["pbrs"]` / `info["pbrs_episode"]`, and per-step override in `ThesisTrainingCallback`.
- [x] Inspect terminal (`terminated`) and time-limit (`truncated`) episode handling: live `.venv` `DummyVecEnv` PBRS probe confirmed `phi_next = 0.0` when `terminated=True` vs `raw_phi_next` when `truncated=True`; `P3` `train_episodes.csv` showed rare simultaneous crash+horizon steps (`2` in `P3_DQN`, `4` in `P3_PPO`) handled cleanly as terminal (`phi_next = 0.0`).
- [x] Inspect `gamma` and `gamma_shaping` handling across Fixed, Optuna, and retraining paths: verified Fixed `0.95` lock in `e02`/`e06` dry-runs and live `gamma -> gamma_shaping` equality propagation in `P6_E04` (`0.995`) and `P6_E08` (`0.9`) plus `test_optuna_best_trial_id_auto_inheritance_and_gamma_parity`.
- [x] Inspect fixed algorithm configurations (`configs/algorithms/{dqn,ppo}_fixed.yaml`): verified files untouched (`SHA-256` match) and `SB3 2.9.2` defaults verified via `test_sb3_default_configs_match_installed_sb3`.
- [x] Inspect Optuna search spaces and objective functions (`src/hpo.py`, `configs/main/hpo_*.yaml`): enacted `M2-02` (`gradient_steps = 1`, DQN `train_freq in [1, 2, 4]`), `M2-03` (`30 x 2` seeds `[200, 201]`, `60%` warmup `15k`), and `M2-04` (`ent_coef.low = 1.0e-3`), plus `T3-06` to `T3-08` fixes (`load_hpo_config()` `4/4` OK; `tests/test_hpo.py` `9/9` passed).
- [x] Inspect seed generation and partition separation (`src/utils/seeding.py`, `src/utils/config.py`, `configs/experiments/experiment_matrix.yaml`): updated `optuna_train = (200, 201)`, split `main_eval_periodic` (`5000..5019`) from `main_eval_final` (`6000..6029`), and enforced pairwise disjoint seed validation across `config.py`, `hpo.py`, and `load_experiment_matrix()`.
- [x] Inspect evaluation callbacks (`src/train.py`, `src/hpo.py`, `src/evaluate.py`, `src/evaluation/evaluator.py`, `src/evaluation/behavior.py`): added `--seed-set {final,periodic}` (default `final`) to `src/evaluate.py`, wired `final_eval_seeds or eval_seeds` into `src/evaluation/behavior.py:220` and `src/train.py`, and skipped wasted intermediate evals on secondary HPO seed `201` (`T3-07`).
- [x] Inspect checkpointing and resuming behavior (`src/utils/checkpoints.py`, `SB3 2.9.2`): verified `model.zip` + optimizer + DQN `replay_buffer.pkl` persistence (`env_and_rng_state_saved = False`) and confirmed via live `.venv` DQN resume probe (`25/100`, `reset_num_timesteps=False`) that `exploration_rate = 0.5250`, `_total_timesteps = 100`, and `_n_calls` are preserved accurately.
- [x] Inspect logging and result serialization (`src/utils/logging_schema.py`, `src/utils/metadata.py`): verified CSV schemas, `RunManifest`, cumulative `hpo_wall_clock_sec` (`T3-06`), and `hpo_study_id` / `best_trial_id` export plus automatic inheritance (`T3-08`).
- [x] Inspect the statistical analysis pipeline (`src/evaluation/analysis.py`, `src/analyze.py`): set default bootstrap `seed = 42` (`M2-07`), added `tau_r = 23.0` (`tau_c = 0.10`, `consecutive = 2`, `M2-01`), exposed CLI flags (`--tau-r`, `--tau-c`, `--consecutive`, `--bootstrap-seed`), and defaulted `aggregate_experiment_runs()` to prefer `final_eval/eval_summary.csv` when present.
- [x] Inspect test coverage and validation scripts (`tests/`, `src/environments/verify.py`, `src/rewards/diagnostics.py`): verified `67/67` `requirements-lock.txt` pins in `.venv`, passed `.venv/bin/pip check`, `python -m src.environments.verify`, and full `.venv/bin/pytest -v` (`53 passed in 86.77s`).
- [x] Verify DQN `gradient_steps` differences between Fixed (`1`) and Optuna (`4` previously in `src/hpo.py`) against actual training calls (`T3-01` / `M2-02`): changed `src/hpo.py` to lock `"gradient_steps": 1` matching Fixed DQN and narrowed `hpo_e03`/`hpo_e04` `train_freq` to `[1, 2, 4]`.
- [x] Verify DQN `gamma` and PBRS `gamma_shaping` consistency across all active paths (`T3-09`): confirmed matching values across `configs/main/e01`..`e08`, `dqn_fixed.yaml`, `pbrs_speed_headway_exp.yaml`, `train --dry-run`, and `src/hpo.py`.
- [x] Verify whether Optuna's sampled `gamma` propagates accurately into the PBRS wrapper during both HPO trials and final `E04`/`E08` retraining (`T3-08`, `T3-09`): verified live `P6_E04` (`0.995`) / `P6_E08` (`0.9`) parity and fixed `best_trial_id` provenance inheritance (`T3-08`).
- [x] Verify `buffer_size`, `learning_starts`, and `exploration_fraction` behavior across `25,000`-step Optuna trials and `100,000`-step main runs in installed SB3 (`T3-02`): verified proportional `exploration_fraction in [0.10, 0.50]` scaling in `SB3 2.9.2` `DQN._setup_model`/`_on_step` and `10k`/`20k`/`50k` replay eviction bounds.
- [x] Verify Optuna's single training seed (`seed 200`) configuration and downstream retraining isolation (`T3-02` / `M2-03`): upgraded main HPO configs and `SEED_PARTITIONS["optuna_train"]` to `[200, 201]` (`N_trials = 30`, `60%` warmup `15k`), keeping `{1000..1019}` disjoint.
- [x] Verify periodic evaluation seeds (`5000-5019`) against final evaluation seeds (`5000-5029` previously -> `6000-6029` now, `T3-04` / `M2-05`): split into disjoint `main_eval_periodic` (`5000..5019`) and `main_eval_final` (`6000..6029`) enforced across `config.py`, `hpo.py`, `evaluate.py`, `behavior.py`, `experiment_matrix.yaml`, and all `configs/main/e01`..`e08.yaml`.
- [x] Verify evaluation threshold `tau_R` (`20.0` -> `23.0`) and collision threshold `tau_c` (`0.10`) behavior against pilot baselines (`T3-05` / `M2-01`): updated `experiment_matrix.yaml`, `analysis.py`, and `analyze.py` to `tau_R = 23.0` (`22.5` fallback) with `bootstrap_seed = 42`.
- [x] Check for drift between historical pilot configurations (`configs/pilot/`) and current main-experiment configurations (`configs/main/`) (`T3-10`): cataloged intentional differences (P4 `buffer_size` `50k/100k/200k`, `12k` trials, `[200]`, `{300..309}`; P6 `4k` steps, `4000..4009` eval) while keeping `configs/pilot/*.yaml` untouched for Pass 4.
- [x] Document every finding using: file and exact line location, current behavior, expected behavior, supporting evidence, severity, and recommended change (applying only Pass 2 Axel-approved changes plus technical bugfixes verified below).
- [x] **Pass 3 exit gate:** Closed upon Axel initiating Pass 4 on `2026-12-07` (`T3-01` to `T3-10` resolved and verified via `53/53` pytest and `PASS_3_DOC_CLEAN_OK`).

### Pass 3 technical audit findings and repair register (T3-01 to T3-10, audited 2026-12-06)

| ID | Scope & Location | Audited / Observed Behavior | Expected Behavior & Severity | Disposition & Verification Evidence |
|---|---|---|---|---|
| `T3-01` | Optuna DQN `gradient_steps` & `train_freq` (`src/hpo.py:306`, pre-edit line `295`, `suggest_algorithm_hyperparameters()`, `configs/main/hpo_e03/e04.yaml`) | Pre-edit `src/hpo.py:295` (now `src/hpo.py:306`) set `"gradient_steps": int(n_envs)` (`4`) vs Fixed `1` (`dqn_fixed.yaml`), multiplying Optuna UTD by `4x`; `train_freq` was `[1, 4, 8]`. | **High:** Match Fixed `gradient_steps = 1` (`M2-02`) and tune `train_freq in [1, 2, 4]`. | **Fixed:** `src/hpo.py:306` sets `"gradient_steps": 1`; `hpo_e03/e04.yaml` set `train_freq: [1, 2, 4]`. Verified via `test_hpo_hyperparameter_constraints` and `test_main_hpo_configs_match_pass3_protocol`. |
| `T3-02` | Optuna budget, training seeds & pruner warmup (`src/utils/seeding.py:13`, `configs/main/hpo_*.yaml`, `experiment_matrix.yaml`) | Configured at `40` trials x `1` seed `[200]` and `40%` (`10k`) warmup, risking premature `8k` pruning (`P4` `T3`) and seed-`200` overfitting. | **High:** Enact `M2-03` (`N_trials = 30`, `train_seeds = [200, 201]`, `60%` warmup = `15k`); verify `SB3 2.9.2` `exploration_fraction`. | **Fixed:** Updated `SEED_PARTITIONS["optuna_train"]`, `experiment_matrix.yaml`, and all `4` `hpo_*.yaml` files; `SB3 2.9.2` probe confirmed proportional `exploration_fraction` scaling. Verified via `load_hpo_config()` (`4/4`) and `test_main_hpo_configs_match_pass3_protocol`. |
| `T3-03` | Optuna PPO `ent_coef` lower bound (`configs/main/hpo_e07/e08.yaml`) | `ent_coef` log-uniform floor `1.0e-5` yielded `4/5` `P4_PPO` trials stalling at `21.12022` (`100% SLOWER` collapse). | **High:** Raise `ent_coef.low` to `1.0e-3` (`M2-04`). | **Fixed:** Updated `hpo_e07_ppo_orig.yaml` and `hpo_e08_ppo_pbrs.yaml` (`low: 1.0e-3`). Verified via `load_hpo_config()` and `test_main_hpo_configs_match_pass3_protocol`. |
| `T3-04` | Final eval seeds overlap & CLI wiring (`src/evaluate.py:44`, `src/evaluation/behavior.py:220`, `src/utils/seeding.py`, `src/utils/config.py`, `src/train.py`, `configs/main/e01..e08.yaml`, `experiment_matrix.yaml`) | `src/evaluate.py` and `behavior.py` loaded `20` periodic `eval_seeds` (`5000..5019`), and `5000..5019` overlapped prior `5000..5029`. | **High:** Split disjoint `eval_seeds` (`5000..5019`) from `final_eval_seeds` (`6000..6029`) and wire `final` default into CLI/manifest (`M2-05`). | **Fixed:** Split partitions in `seeding.py` + `config.py` + `hpo.py` disjoint guards, added `--seed-set {final,periodic}` (default `final`) in `src/evaluate.py`, updated `behavior.py`/`train.py`, and updated all `8` `e01..e08.yaml` + `experiment_matrix.yaml`. Verified via `train --dry-run` and `test_evaluation_config_disjoint_and_cli_seed_set`. |
| `T3-05` | Bootstrap RNG seed, `tau_R`, & `final_eval` analysis path (`src/evaluation/analysis.py`, `src/analyze.py`, `experiment_matrix.yaml`) | `analysis.py` defaulted bootstrap `seed = 0`, omitted `tau_R`/`consecutive` threshold summary & `final_eval` preference, and `experiment_matrix.yaml` kept `tau_R = 20.0` (below passive `SLOWER` `22.02` floor). | **Medium:** Default `seed = 42` (`M2-07`), raise `tau_R = 23.0` (`M2-01`, `22.5` fallback), expose CLI flags, and prefer `final_eval/eval_summary.csv`. | **Fixed:** Updated `analysis.py`, `analyze.py`, and `experiment_matrix.yaml`. Verified via `test_analysis_defaults_final_eval_preference_and_threshold`. |
| `T3-06` | Optuna `--n-trials` resume counting & cumulative wall-clock (`src/hpo.py`) | Chunk resume subtracted `len(study.trials)` (including `RUNNING`/`FAIL`) and recorded only the final resume session in `hpo_wall_clock_sec`. | **Medium:** Count only `COMPLETE`/`PRUNED` trials toward remaining target and record cumulative `hpo_wall_clock_sec` alongside `session_wall_clock_sec`. | **Fixed:** Updated `src/hpo.py` trial completion counter and cumulative duration aggregation. Verified via `test_multi_seed_hpo_skips_secondary_periodic_eval_and_accumulates_resume_time`. |
| `T3-07` | Wasted intermediate evals on secondary HPO seed & missing pruned history (`src/hpo.py`) | `seed_idx > 0` (`seed 201`) executed 4 intermediate `K_val=20` callback evaluations even when `report_to_optuna=False`, and pruned/`NaN` trials logged `intermediate_history: []`. | **Medium:** Skip intermediate periodic evals when `not report_to_optuna` (preserving finite checks and final post-training eval) and retain `active_cb.eval_history` across `TrialPruned`/`FloatingPointError`. | **Fixed:** Updated `OptunaPruningCallback` (`src/hpo.py:376`) and error cleanup in `src/hpo.py`. Verified via `test_multi_seed_hpo_skips_secondary_periodic_eval_and_accumulates_resume_time`. |
| `T3-08` | Missing `hpo_study_id` / `best_trial_id` in `best_algorithm_config.yaml` (`src/hpo.py`, `src/utils/config.py`) | `run_hpo_study()` (`src/hpo.py:697-710`) omitted `hpo_study_id`/`best_trial_id` when writing `best_algorithm_config.yaml`, leaving `best_trial_id: null` in `E03`/`E04`/`E07`/`E08` `run_metadata.json`. | **Low:** Export and auto-inherit `hpo_study_id` and `best_trial_id` through `AlgorithmConfig` and `load_experiment_config()`. | **Fixed:** Added optional fields to `AlgorithmConfig`, export in `run_hpo_study()` (`src/hpo.py:697-710`), and auto-inheritance in `src/utils/config.py`. Verified via `test_optuna_best_trial_id_auto_inheritance_and_gamma_parity`. |
| `T3-09` | PBRS terminal/truncation handling, `gamma` parity & reward separation (`src/rewards/pbrs.py`, `src/train.py`, `src/hpo.py`) | `DummyVecEnv` PBRS sets `phi_next = 0.0` on `terminated` (including rare `2-4` collision+horizon steps in `P3`) and `raw_phi_next` on `truncated`; sampled `gamma` propagates to `gamma_shaping`; `r_env`/`f_shaping`/`r_train` stay separated. | **Low (Verified clean):** No methodological discrepancy or terminal bootstrapping bug found. | **Verified clean:** Live `.venv` PBRS probe, `P6_E04`/`P6_E08` metadata checks, `e02`/`e06` dry-runs, and `tests/test_pbrs.py` (`9/9`). |
| `T3-10` | Dependency lock, SB3 checkpoint resume state & pilot-vs-main config drift (`.venv`, `src/utils/checkpoints.py`, `configs/pilot/` vs `configs/main/`) | `67/67` `requirements-lock.txt` pins match `.venv`; DQN mid-decay resume (`reset_num_timesteps=False`) preserves `eps = 0.5250`, `_total_timesteps`, and `_n_calls`; `configs/pilot/` retains intentional historical differences (`P4` `buffer_size`, `12k` steps; `P6` `4k`, `4000..4009`). | **Low (Verified clean + documented):** Preserve untouched `configs/pilot/*.yaml` and re-evaluate historical vs updated P4/P6 configs in Pass 4. | **Verified clean:** `.venv/bin/pip check`, `67/67` pin script, live DQN resume probe, and `tests/test_reproducibility.py` (`14/14`); pilot diffs deferred to Pass 4. |

**Exit criteria:** Technical audit register (`T3-01` to `T3-10`) documented, approved Pass 2 fixes plus `T3-06` to `T3-08` bugfixes verified across tests/dry-runs, and Axel approves the Pass 3 exit gate before Pass 4.

## Pass 4: Pilot reassessment and synchronization

**Status:** [-] In progress (4/6 reassessment, classification, test-inventory, and rerun-plan items completed on 2026-12-07; awaiting Axel's approval at Pass 4 rerun-plan approval gate before executing approved reruns into isolated `pilot_v2/` directories and syncing `DRAFT_REPORT`)  
**Objective:** Determine which existing Pilot `P1`-`P6` evidence remains valid for the current implementation, execute only the minimum necessary reruns after confirmed code/configuration changes, and preserve full historical provenance.

- [x] Audit all pilot stages `P1`-`P6` against code and configuration changes made after the original pilot runs (including the 2026-12-04 `buffer_size` update and approved Pass 3 repairs): audited all `39/39` `experiments/pilot/**/run_metadata.json` runs (all `39/39` `checkpoints/final/model.zip` present), `4/4` `experiments/pilot/hpo/*` studies (`20` trials), `30` `configs/pilot/*.yaml` files, and `55` files under `results/processed/pilot/`, verifying pre-fix `eval_summary.csv` vs post-final-`train()` `checkpoints/final/model.zip` (`behavior_*.json`) parity across all `31` non-P4/P6 runs plus `8` post-fix P6 runs (`0.000` drift on `P1` `4/4`, `P2_PPO` `7/7`, `P3_PPO` `2/2`, `P5_PPO` `4/4`, and `P6` `8/8` standalone eval; minor-to-notable DQN pre-/post-final-`train()` shifts in `P2_DQN_T2`, `P2_DQN_T3`, `P3_DQN`, `P5_DQN`).
- [x] Classify each pilot result as reusable, produced under outdated configurations, needing reinterpretation, or needing rerun/regeneration: documented `7`-group classification below (`P1`, `P3`, and `P5` reusable without rerun; `P2` Fixed configs match `configs/algorithms/{dqn,ppo}_fixed.yaml` `100%` and `P1-13` needs only reinterpretation using consistent `checkpoints/final` `behavior_*.json` metrics; `P4`, `P6`, and `results/processed/pilot/` aggregate CSVs classified outdated and scheduled for `R4-01`/`R4-02` reruns plus `src.analyze` regeneration). Also verified `0/13` `20k` `P2`/`P3` runs reach `tau_R = 23.0` (`22.5` fallback) at `tau_c = 0.10, consecutive = 2` (`max = 22.84`), motivating optional `R4-03`.
- [x] Identify which unit, integration, and diagnostic tests must be repeated after code changes: baseline Pass 3 suite already passed after all `src/`/`configs/`/`tests/` edits (`pip check`, `python -m src.environments.verify`, `load_experiment_matrix()`, `4/4` `load_hpo_config()`, `4/4` `train --dry-run`, `53/53` `pytest -v`); after `R4-01`/`R4-02` execution, run live post-training verification (`src.evaluate --seed-set periodic` `0.00e+00` parity, `src.evaluate --seed-set final` into `final_eval/`, `src.rewards.diagnostics` on the `4` PBRS runs, `src.evaluation.behavior`, and `src.analyze --tau-r 23.0 --tau-c 0.10 --consecutive 2 --bootstrap-seed 42` on `pilot_v2/p6/` plus read-only on `experiments/pilot/`), plus targeted `pytest` (`tests/test_hpo.py`, `tests/test_reproducibility.py`, or full `53`-test suite if any code changes occur).
- [x] Determine the minimum necessary pilot reruns based on concrete technical impact rather than automatically rerunning every pilot: excluded `P1`, `P2`, `P3`, and `P5` from retraining (`15` + `16` = `31` runs untouched), scoping minimum reruns strictly to `R4-01` (`P4v2` 4-study HPO mini-pilot, mandatory), `R4-02` (`P6v2` 8-condition integration + `analyze` regeneration, mandatory), and `R4-03` (`100k` DQN/PPO Fixed threshold calibration probe, optional/recommended).
- [ ] Archive and preserve all historical pilot outputs with clear provenance before executing any rerun; never overwrite prior evidence. Protocol specified for enactment upon approval: keep `configs/pilot/`, `experiments/pilot/`, and `results/processed/pilot/` untouched as the `2026-12-01` baseline; write all approved Pass 4 artifacts exclusively under `configs/pilot_v2/`, `experiments/pilot_v2/`, and `results/processed/pilot_v2/` alongside `results/processed/pilot_v2/provenance_manifest.json` linking every `original_run_id` to `new_run_id`.
- [ ] Obtain Axel's approval for the minimum rerun plan, execute approved reruns, and record for each rerun: reason for rerunning, relevant code/configuration changes, original run identifier, new run identifier, expected validation outcome, and actual outcome.
- [!] **Pass 4 rerun-plan approval gate:** Awaiting Axel's sign-off on: (1) approving mandatory `R4-01` (`P4v2`, `~50-55 min` 2-parallel) and `R4-02` (`P6v2` + `analyze` regeneration, `~5-6 min` 2-parallel); (2) whether to include optional `R4-03` (`100k` Fixed DQN+PPO threshold & PPO-escape probe, `~25 min` 2-parallel); (3) confirming immutable `pilot/` + separate `pilot_v2/` isolation; and (4) choosing execution host (`AxelZeed` Debian 13 laptop `Intel Core i5-1235U` now with explicit host provenance vs waiting for the primary Ubuntu RTX 3050 desktop PC `Ryzen 5 5600G`) before any rerun executes or `docs/DRAFT_REPORT.*` updates begin.

### Pass 4 pilot reassessment and classification matrix (P1 to P6, audited 2026-12-07)

| Pilot Scope | Current Classification | Parity & Config Evidence Verified | Required Action |
|---|---|---|---|
| `P1` (`4` runs: `P1_DQN`, `P1_PPO`, s100-101) | **Reusable as-is** | `0.000` drift across `4/4` runs (`DQN` `6.107`/`6.674`; `PPO` `21.320` passive `20.03 m/s`); SB3 defaults unchanged in `configs/algorithms/*_sb3_default.yaml`. | Retain untouched in `experiments/pilot/P1_*`; no rerun needed. |
| `P2` (`15` runs: DQN/PPO `T1`-`T3`) | **Needs reinterpretation (`P1-13`); Fixed config reusable** | `7/7` PPO runs show `0.000` drift; DQN `T2`/`T3` show pre- vs post-final-`train()` drift (`T2 s101` `16.768`/`c=0.60` vs `21.409`/`c=0.10`). Using consistent `checkpoints/final` `behavior_*.json`: `T2` = `20.324` (`SD=2.022, c=0.233, 1/3` zero-crash, `2.27 lc/ep`) vs `T3` = `19.964` (`SD=3.526, c=0.167, 2/3` zero-crash, `0.50 lc/ep`). `p2_dqn_t3_algo.yaml == dqn_fixed.yaml` and `p2_ppo_t2_algo.yaml == ppo_fixed.yaml` (`True`). | Retain `P2` untouched; reconcile `P2` prose/tables to `checkpoints/final` metrics during post-Pass-4 `DRAFT_REPORT` sync; optionally run `R4-03` `100k` probe. |
| `P3` (`4` runs: `P3_DQN`, `P3_PPO`, s100-101) | **Reusable (`behavior_*.json` / `diag_*.json` exact)** | `P3_PPO` has `0.000` drift; `P3_DQN` has `+0.027` (`s100`) / `-0.040` (`s101`) `eval_summary.csv` drift with identical `0.20`/`0.00` crash. `src/rewards/pbrs.py` and `pbrs_speed_headway_exp.yaml` unchanged; `diag_*.json` confirms `max_step_additive_error = 0.0`, `terminated_phi_next_nonzero_count = 0`, ratio `2.93%-4.44%`. | Retain `P3` untouched; use consistent `behavior_*.json` in final manuscript prose. |
| `P4` (`4` studies, `20` Optuna trials) | **Outdated configuration; needs rerun (`R4-01`)** | Ran with `buffer_size [50k,100k,200k]` (picked `200k` vs Pass 3 `[10k,20k,50k]`), DQN `gradient_steps = 4` vs `1`, `train_freq [1,4,8]` vs `[1,2,4]`, PPO `ent_coef.low = 1e-5` (`4/5` tied at `21.12022`, picked `3.28e-5` vs `1e-3`), `train_seeds = [200]` vs `[200,201]`, `warmup = 40%` vs `60%`, and lacked `T3-06`/`T3-07`/`T3-08` fixes. | Keep `experiments/pilot/hpo/` untouched; run `R4-01` (`P4v2`) into `experiments/pilot_v2/hpo/` upon approval. |
| `P5` (`8` runs: `highway-v0` vs `highway-fast-v0`) | **Reusable as-is** | `4/4` PPO runs have `0.000` drift; DQN shifts (`+0.087`, `+0.253`, `-1.977`, `+0.234`) all remain `1.00` collision; `highway-fast-v0` stays `10.35x` (DQN) / `11.16x` (PPO) faster. | Retain `P5` untouched; note post-checkpoint parity context if referenced. |
| `P6` (`8` runs: `P6_E01`..`P6_E08`, seed `103`) | **Outdated configuration; needs rerun (`R4-02`)** | `E03`/`E04`/`E07`/`E08` consumed outdated `P4` best configs (`200k` buffer, `gradient_steps = 4`, `ent_coef = 3.28e-5`); all `8` `p6_*.yaml` lacked `final_eval_seeds` (`T3-04`) and hardcoded `best_trial_id` (not testing `T3-08` auto-inheritance). | Keep `experiments/pilot/p6/` untouched; run `R4-02` (`P6v2`) into `experiments/pilot_v2/p6/` upon approval. |
| Aggregated CSVs (`results/processed/pilot/{all,leg_a,p6}/per_*.csv`) | **Needs regeneration (`R4-02`)** | Built before Pass 3 `analysis.py` updates (`seed = 0`, missing `timesteps_to_threshold`, `final_eval_source`, `reached_threshold_count`, `reached_threshold_rate`). | Keep old CSVs untouched; run `src.analyze` on `pilot_v2/p6/` and read-only on `experiments/pilot/` into `results/processed/pilot_v2/` (`tau_R = 23.0, seed = 42`). |

### Pass 4 minimum rerun plan awaiting approval (R4-01 to R4-03)

| Rerun ID | Target Artifact & Scope | Concrete Configuration & Reason | Expected Outcome & Est. Time (2-Parallel) |
|---|---|---|---|
| `R4-01` (Mandatory) | `experiments/pilot_v2/hpo/P4v2_{DQN,PPO}_{Original,PBRS}_HPO` (`4` studies, `5` trials each) | Pass 3 spaces (`buffer_size [10k,20k,50k]`, `train_freq [1,2,4]`, `gradient_steps = 1`, PPO `ent_coef [1e-3,0.05]`), `train_seeds = [200, 201]`, `val_eval_seeds = [300..309]`, `T_trial = 12,000`, `eval_freq = 4,000`, `n_startup_trials = 3`, `warmup = 60%`, `3+2` `--n-trials` resume test on 1 DQN + 1 PPO study. | Verifies `T3-01`..`T3-03` and `T3-06`..`T3-08` live (`COMPLETE`/`PRUNED` counting, cumulative `hpo_wall_clock_sec`, secondary-seed eval skip, pruned `intermediate_history`, `best_trial_id` export) and tests PPO escape from `21.12022`. Est. `~50-55 min`. |
| `R4-02` (Mandatory) | `experiments/pilot_v2/p6/P6v2_E01`..`E08` (`8` runs, `seed = 103`) + `results/processed/pilot_v2/` | `T_train = 4,000`, `eval_freq = 2,000`, `checkpoint_freq = 2,000`, `eval_seeds = [4000..4009]`, disjoint `final_eval_seeds = [4010..4019]`, consuming `P4v2` `best_algorithm_config.yaml` with `best_trial_id: null` in YAML, followed by `src.evaluate --seed-set periodic`, `--seed-set final`, `rewards.diagnostics`, `behavior`, and `analyze --tau-r 23.0 --bootstrap-seed 42`. | Verifies `0.00e+00` periodic parity, disjoint `final_eval/` output, automatic `hpo_study_id`/`best_trial_id` inheritance, `gamma == gamma_shaping` parity, `11.0 MB` max replay buffers, and refreshed `per_{seed,condition}_summary.csv`. Est. `~5-6 min`. |
| `R4-03` (Optional / Recommended) | `experiments/pilot_v2/threshold_probe/P4_Probe_{DQN,PPO}_Fixed` (`2` runs, `seed = 103`, Original reward) | Runs `dqn_fixed.yaml` and `ppo_fixed.yaml` at full `T_train = 100,000` (`eval_freq = 10,000`, `eval_seeds = [4000..4009]`, `final_eval_seeds = [4010..4019]`), testing empirical learning curves where `0/13` `20k` pilot runs crossed `tau_R = 23.0`. | Confirms empirically before Phase 5 whether Fixed DQN/PPO reach `tau_R = 23.0` within `100k` steps (or whether pre-registered `22.5` fallback applies) and whether `ppo_fixed.yaml` escapes passive `20 m/s` driving by `100k`. Est. `~25 min`. |

**Exit criteria:** Synchronized and validated pilot evidence set, with all approved `pilot_v2/` reruns completed, provenance manifest logged, and post-Pass-4 `DRAFT_REPORT` sync cleared.

## Pass 5: Presentation and defense preparation

**Status:** [x] Complete (2026-12-07, revised for `8 December 2026` defense; preserved 14-slide Canva template mapping with exact 4 corrected titles, interim Pass 1-3 status clarity, `(5, 5)` vs `2 X 2 X 2` distinction, `53/53` pytest reference, and full copy-paste **Canva AI Prompt** section in `docs/PRESENTATION_OUTLINE.md`)  
**Objective:** Prepare slide structure, speaker notes, technical rationale, visuals, Canva AI prompt instructions, and examiner Q&A for the upcoming Chapter III methodology presentation in Canva without introducing unverified claims or extra methodological scope.

- [x] Plan the presentation storyline and slide outline tailored to Axel's existing 14-slide Canva template (preserving layout, slide count, and order without inventing a new visual identity). (Preserved 14-slide mapping from prior `docs/THESIS - FINAL TERM.pdf` audit with exact renamed headings on Slides 8, 11 `[PILOT P1-P3]`, 12, and 13; `docs/THESIS - FINAL TERM.pdf` local copy absent from `docs/`, noted transparently in outline metadata.)
- [x] Draft recommended content for each slide covering: research problem and motivation, RL fundamentals, DQN versus PPO, reward functions and PBRS, HighwayEnv and `highway-fast-v0` selection, 2x2x2 factorial design, Fixed versus Optuna, pilot experiments and environment selection, evaluation metrics, and expected contribution and limitations. (Written in crisp scannable Indonesian bullet points per `docs/AUTHOR_WRITING_STYLE.md` across Slides 1-14 of `docs/PRESENTATION_OUTLINE.md`, preserving `P1-01`, `P1-04`, `P1-05`, and `P1-06` overrides and explicit `(5, 5)` observation vs `2 X 2 X 2` factorial separation.)
- [x] Draft a slide-by-slide speaker script incorporating Pass 1 presentation clarifications where needed, plus a dedicated **Canva AI Prompt** section (`§6`). (Added `§6` copy-paste Canva AI prompt enforcing global template retention, exact per-slide placement text, visual instructions, speaker notes, and Backup Slides B1-B2 recommendations alongside `§2` and `§3`.)
- [x] Prepare concise technical explanations for major design choices (for example, `highway-fast-v0` selection, PBRS `speed_headway_exp` design and terminal zeroing, `Fixed` vs `Optuna` parity, and unshaped evaluation). (Synthesized into Slide Cadangan B1 (`speed_headway_exp` + `Pilot P3` diagnostics) and 1-page Cheat-Sheet in `docs/PRESENTATION_OUTLINE.md` §§3-4.)
- [x] Compile potential examiner questions with evidence-backed answers grounded strictly in authoritative documentation and validated pilot results. (Compiled `20` core Q&A items in `docs/PRESENTATION_OUTLINE.md` `§5`, cross-linked to the `27`-category `54`-question bank and `84` slide interruptions in `docs/thesis_defense_trainer.html`.)
- [x] Identify and prepare diagrams and visual explanations needed for the slides. (Mapped existing repo figures `docs/figures/ch3_highway_fast_env.png`, `docs/figures/ch3_pbrs_architecture.png`, and `docs/figures/variation_d_two_level_architecture.png` alongside exact Canva table/chart specifications and verified `P1`-`P3` / `P5` numeric values.)
- [x] Verify that slides and scripts contain zero invented main-experiment results, keep pilot observations clearly labeled as pilot evidence, and introduce no added methodological or mathematical scope. (Confirmed `E01`-`E08` labeled `Fase 5 (Belum Dieksekusi)`, `pilot_v2/` labeled `Tertunda`, CPU execution `device="cpu"`, live `53/53` pytest passed `2026-12-07`, and zero em/en dashes, double hyphens, emojis, conjunction slips, or antislop buzzwords.)

**Exit criteria:** Complete presentation outline, Canva AI prompt block, slide content, speaker notes, and defensible examiner Q&A document.

## Pass 6: Interactive thesis learning and defense application

**Status:** [x] Complete (2026-12-07, revised for `8 December 2026` defense; rebuilt `docs/thesis_defense_trainer.html` into 3 Tracks, 14 views, 5-part topic rhythm, Presentation Mode with `14 X 6 = 84` interruptions + Resume Cues, Online Quick-Reference Mode, `27`-category `54`-item Question Bank, Mock Defense 90s timer, `24` flashcards, and `15`-MCQ quiz; verified via live `53/53` pytest, static/offline/`node --check`, `contrast-check.py`, 4-viewport `html_preview`, and Chrome CDP `CDP_ALL_12_CHECKS_PASS`; optional `pilot_v2/` numeric refresh queued after Pass 4 desktop reruns)  
**Objective:** Build a self-contained single-file interactive HTML educational application sourced from the finalized, approved thesis documentation to help Axel review, master, and defend the entire thesis before and during defense.

- [x] Confirm all underlying methodology and technical explanations from Passes 1-5 are finalized and approved before authoring content. (Passes 1-3, `53/53` live pytest verification on `2026-12-07`, and revised Pass 5 alignment verified complete before build, with deferred Pass 4 `pilot_v2/` reruns and unexecuted `E01`-`E08` disclosed explicitly across banners, Track 1-2 topics, Presentation Mode, and Question Bank warnings.)
- [x] Implement core study modules reorganized into **3 clearly separated tracks** (`Track 1: Start Here` `1.1`-`1.3`, `Track 2: Understand the Research` `2.A`-`2.F`, and `Track 3: Defense Practice` `3.1`-`3.5`), following a consistent **5-part topic rhythm** (`1. PAHAMI`, `2. LIHAT CONTOHNYA`, `3. HUBUNGKAN KE SKRIPSI`, `4. PERTAHANKAN DI SIDANG`, `5. UJI DIRI`) across all 9 learning topics (`18` inline self-checks).
- [x] Build interactive learning and defense features in a single self-contained offline HTML file: Base Reward Calculator, interactive 3-lane SVG PBRS lab, clickable `(5, 5)` `KinematicObservation` inspector, `2 X 2 X 2` `RQ1`-`RQ4` explorer, `P2` parity toggle, `P5` runtime SVG bar chart, **14-slide Presentation Mode** synced to `docs/PRESENTATION_OUTLINE.md` with **`6` categorized interruptions per slide (`84` total, zero slide-deferrals, follow-ups + Resume Cues)** and Backup `B1`/`B2`, **Online Quick-Reference Mode** (`14 + B1/B2`), **Expanded `27`-category Question Bank (`54` items across all `8` styles)**, **Mock Defense 90s timer + rubric**, `24` flashcards, `15`-MCQ diagnostic quiz, grouped global search across all 4 scopes, Light/Dark themes, and backward-compatible `localStorage` + JSON export/import/reset.
- [x] Verify technical consistency against authoritative project docs and test every interactive element, layout, and quiz flow before marking complete. (Live `.venv/bin/pytest` passed `53/53` (`154.55s`), `node --check` passed `0`, zero external URLs / `100vh` / `100dvh` / antislop violations, `24/24` Light & Dark palette pairs passed WCAG AA `contrast-check.py`, `4` `html_preview` viewports inspected clean (`1280` Light/Dark, `768`, `390`), and Chrome CDP passed `CDP_ALL_12_CHECKS_PASS` with `0` console/JS errors, `0` horizontal overflow, and `44px` min mobile tap targets.)

**Exit criteria:** Functional single-file interactive HTML learning and live-defense application with reviewed and accurate thesis content.

---

## Decision register (current baseline)

| ID | Decision | Current status |
|---|---|---|
| D01 | Main design is DQN/PPO × Original/PBRS × Fixed/Optuna | Confirmed |
| D02 | Main design has eight conditions after selecting one environment | Confirmed (`highway-fast-v0`) |
| D03 | Fixed settings are manually tuned and frozen, not blindly SB3 defaults | Confirmed (`configs/algorithms/{dqn,ppo}_fixed.yaml` post-Pilot P2) |
| D04 | SB3 defaults are retained as a reference/baseline for investigation | Confirmed (`experiments/pilot/P1_*` reference runs complete) |
| D05 | Optuna independently optimizes each algorithm × reward condition | Confirmed & enacted in Pass 3 (`Option A` retained; `N_trials = 30`, `T_trial = 25k`, `train_seeds = [200, 201]`, `K_val = 20`, `startup = 10`, `warmup = 60% (15k)`, DQN `gradient_steps = 1` & `train_freq in [1, 2, 4]`, PPO `ent_coef >= 1e-3` in `configs/main/hpo_*.yaml` and `src/hpo.py`) |
| D06 | PBRS potential parameters are not included in initial Optuna search | Confirmed (programmatically enforced in `src/hpo.py`) |
| D07 | Highway-v0 versus Highway-fast-v0 is resolved by pilot selection | Confirmed (`highway-fast-v0` selected post-Pilot P5) |
| D08 | Environment choice considers behavior, task semantics, throughput, and runtime | Confirmed (`10.35x`-`11.16x` speedup + traffic validity recorded) |
| D09 | PBRS adds a shaping term; original reward implementation remains intact | Confirmed (`max_step_additive_error = 0.0` in Pilot P3/P6) |
| D10 | Candidate `speed_headway_exp` potential needs investigation; not yet finalized | Confirmed (`alpha=0.5, bias=0.0` validated in Pilot P3 and frozen) |
| D11 | Five independent seeds is the initial planning target; higher count may be considered | Confirmed at Option B `N = 20` (`{1000..1019}` in 4 batches of 5 seeds: `{1000..1004}`, `{1005..1009}`, `{1010..1014}`, `{1015..1019}`) |
| D12 | Training budget initially considered around 200,000 timesteps; pilot may revise it | Confirmed at `T_train = 100,000` (`5x` P2/P3 horizon; Option B `N=20` + Pass 3 enacted `30 x 2`-seed HPO fits `~43.8-51.0 h`, `46.9 h` mid pre-`T3-07`, 2-parallel) |
| D13 | Pilot and main evaluation use fixed timestep intervals | Confirmed (`eval_freq = 10,000`, `checkpoint_freq = 25,000`) |
| D14 | Pilot evaluation starts around 10 episodes; main evaluation target 20 to 30 if feasible | Confirmed & enacted in Pass 3 (`K_eval = 10` pilot `{4000..4009}`, `20` periodic `{5000..5019}`, `30` disjoint final `{6000..6029}` in `src/evaluate.py --seed-set final` and `behavior.py`) |
| D15 | Final evaluation uses original unshaped reward | Confirmed (`0.00e+00` standalone eval parity verified in Pilot P6) |
| D16 | Evaluation includes performance, safety, learning efficiency, stability, and training cost | Confirmed & enacted in Pass 3 (`tau_R = 23.0` with `22.5` fallback, `tau_c = 0.10`, `consecutive = 2`, bootstrap `seed = 42` in `src/evaluation/analysis.py`, `src/analyze.py`, and `experiment_matrix.yaml`) |
| D17 | Factorial effects/interactions will be analyzed if data and assumptions support it | Confirmed (estimation-first `20`-seed per-cell outcomes, Mean/SD/Median/IQR/IQM, 95% bootstrap CIs & DiD comparisons; ART ANOVA and Welch/Mann-Whitney/Holm-Bonferroni/permutation tests removed) |
| D18 | Every meaningful session/decision is recorded in CHANGELOG.md | Confirmed |
| D19 | `AUTHOR_WRITING_STYLE.md` remains the writing-style authority | Confirmed |
| D20 | Persona/behavior files are for conversational mode, not a replacement for execution instructions | Confirmed |

## Current unresolved decisions

- [x] Exact research questions and directional hypotheses (`RQ0`-`RQ4`, two-sided `H1`-`H4` approved in `RESEARCH.md` §4 on `2026-11-30`).
- [x] Exact PBRS potential equation, input variables, scaling, bounds, and terminal treatment (`speed_headway_exp`, `alpha = 0.5`, `bias = 0.0`, `terminated` $\Phi=0$ validated in Pilot P3 `results/processed/pilot/p3/diag_*.json` and frozen).
- [x] Exact `highway-env` and `SB3` package versions: `highway-env 1.12.1`, `stable-baselines3 2.9.2`, `gymnasium 1.4.0`, `optuna 5.1.0`, `torch 2.15.0+cu132`, Python `3.12.16` (verified in `.venv` and `requirements-lock.txt`; see [`EXPERIMENT.md`](EXPERIMENT.md) §§2, 4).
- [x] Final selected environment variant and its complete configuration (`highway-fast-v0`, `configs/environments/highway_fast_v0.yaml`, selected in Pilot P5 `results/processed/pilot/p5/p5_comparison_summary.json`).
- [x] Exact fixed hyperparameters for DQN and PPO (`configs/algorithms/dqn_fixed.yaml` from `P2_DQN_T3` and `configs/algorithms/ppo_fixed.yaml` from `P2_PPO_T2`, frozen across `E01==E02` and `E05==E06`).
- [x] Optuna search spaces, sampler, objective, pruning policy, trial/compute budget (`configs/main/hpo_*.yaml`: Option B `N_trials = 40`, `T_trial = 25,000`, `eval_freq = 5,000`, `K_val = 20` `{300..319}`, `TPESampler(seed=42)`, `MedianPruner(n_startup_trials=10, warmup=40%)`, `option_a_raw_return`).
- [x] Final seed count (Option B `N = 20` `{1000..1019}`, executed in 4 batches of 5 seeds: `{1000..1004}`, `{1005..1009}`, `{1010..1014}`, `{1015..1019}`).
- [x] Main training timestep budget (`T_train = 100,000` timesteps per main run).
- [x] Checkpoint and evaluation frequency (`eval_freq = 10,000`, `checkpoint_freq = 25,000`).
- [x] Evaluation threshold (`tau_R = 20.0`, `tau_c = 0.10`, `consecutive = 2`, anchored to Pilot P1-P3 `highway-fast-v0` bounds).
- [x] Final statistical test tier (estimation-first `20`-seed per-cell data, Mean/SD/Median/IQR/IQM, 10,000-resample 95% bootstrap CIs, and difference-in-differences `Reward x HPO` comparisons without Welch/Mann-Whitney/Holm-Bonferroni/permutation tests or ART ANOVA; updated 2026-12-02).
- [x] Feasible schedule against the submission deadline (`2026-12-04` is Chapter III methodology defense only; Option B execution of `42.4-45.0 h` 2-parallel fits comfortably ahead of ~March 2027 final thesis defense).
- [x] Replay-buffer version-control decision (`**/replay_buffer.pkl` excluded in `.gitignore` lines 25-26 and confirmed by Axel on 2026-12-01; local `.pkl` checkpoints remain available for `--resume-from`).

### Open post-submission and pre-Phase-5 decisions (2026-12-06)

- [x] Pass 1 consistency register and action lists approved by Axel on 2026-12-06 (`P1-01` locked UAS title without `CANONICAL` or Fixed/Optuna; `P1-02` fill front-matter blanks after final print in `Stage 6.5`; `P1-04` Chapter III title `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`; `P1-05` exclude formal `H1`-`H4` hypotheses; `P1-06` exclude `IV`/`DV`/`CV` table; preserve submitted UAS section/table structure while syncing final thesis content through Chapter V; `DRAFT_REPORT.docx` provenance clarified).
- [x] Pass 2 recommendations (`M2-01` to `M2-07`) approved by Axel on `2026-12-06` (`"P2 approved, continue as recommended"`), and implemented across `src/`, `configs/`, `tests/`, `docs/EXPERIMENT.md`, and `docs/RESEARCH.md` in Pass 3 alongside `T3-06` to `T3-08` fixes (`53/53` pytest passed).
- [x] Pass 3 (`T3-01` to `T3-10` findings, `src/`/`configs/`/`tests/` repairs, and `53/53` pytest verification) closed upon Axel initiating Pass 4 on `2026-12-07`.
- [!] Repository hygiene and historical artifact conflicts identified on `2026-12-06`: deleted working-tree files `docs/DRAFT_REPORT_ORIGINAL.{md,docx,pdf}` (recoverable from commit `84e520d` and tag `backup/pre-phase0-cleanup`) vs Stage 0.1/0.5 preservation notes, `4` untracked non-portable PDF filenames in `papers/` vs Stage 0.2 inventory, uncommitted diffs since commit `84e520d`, and Git tracking policy for `docs/UAS_Edgi Axel_2023130007.docx`.
- [!] Institutional and advisor confirmations carried forward: `THESIS_GUIDE_2025.md` Bab II-IV subheading and APA 7th formatting alignment, post-print front-matter blanks (`SURAT PERNYATAAN BEBAS PLAGIAT`, `2027` year, refreshed `ABSTRAK`/`DAFTAR GAMBAR`/`DAFTAR TABEL` at `Stage 6.5`), and remaining `[VERIFY]` bibliographic entries in `docs/LITERATURE.md`.
- [!] **Pass 4 rerun-plan approval gate:** Awaiting Axel's approval for mandatory `R4-01` (`P4v2` 4-study HPO mini-pilot, `~50-55 min`) and `R4-02` (`P6v2` 8-condition check + `src.analyze` regeneration, `~5-6 min`), optional `R4-03` (`100k` Fixed DQN/PPO threshold & PPO-escape probe, `~25 min`), isolated `pilot_v2/` preservation layout, and execution host choice (`AxelZeed` Debian 13 laptop vs primary Ubuntu RTX 3050 desktop PC) before Phase 5 Stage 5.1 freeze.

## Phase review / change loop

At every phase boundary:

1. Review the evidence produced.
2. Revisit any earlier decision affected by the evidence.
3. Mark affected milestone tasks as reopened if necessary.
4. Update the authoritative specification.
5. Record the old decision, new decision, reason, evidence, and impact in `CHANGELOG.md`.
6. Obtain Axel's approval for methodological changes.
7. Continue only when the relevant gate is satisfied.

## Current handoff

**Date / Time:** 2026-12-07 13:16 +07:00  
**Current phase:** Revised Passes 5 and 6 Complete (`[x]`, prepared for `8 December 2026` online Chapter III defense), alongside Passes 1, 2, 3, and Interim `DRAFT_REPORT.{md,docx,pdf}` Sync (`[x]`); Pass 4 Pilot Reassessment (`[-]`, `4/6` done) paused at `[!] Pass 4 rerun-plan approval gate` with `pilot_v2/` reruns deferred to the primary Ubuntu desktop PC (`Ryzen 3 3100`) ahead of Phase 5 Stage 5.1.  
**What has been done:**
- **Passes 1-3 (`[x]`):** Audited submitted UAS (`docs/UAS_Edgi Axel_2023130007.docx`), validated feasibility/runtime (`~46.9 h` 2-parallel under `30 x 2`-seed HPO), enacted Pass 2/3 code and config repairs (`M2-01` to `M2-07`, `T3-01` to `T3-10`), and re-verified **`53/53` `pytest` passed** live on `2026-12-07` (`154.55s`).
- **Pass 4 Part 1 (`[-]` `4/6`):** Audited all `39` pilot runs, `4` HPO studies, `30` pilot configs, and `55` processed pilot files; classified `P1`/`P3`/`P5` reusable, `P2` valid with `P1-13` checkpoint reconciliation (`T2 = 20.324` / `23.3%` crash vs `T3 = 19.964` / `16.7%` crash), and scoped minimum desktop reruns (`R4-01` `P4v2`, `R4-02` `P6v2` + `analyze`, optional `R4-03` `100k` threshold probe) into isolated `pilot_v2/`.
- **Pass 5 Revised (`[x]` `2026-12-07`):** Updated `docs/PRESENTATION_OUTLINE.md` (`706` lines) keeping the exact 14-slide Canva mapping and 4 corrected titles (Slide 8, Slide 11 `[PILOT P1-P3]`, Slide 12, Slide 13), adding explicit `8 Desember 2026` dates, Pass 1-3/`53/53` pytest status, `(5, 5)` observation vs `2 X 2 X 2` factorial guardrails, and a dedicated copy-paste **Canva AI Prompt** section (`§6`) plus B1-B2 backup recommendations.
- **Pass 6 Revised (`[x]` `2026-12-07`):** Rebuilt `docs/thesis_defense_trainer.html` (`393,960` bytes) with **3 separated learning tracks** (`Track 1: Start Here`, `Track 2: Understand the Research A-F`, `Track 3: Defense Practice`), consistent **5-part topic rhythm** across all 9 learning topics (`18` inline self-checks), **14-slide Presentation Mode** synced to `PRESENTATION_OUTLINE.md` with **`6` categorized interruptions per slide (`84` total, zero deferrals, follow-up + Resume Cues)** + Backup B1/B2, **Online Quick-Reference Mode**, **`27`-category `54`-question Bank** across all `8` styles (with evidence warnings), **Mock Defense 90s timer**, `24` flashcards, `15`-MCQ quiz, and grouped search; verified live via `node --check`, `24/24` WCAG AA `contrast-check.py`, `4` `html_preview` captures, and headless Chrome CDP (`CDP_ALL_12_CHECKS_PASS`, `0` errors).
- **Interim Pass 1-3 Manuscript Sync (`2026-12-07`):** Synced `docs/DRAFT_REPORT.{md,docx,pdf}` cleanly while keeping `docs/UAS_Edgi Axel_2023130007.docx` untouched.

**What has not been done:**
- Axel's manual Canva slide update using the `§6` Canva AI Prompt and `docs/figures/*.png` before tomorrow's (`8 December 2026`) online Chapter III presentation.
- Pass 4 Part 2 on the primary Ubuntu desktop PC (`Ryzen 3 3100`): Axel's sign-off at `[!] Pass 4 rerun-plan approval gate`, executing `R4-01`, `R4-02` (and `R4-03` if approved) into isolated `pilot_v2/` directories, updating `DRAFT_REPORT.*` and Pass 6 `Track 2-E` with post-rerun numbers, and closing Pass 4 (`[x]`).
- Phase 5 execution (`Stage 5.1` freeze tag, `4` Optuna studies, `160` main runs across `E01`-`E08`, `Stages 5.3-5.5`) and Phase 6 final manuscript completion (`March 2027` target).

**Expected next phase:** Axel copies the `§6` Canva AI Prompt from `docs/PRESENTATION_OUTLINE.md` to finalize the 14-slide Canva deck and studies/presents with `docs/thesis_defense_trainer.html` (`Track 1` -> `Track 2` -> `Track 3 Presentation Mode` & `Referensi Cepat`) for tomorrow's (`8 December 2026`) online defense; afterward, execute Pass 4 `pilot_v2/` reruns on the desktop PC (`Ryzen 3 3100`) before Phase 5 Stage 5.1.  
**Do not start:** Executing `pilot_v2/` reruns on this laptop (`AxelZeed`), modifying `docs/UAS_Edgi Axel_2023130007.docx`, or launching Phase 5 main training before Pass 4 exit gate and Stage 5.1 freeze.

## Phase 0 execution run log (2026-11-30, WIB +07:00)

1. **~00:37-00:46 WIB | Repo, Git & Environment Inspection:** Verified `main` branch, `origin` remote (`git@github.com-personal:edgiaxel/Thesis.git`), Python `3.12.16` `.venv` (`gymnasium 1.4.0`, `highway-env 1.12.1`, `stable-baselines3 2.9.2`, `optuna 5.1.0`, `torch 2.15.0+cu132` CUDA active), `HighwayEnv`/`HighwayEnvFast` configs & reward code, and `SB3 2.9.2` `DQN`/`PPO` `__init__` signatures.
2. **~00:50 WIB | Stage 0.1 Signed Git Baseline:** Created `.gitignore` and `.gitattributes`, confirmed `!! .venv/`, created signed commit `439bad39a3b06b0c6200e9021dca3a18410b6694` (`Good "git" signature`) and tag `backup/pre-phase0-cleanup`.
3. **~00:50 WIB | Stage 0.2 Corpus Deduplication & Renaming:** Ran pre/post Python SHA-256 and `pdfinfo` verification across all 103 initial PDFs -> deleted 5 duplicates (`1` byte-identical, `4` Ghostscript near-duplicates) -> renamed and verified 98 portable PDFs (`STAGE_0_2_PASS`).
4. **~00:52-00:58 WIB | Stage 0.3-0.4 Extraction & Targeted Paper Verification:** Generated `corpus_extract.txt` across 98 PDFs, visually inspected 10 rendered pages of `Ng_1999`, checked package metadata (`pip show`), and verified targeted sections (`Ghasemi_2025` §3.6, `Liu_2026` §6.1-8.2, `Muller_2025` §5, `Ito_2026`, `Ozkaya_2026`, `Ye_2026`, `Pineau_2020`).
5. **~00:54-01:08 WIB | Literature Synthesis, Stage 0.5 Reconciliation & Final Verification Gate:** Populated `docs/LITERATURE.md` (§§1-6), reconciled `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, and `README.md`, synchronized `docs/MILESTONES.md` and `docs/CHANGELOG.md`, ran the automated corpus/citation/antislop/preservation verification gate (`VERIFICATION_GATE_PASS`), and created signed commit `33fecb365a2a3b7ab252718fc25745c22d74c73f` on `main` (without pushing).

## Phase 1 execution run log (2026-11-30, WIB +07:00)

1. **~01:22-01:24 WIB | Phase 1 Context & Code Verification Run:** Read `MILESTONES.md` Phase 1 checklist, `RESEARCH.md`, `EXPERIMENT.md`, `DRAFT_REPORT_ORIGINAL.md`, `THESIS_GUIDE_2025.md`, `AUTHOR_WRITING_STYLE.md`, `ALGORITHMS.md`, and `HIGHWAY_ENV.md`; inspected installed `.venv` code for `SB3 2.9.2` `DQN.train`, `PPO.train`, and `RolloutBuffer.compute_returns_and_advantage`, plus `highway-env 1.12.1` `HighwayEnv._rewards`, `HighwayEnv._reward`, `KinematicObservation`, and `DiscreteMetaAction.ACTIONS_ALL`. Outcome: verified exact loss, GAE, normalization, clipping, and `(5, 5)` observation / `Discrete(5)` reward mechanics without guessing.
2. **~01:26-01:29 WIB | Phase 1 Authoritative Document Synthesis, Verification & Commit:** Rewrote `docs/RESEARCH.md` (§§1-10 covering Stages 1.1-1.4), cross-linked `docs/EXPERIMENT.md` §1, updated `README.md`/`MILESTONES.md`/`CHANGELOG.md`, passed post-edit verification (`PHASE_1_GATE_PASS`: 64 cites resolved, 0 antislop/preservation failures), and signed commit `b36208c7702edeac38c61641a65cd61a09084001` on `main`.

## Phase 2 execution run log (2026-11-30, WIB +07:00)

1. **~01:49-01:51 WIB | Environment Registration, `KinematicObservation` & Hardware Inspection:** Verified `gym.spec` for `highway-v0` (`HighwayEnv`) and `highway-fast-v0` (`HighwayEnvFast`) both have `max_episode_steps=None`, extracted all 29 resolved config keys and `info` schema, inspected `KinematicObservation.__init__/normalize_obs/observe`, verified `Vehicle.MAX_SPEED=40.0`, `AbstractLane.DEFAULT_WIDTH=4`, `AbstractEnv.PERCEPTION_DISTANCE=200.0`, `features_range` (`y`: `[-16,16]` vs `[-12,12]`), and local hardware (`8` CPU cores, `NVIDIA GeForce RTX 3050`).
2. **~01:50-01:51 WIB | Pre-Pilot Env-Only Throughput Benchmarks (`seed=42`, `IDLE` policy):**
   - Run 2a (`100` steps): `highway-v0` `30.669 s` (`3.26 steps/s`, `term=4, trunc=0`); `highway-fast-v0` `2.660 s` (`37.59 steps/s`, `term=5, trunc=1`).
   - Run 2b (`40` steps replication + reset time): `highway-v0` reset `0.014 s`, `40` steps in `12.245 s` (`3.27 steps/s`, `term=2, trunc=0`); `highway-fast-v0` reset `0.007 s`, `40` steps in `1.064 s` (`37.58 steps/s`, `term=1, trunc=1`) -> `11.53x` raw physics speedup.
3. **~01:54-01:56 WIB | Phase 2 Methodology Specification & Document Sync:** Specified `docs/EXPERIMENT.md` (§§1-10 covering Stages 2.1-2.5), cross-linked `docs/RESEARCH.md` (§§7.8, 10), updated `README.md`, and synchronized `docs/MILESTONES.md` and `docs/CHANGELOG.md` (followed immediately by post-edit verification gate and local signed commit on `main`).

## Phase 3 (Stages 3.1-3.3) execution run log (2026-11-30, WIB +07:00)

1. **~03:07-03:10 WIB | Hardware, OS, Pip Freeze, & Environment Probe:** Collected Ubuntu `26.04.1 LTS`, kernel `7.0.0-44-generic`, `AMD Ryzen 3 3100`, `32781208 kB` (`31.26 GiB`) RAM, `NVIDIA GeForce RTX 3050` (`6144 MiB`, driver `595.99.02`, CUDA `13.2`, cuDNN `9.26.0.51`), `.venv` `pip check` (`No broken requirements found`), and `HighwayEnv._is_terminated`/`_is_truncated` behavior across `highway-v0` and `highway-fast-v0`.
2. **~03:13-03:15 WIB | Clean Python 3.12 Dependency Lock & Install Verification:** Created `pyproject.toml` and `requirements.txt`, built clean venv `/tmp/thesis-clean-venv-test` with `python3.12 -m venv`, ran `pip install -r requirements.txt` and `pip check` (`No broken requirements found`), confirmed all 14 pinned package versions plus `torch.cuda.is_available() == True`, and froze 67 packages to `requirements-lock.txt`.
3. **~03:14-03:17 WIB | Architecture & Stage 3.3 Implementation:** Created 7 explicit YAML files under `configs/`, implemented `src/` (`utils/`, `rewards/`, `environments/`, `algorithms/`, `evaluation/`, `train.py`, `evaluate.py`, `analyze.py`), and authored `tests/test_environment.py`.
4. **~03:17-03:18 WIB | Dual-Venv Stage 3.3 Verification & Cleanup:**
   - `.venv/bin/python -m src.environments.verify`: `[PASS] highway-v0`, `[PASS] highway-fast-v0`, `24 shared keys, 5 differing keys`.
   - `.venv/bin/pytest -v tests/test_environment.py`: `12 passed in 13.68s`.
   - `/tmp/thesis-clean-venv-test/bin/pytest -v tests/test_environment.py`: `12 passed in 14.21s`.
   - `/tmp/thesis-clean-venv-test/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run`: exit 0 valid JSON (`dry_run=true`, `highway-fast-v0`), then removed `/tmp/thesis-clean-venv-test`.
5. **~03:18-03:20 WIB | Documentation Sync, Automated Gate, Signed Commit & Push:** Updated `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `README.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md`, verified preservation and antislop checks, signed commit on `main`, and pushed `origin main`.

## Phase 3 (Stages 3.3-3.6) execution run log (2026-11-30, WIB +07:00)

1. **~11:01-11:03 WIB | Laptop Host, Git, Venv & SB3 State Inspection:** Verified `Debian GNU/Linux 13 (trixie)`, `12th Gen Intel(R) Core(TM) i5-1235U` (12 threads), `15 GiB` RAM, CPU-only `torch 2.15.0+cu132` (`cuda=False`), `Python 3.12.16` `.venv`, `.venv/bin/pip check` (`No broken requirements found`), `git status` (`main...origin/main` at `92b2844`), SB3 `DQN`/`PPO` `_excluded_save_params`/`_setup_learn`, and Stage 3.3 `pytest -v tests/test_environment.py` (`12 passed in 15.08s`).
2. **~11:10-11:11 WIB | Initial Stages 3.3-3.6 Verification Run (`task-89`):** Ran `.venv/bin/pip check`, `.venv/bin/python -m src.environments.verify`, and `.venv/bin/pytest -v` across all 4 test files (`34 passed, 4 failed in 83.50s`). Diagnosed 3 defects: test bug passing `learning_starts` to PPO in `test_algorithms.py`, wrong JSON key `completed["git"]` instead of `completed["system"]["git"]` in `test_reproducibility.py`, and alphabetical tie-break on identical-timestep `step_0000020` vs `interrupted` in `CheckpointManager.latest_checkpoint`.
3. **~11:12-11:14 WIB | Post-Fix Full Verification Suite (`task-100`):** Fixed `CheckpointManager.latest_checkpoint` tie-break (`(timesteps, saved_at, name)`) and the two test assertions, then ran `.venv/bin/pip check` (`No broken requirements found`), `.venv/bin/python -m src.environments.verify` (`[PASS] highway-v0`, `[PASS] highway-fast-v0`, `24 shared keys, 5 differing keys`), `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py` (`38 passed in 100.82s`), `.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run` (exit 0 JSON), and verified no `experiments/`, `results/`, or `reports/` directory exists at repo root.
4. **~11:15 WIB | Documentation Sync & Final Check:** Updated `docs/EXPERIMENT.md`, `README.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md` with laptop hardware inventory, Stage 3.4-3.6 evidence, and run logs, preserving `MILESTONES.md` lines 10-17 and avoiding em dashes or AI-slop phrasing in new prose.

## Phase 6 (Stages 6.1-6.2 draft) execution run log (2026-11-30, WIB +07:00)

1. **~11:37-11:39 WIB | Original DOCX/PDF Structure Inspection & Reference Extraction:** Inspected `docs/DRAFT_REPORT_ORIGINAL.docx` XML styles, `sectPr`, `numbering.xml`, embedded `word/media/image1.png`, and 40-page `DRAFT_REPORT_ORIGINAL.pdf`, and extracted verified APA 7th entries from `docs/LITERATURE.md` §2.1 & §2.4.
2. **~11:45-11:49 WIB | Manuscript Authoring & Initial Export Diagnostics (`export_draft.py`):** Wrote `docs/DRAFT_REPORT.md` and `src/utils/export_draft.py`. Initial export hit `re.error` on `\u0302` in `re.sub` and LibreOffice rejecting `<ns0:Types>` / `<ns0:Relationships>` prefixes from stdlib ElementTree; patched `export_draft.py` to use a lambda replacement and preserve default OOXML namespaces cleanly.
3. **~11:49 WIB | First Generated Build + Citation Bijection Check:** Built 45-page `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` (`503,059` bytes), verified `4.00 cm` left / `3.00 cm` top-right-bottom A4 margins, `image1.png` + `footer1.xml` present, `64/64` citation bijection against `LITERATURE.md`, and rendered 6 PDF pages to `/tmp/draft_verify/` for visual review (`di mana` conjunction + `\{`/`\}` + `\theta^-` + `\widetilde` visual defects detected).
4. **~11:50-11:51 WIB | Typography Polish Build, Visual Re-check & Test Gate (`task-225`):** Fixed `di mana` -> `dengan` in `docs/DRAFT_REPORT.md` and `\{`/`\}`, `\theta^-`, and `\widetilde` handling in `src/utils/export_draft.py`, rebuilt `docs/DRAFT_REPORT.docx` and `docs/DRAFT_REPORT.pdf` (`45` pages, `0` raw LaTeX/Markdown/em-dash/`dimana`), visually confirmed `page-19.png` (`Tabel 2.1`) and `page-25.png`, and ran `.venv/bin/pytest -v tests/test_environment.py` (`12 passed in 16.13s`).
5. **~16:25-16:32 WIB | Manuscript Simplification, Nested-Span Fix & Doc Sync:** Simplified `docs/DRAFT_REPORT.md` to plain high-level Indonesian prose keeping only the two canonical PBRS equations in Section 2.2.7 (`F(s, s') = \gamma \Phi(s') - \Phi(s)` and `R'(s, a, s') = R(s, a, s') + F(s, s')`), removed both tables and all internal IDs/symbols, switched `×` to alphabet `X`, aligned 4 Rumusan Masalah 1-to-1 with 4 Tujuan Penelitian, fixed 4 nested bold-italic spans caught during PDF visual inspection, rebuilt `docs/DRAFT_REPORT.{docx,pdf}` (`44` A4 pages, `0` stray body formatting tokens, `65/65` 1-to-1 verified citations), and synced `docs/RESEARCH.md`, `docs/MILESTONES.md`, `docs/CHANGELOG.md`, and `README.md`.
6. **~20:42-20:44 WIB | Pre-Push Full Verification, Sync, Commit & Push (`task-9`):** Ran `.venv/bin/pip check` (`No broken requirements found`), `.venv/bin/python -m src.environments.verify` (`[PASS] highway-v0`, `[PASS] highway-fast-v0`), `.venv/bin/python -m src.train --config configs/experiments/pilot_template.yaml --dry-run` (exit `0` JSON), and `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py` (`38 passed in 56.57s`), updated `docs/CHANGELOG.md` and `docs/MILESTONES.md`, committed all Phase 3 (Stages 3.3-3.6) and Phase 6 (Stages 6.1-6.2) changes, and pushed `main` to `origin/main` for PC Phase 4 handoff.

## Phase 4 (Stages 4.1-4.6) execution run log (2026-12-01, WIB +07:00)

1. **~07:44-07:56 WIB | Stage 4.1 (Pilot P1 Default Baselines & Random Baselines):** Executed `P1_DQN_Original_Default` (`seeds 100, 101`, `20k` steps, `553.5 s` & `555.1 s`, `ret = 6.107` & `6.674`, `col = 1.00`) and `P1_PPO_Original_Default` (`seeds 100, 101`, `20k`/`20,480` steps, `592.1 s` & `589.9 s`, `ret = 21.320`, `col = 0.00`, `100% SLOWER`), plus `random_highway_fast_v0.json` (`ret = 8.144`, `col = 1.00`, `24.35 m/s`) and `random_highway_v0.json` (`ret = 5.398`, `col = 1.00`, `24.09 m/s`).
2. **~07:57-08:39 WIB | Stage 4.2 (Pilot P2 Manual Tuning & Fixed Freeze):** Executed `P2_DQN_T1_ReplayTargetEps` (`100, 101`: `276.5-276.7 s`, `ret = 6.107, 6.466`, `col = 1.00`), `P2_DQN_T2_FastLRGamma90Net256` (`100-102`: `285.6-292.3 s`, `ret = 21.560, 16.768, 19.712`, `col = 0.00, 0.60, 0.50`), `P2_DQN_T3_BalLRGamma95Net128` (`100-102`: `288.0-291.2 s`, `ret = 15.539, 22.047, 21.967`, `col = 0.50, 0.00, 0.00`), `P2_PPO_T1_RolloutCadence` (`100, 101`: `312.9-317.5 s`, `ret = 21.320`, `col = 0.00`), `P2_PPO_T2_Gamma95Ent01Net128` (`100-102`: `215.0-310.1 s`, `ret = 20.890, 21.587, 21.320`, `col = 0.10, 0.00, 0.00`), and `P2_PPO_T3_LR5e4Gamma90Net128` (`100, 101`: `303.5-307.0 s`, `ret = 20.185, 21.417`, `col = 0.10, 0.00`). Froze `P2_DQN_T3` into `configs/algorithms/dqn_fixed.yaml` and `P2_PPO_T2` into `configs/algorithms/ppo_fixed.yaml`; exported `results/processed/pilot/leg_a/`.
3. **~08:40-08:52 WIB | Stage 4.3 (Pilot P3 PBRS Diagnostics):** Executed `P3_DQN_PBRS_Candidate` (`100, 101`: `287.6 s, 292.1 s`, `ret = 20.690, 22.843`, `col = 0.20, 0.00`) and `P3_PPO_PBRS_Candidate` (`100, 101`: `308.5 s, 308.3 s`, `ret = 21.417, 21.347`, `col = 0.00`). Ran `src.rewards.diagnostics` and `src.evaluation.behavior` into `results/processed/pilot/p3/` (`max_additive_error <= 2.84e-14`, `terminated Phi=0`, occlusion `4.15%-6.00%`, `Phi` discrepancy `0.00028-0.00043`, shaping ratio `2.93%-4.44%`, `Q_init = -0.0740` vs `Phi = 0.2778`).
4. **~08:54-09:25 WIB | Stage 4.4 (Pilot P4 Optuna HPO Validation):** Implemented `src/hpo.py`, `src/evaluation/behavior.py`, `src/rewards/diagnostics.py`, `tests/test_hpo.py`, and executed `P4_DQN_Original_HPO` (`879.2 s`, `5/5`, best `t4 = 18.255`), `P4_DQN_PBRS_HPO` (`868.9 s`, `5/5`, best `t4 = 19.474`, `g=0.995`), `P4_PPO_Original_HPO` (`887.1 s`, `4/5` + `1` pruned, best `t0 = 21.120`), and `P4_PPO_PBRS_HPO` (`899.8 s`, `4/5` + `1` pruned, best `t0 = 21.120`, `g=0.9`).
5. **~09:25-10:41 WIB | Stage 4.5 (Pilot P5 Env Comparison & Selection):** Ran `10k`-step pairs (`n_envs = 4`, seeds `100, 101`): `P5_DQN_Original_HighwayFastV0` (`144.3 s, 143.2 s`), `P5_PPO_Original_HighwayFastV0` (`163.9 s, 163.6 s`), `P5_DQN_Original_HighwayV0` (`1469.9 s, 1506.2 s`), `P5_PPO_Original_HighwayV0` (`1825.8 s, 1830.7 s`), plus 8 behavior audits (`task-63`, `task-68`) and `p4_hpo_summary` / `p5_comparison_summary` exports. Locked `highway-fast-v0` (`10.35x` DQN / `11.16x` PPO speedup).
6. **~10:41-10:58 WIB | Stage 4.6 (Pilot P6 Defect Catch, Surgical Fix, Clean Rerun & Audit):** Initial P6 run (`task-95`, `60.2-83.2 s`) exposed a `1.37-2.87` eval parity mismatch on `P6_E03`/`P6_E04` caused by `ThesisTrainingCallback` evaluating at `num_timesteps == total_timesteps` before SB3's final `self.train()`. Patched `src/train.py` and `src/hpo.py` (with regression test in `tests/test_reproducibility.py`, `26/26` passed in `100.40 s`, `task-134`), wiped pre-fix P6 outputs, cleanly re-ran all 8 `P6_E01`..`P6_E08` conditions (`59.99-75.29 s`, `task-139`), ran standalone `src.evaluate` + `src.analyze` (`task-143`), and passed `p6_audit.json` (`8/8` `0.00e+00` parity, `55` pilot files reloaded, `255M` `experiments/pilot`).
7. **~10:59-11:08 WIB | Phase 5 Config Freeze, Full Test Suite & Doc Sync:** Froze `configs/experiments/experiment_matrix.yaml` and `12` `configs/main/*.yaml` files; verified `.venv/bin/pip check` clean, `src.environments.verify` `[PASS]`, `4` main fixed `--dry-run` + `load_experiment_matrix()` + `4` `load_hpo_config()` (`task-165`); fixed stale pre-pilot assertion in `tests/test_environment.py:273`, passed `47/47` pytest tests (`115.25 s`, `task-184`), and synchronized all authoritative documentation.

## Phase 6 (Stage 6.3 Chapter III & Option B sync) execution run log (2026-12-01, WIB +07:00)

1. **~22:45-22:50 WIB | Option B Code, Config & Doc Sync:** Added `main_test_target_n20` (`{1000..1019}`) to `src/utils/seeding.py`, `src/utils/config.py`, and `src/hpo.py`; updated `configs/experiments/experiment_matrix.yaml`, `configs/environments/*.yaml`, `configs/main/e01..e08` (`N=20`), `configs/main/hpo_e03..hpo_e08` (`n_trials=40`, `pruner_n_startup_trials=10`), `tests/test_hpo.py`, and `tests/test_reproducibility.py`; synced `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, and `README.md`.
2. **~22:48-22:52 WIB | Diagram Generation & DOCX Exporter Upgrade:** Created `src/utils/generate_ch3_diagram.py`, generated and visually verified `docs/figures/ch3_experiment_workflow.png` (fixing box title/margin clipping on v2), extended `src/utils/export_draft.py` with inline PNG embedding (`Gambar 3.1`), figure caption centering, and header-aware 4/5-column table widths.
3. **~22:51-22:55 WIB | Chapter III Manuscript Drafting, QA & Visual PDF Verification (`task-147`, `task-149`):** Updated `docs/DRAFT_REPORT.md` Chapters I-II (`§1.4` locked `highway-fast-v0`, `0` `[TBD]` in Bab I-III) and drafted full Chapter III (`§§3.1-3.8`, `Gambar 3.1`, `Tabel 3.1`-`3.7`); exported and visually inspected `docs/DRAFT_REPORT.{docx,pdf}` (`60` A4 pages, fixed column-wrap and `--resume-from` break, verified `BIB_TOTAL=65` 1-to-1 bijection and `0` raw TeX/MD/em-dash/`dimana`/pronouns); passed `.venv/bin/pip check`, `.venv/bin/python -m src.environments.verify`, `.venv/bin/pytest -v` (`47 passed in 81.50s`), `--dry-run` (`E01`, `E05`), and Debian 13 laptop read-back of all `56` CSV/JSON files under `results/processed/pilot/`.

## Phase 6 (Stage 6.3 Chapter III high-level revision, STMIK LIKMI alignment & figures) execution run log (2026-12-02, WIB +07:00)

1. **~06:13-06:34 WIB | STMIK LIKMI Precedent & Advisor Check:** Inspected `docs/THESIS_GUIDE_2025.md` and `reference/` past STMIK LIKMI theses (`Jevon 2025`, `Richardo 2026`, `Andikha 2020`, `Maichel 2016`), confirmed Form 4 ML research precedent (`CRISP-DM` process flowchart without GUI/Use Case overhead under advisor `Dr. Dhanny Setiawan, S.T., M.T.`) and domain-appropriate RL metrics over classification metrics.
2. **~06:38-06:43 WIB | Live `highway-fast-v0` Capture & 4 Chapter III Figures (`task-297`, `task-329`):** Upgraded `src/utils/generate_ch3_diagram.py` and generated four 300 DPI figures (`ch3_experiment_workflow.png` ISO flowchart, live `highway-fast-v0` frame `ch3_highway_fast_env.png` at `Seed 5013` step 13 with `v_ego=25.0 m/s`, `d_front=37.5 m`, `r_env=0.833`, `Phi=0.330`, `ch3_pbrs_architecture.png`, and `ch3_factorial_seeds.png`); visually inspected all 4 PNGs and resolved initial text/arrow border overlaps.
3. **~06:39-06:51 WIB | Exporter Upgrade, Chapter III Rewrite, Visual QA & Test Gate:** Upgraded `src/utils/export_draft.py` (advisor title `Dr.`, fenced pseudocode boxes, `max_cy`, 3/4-column weights), rewrote `docs/DRAFT_REPORT.md` front matter and Chapter III (`§§3.1-3.9`, `Gambar 3.1`-`3.4`, `Tabel 3.1`-`3.8`, `Pseudocode 3.1`-`3.2`, only 2 canonical PBRS equations, zero internal filenames), rebuilt `docs/DRAFT_REPORT.{docx,pdf}` (`65` A4 pages, `BIB_TOTAL=65`, zero stray tokens), visually inspected Lembar Pengesahan and Chapter III pages (`p40-40`, `p49-49`, `p52-52` after table/pseudocode wrap fix), synced `README.md`, `MILESTONES.md`, and `CHANGELOG.md`, and verified `.venv/bin/pip check` + `.venv/bin/pytest -v` (`47 passed`).
4. **~09:46-10:00 WIB | 11-Point Chapter III Revision, Plain Tables, PlantUML Flowchart, Terminology & Doc Sync:** Removed spare seed `201` (`optuna_train = [200]` in `src/utils/seeding.py` and `configs/experiments/experiment_matrix.yaml`); removed table cell shading (`<w:shd>`) and tuned `Tahap Pilot` column weights + `3.10` heading indent in `src/utils/export_draft.py`; deleted `docs/figures/ch3_factorial_seeds.png` and regenerated 3 figures in `src/utils/generate_ch3_diagram.py` (PlantUML Start-to-Finish `Gambar 3.1`, raw unannotated `Gambar 3.2`, simplified `Gambar 3.3`); rewrote `docs/DRAFT_REPORT.md` Chapters I-III (`§§3.1-3.10`, `Tabel 3.1`-`3.9`, `Gambar 3.1`-`3.3`, no pseudocode, primary PC only, `AUTHOR_WRITING_STYLE.md` italicized English terms, §3.4 two-stage Pilot `P1`-`P6` prose + `Tabel 3.5`, estimation-first IQM/bootstrap CI/DiD comparisons without Welch/Mann-Whitney/Holm-Bonferroni/permutation tests or `N=20` power claims); rebuilt and visually verified `docs/DRAFT_REPORT.{docx,pdf}` (`65` A4 pages, `0` `<w:shd>` body table tags, `65/65` APA citations); synced `EXPERIMENT.md`, `RESEARCH.md`, `README.md`, `MILESTONES.md`, and `CHANGELOG.md`; and verified `.venv/bin/pip check` + `.venv/bin/pytest -v` (`47 passed in 154.33s`).
5. **~11:20-11:58 WIB | Chapter III 7-Point Structural Polish (Sequential Numbering, Per-Pilot Subsections, Moved Flowchart & Plain Clarifications):** Removed `3.2.1`-`3.2.2` in `docs/DRAFT_REPORT.md` so `§3.2` leads straight into hardware (`Tabel 1`) and software (`Tabel 2`); converted all figures and tables to sequential numbering (`Gambar 1`-`3`, `Tabel 1`-`14`); broke `§3.4` into `3.4.1`-`3.4.6` (`Tabel 5`-`10`) with full `P2` `T1`-`T3` parameter details and relocated `Gambar 1` directly below `3.4.6`; clarified `§3.7` gamma alignment and 4-neighbor/`P3` numeric checks (removing `galat`) and removed F1/confusion-matrix discussion from `§3.10`; added column weights in `src/utils/export_draft.py`; rebuilt `docs/DRAFT_REPORT.{docx,pdf}` (`69` A4 pages, `0` `<w:shd>` body table tags, `4` DOCX media files); visually inspected rendered pages (`36`, `40`-`49`, `54`-`55`, `59`-`60`, `46` post-tweak); synced `RESEARCH.md`, `README.md`, `MILESTONES.md`, and `CHANGELOG.md`; and verified `.venv/bin/pip check` + `.venv/bin/pytest -v` (`47 passed in 102.18s`).

## Phase 6 (Stage 6.3 Chapter III readability & table restructuring revision) execution run log (2026-12-03, WIB +07:00)

1. **~13:05-13:09 WIB | Source Verification & Workflow Diagram Simplification:** Verified all pilot metrics (`results/processed/pilot/`), `requirements-lock.txt`, and `configs/` (`pbrs_speed_headway_exp.yaml`, `dqn_fixed.yaml`, `ppo_fixed.yaml`, `p2_*_algo.yaml`, `hpo_e03/e07*.yaml`, `highway_fast_v0.yaml`); replaced the PlantUML activity diagram in `src/utils/generate_ch3_diagram.py` with a clean two-branch matplotlib block workflow diagram (`docs/figures/ch3_experiment_workflow.png`, `268,482` bytes; removed `ch3_experiment_workflow.puml`) and visually verified the regenerated PNG.
2. **~13:10-13:16 WIB | Chapter III Readability Rewrite, Exporter Upgrade & Visual QA:** Rewrote `docs/DRAFT_REPORT.md` Chapter III (`§§3.1-3.10`), `DAFTAR GAMBAR`/`DAFTAR TABEL`/`DAFTAR SIMBOL`, `§1.4` item 4 (seed-`200` Optuna limitation), and `§1.6` item 3 into `25` focused single-purpose tables (`Tabel 1`-`25`), plain-first Indonesian explanations, English RL terminology (`*discount factor*`), zero `empiris`/`diskonto`/redundant `*Sumber:` in Ch3, moved `highway-v0` vs `highway-fast-v0` comparison (`Tabel 16`) into `P5`, simplified `P6` (`Tabel 18`) and `§3.9`, and separated comparison questions (`1.`-`4.`) in `§3.10`. Updated `src/utils/export_draft.py` (column weights for `2`-`7` cols, right-aligned numeric cols, vertical category merging in `Tabel 2`, post-table/figure spacing), caught and fixed nested `***` caption tokens and `Tabel 17` header wraps via rendered PDF inspection (`/tmp/ch3_rev_qa` deleted after verification), and rebuilt `docs/DRAFT_REPORT.docx` (`908,840` bytes) and `docs/DRAFT_REPORT.pdf` (`75` A4 pages, `1,047,876` bytes) with `0` stray asterisks/em-dashes/`dimana`/`_{`/`empiris`/`diskonto`/`*Sumber:` in Ch3.
3. **~13:17-13:19 WIB | Full Test Verification & Document Sync (`task-185`):** Passed `.venv/bin/pip check` (`No broken requirements found.`) and `.venv/bin/pytest -v` (`48 passed in 64.67s`) without modifying experiment code, configs, or pilot results; synchronized `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md`.

## Phase 6 (Stage 6.3 supervisor-feedback Chapter III revision) execution run log (2026-12-04, WIB +07:00)

1. **~06:52-06:56 WIB | Pilot Data Verification & Chronological Workflow Diagram (`task-56`):** Inspected `results/processed/pilot/{p1,p2,p3,p4,p5,p6}` and `docs/DRAFT_REPORT.md` to verify exact P1-P6 counts, SDs, lane-change means, and shaping ratios (`2,93%`-`4,44%`). Rebuilt `generate_workflow_diagram()` in `src/utils/generate_ch3_diagram.py` (`docs/figures/ch3_experiment_workflow.png`, `513,736` bytes) into a chronological 10-stage diagram (`Mulai` -> `Persiapan & Rancangan Faktorial 2 X 2 X 2` -> `Pilot P1`..`P6` with decisions -> `Jalur Fixed` / `Jalur Optuna` -> `Eksperimen Utama` -> `Evaluasi Akhir & Analisis` -> `Selesai (Kesimpulan)`) and visually verified the PNG.
2. **~06:56-07:01 WIB | Chapter III Structural Rewrite, Exporter Column Profiles & Visual PDF QA (`task-88`):** Renamed Chapter III to `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` (`§1.6` item 3 synced), moved `Gambar 1` into `§3.1`, removed `Tabel 4` variable table from `§3.3`, restructured `P1`-`P6` (`§§3.4.1-3.4.6`) around tested setup / result / decision, placed `Gambar 2` PBRS loop in `§3.4.3` and simplified `P3` (`Tabel 10`) and `P6` (prose only), separated metrics into clean columns across `Tabel 4`-`22`, moved `SB3 vs Fixed` (`Tabel 16`-`17`) into `§3.6`, simplified `§3.7` and `§3.9`, clarified Optuna bounded search in `§3.8`, and grouped `Tabel 22` (`§3.10`) across all five metric categories. Updated `src/utils/export_draft.py` column weights, rebuilt `docs/DRAFT_REPORT.docx` (`1,118,300` bytes) and `docs/DRAFT_REPORT.pdf` (`70` A4 pages, `1,173,971` bytes), verified `0` em dashes / ` -- ` / `dimana` / `empiris` / `diskonto` / `*Sumber:` / `<w:shd>` / `**` / `_{`, and visually inspected rendered Chapter III PDF pages (`p-37`, `p-38`, `p-43..50`, `p-52..53`, `p-55`, `p-58`, `p-61` in `/tmp/ch3_rev2_qa`, deleted after QA).
3. **~07:00-07:02 WIB | Full Test Verification & Document Sync (`task-90`):** Passed `.venv/bin/pip check` (`No broken requirements found.`) and `.venv/bin/pytest -v` (`48 passed in 122.41s`) with zero changes to experiment/training/HPO/reward/config files; synced `docs/RESEARCH.md`, `README.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md`.
4. **~13:58-14:15 WIB | Four Workflow Diagram Variations (Editable SVG + 300-DPI PNG):** Audited `docs/Flow_Diagram_Horizontal.png` and `docs/Flow_Diagram_Vertical.png` against `docs/DRAFT_REPORT.md` §§3.1-3.10; created `src/utils/generate_workflow_variations.py` generating four distinct monochrome academic SVGs + `rsvg-convert` PNGs under `docs/figures/variations/` (`variation_a_research_pipeline`, `variation_b_pilot_decision_pipeline`, `variation_c_swimlane_experimental`, `variation_d_two_level_architecture`) representing `E01`-`E08` strictly as independent parallel conditions converging into unshaped deterministic evaluation; visually inspected all four PNGs, fixed Variation D evaluation-arrow targeting and spacing/label polish across A-D, re-verified cleanly, and synced `docs/CHANGELOG.md` and `docs/MILESTONES.md`.
5. **~22:13-22:32 WIB | Pre-Submission Audit & Safe Chapter I-III Repair (`task-213`, `task-350`):** Executed source, config, and live `SLOWER` baseline verification (`20.77`-`21.32` return at `20.03 m/s`, `0.0%` col), backed up `docs/DRAFT_REPORT.{md,docx,pdf}`, `docs/LITERATURE.md`, and `src/utils/export_draft.py` to `scratch/backup_pre_audit_20261204/`, emitted two-part Audit Report table, added upright math tokens in `src/utils/export_draft.py`, repaired `DRAFT_REPORT.md` (`DAFTAR SIMBOL`, `§1.6` #3, Variation D `Gambar 1` link, `§3.4.3` *telescoping* & step stats, `§3.7.1` passive floor, `§3.7.2`-`§3.7.3` exact `speed_headway_exp` math & collision handling, `§3.8`-`§3.9` HPO/seed limitation disclosures, `§3.10` `90.000` AUC denominator, `Hipotesis 1`-`4` mapping, bootstrap assumptions, and 4 verified references synced with `LITERATURE.md`), rebuilt & visually checked `docs/DRAFT_REPORT.{docx,pdf}` (`74` pages, `0` stray backslashes/em-dashes/broken asterisks), passed `.venv/bin/pip check` + `.venv/bin/pytest -v` (`48 passed in 76.27s`), and updated `docs/CHANGELOG.md` + `docs/MILESTONES.md`.
6. **~23:05-23:40 WIB | `DRAFT_REPORT_SUBMIT.docx` Audit, OOXML Revision & DQN `buffer_size` Fix:** Backed up original `DRAFT_REPORT_SUBMIT.docx` (`SHA-256: f7c1670794444e75f19cfe9aa75fad6c6e11d718831772e42bd8b19364b0fe70`); updated Phase 5 `configs/main/hpo_e03_dqn_orig.yaml` and `configs/main/hpo_e04_dqn_pbrs.yaml` `buffer_size` to `[10000, 20000, 50000]` (preserving `configs/pilot/p4_*` untouched) and synced `docs/EXPERIMENT.md` & `docs/DRAFT_REPORT.md`; generated `docs/DRAFT_REPORT_SUBMIT_REVISED.{docx,pdf}` (`62` pages) via OOXML script (`50/50` TOC entries, dynamic `iii`/`iv` Roman footers, `§1.6` fix, `§3.4.3`/`§3.7`/`§3.8`/`§3.9`/`§3.10` math & disclosures, `Tabel 18`/`22` header repeat & `cantSplit`, `Hipotesis 1`-`4` `a.-d.`, `65/65` APA citation bijection & ordering swaps, 5 completed bibliography entries); visually inspected rendered pages and passed `load_hpo_config`, `.venv/bin/pip check`, and `.venv/bin/pytest -v` (`48 passed`).

## Post-submission Pass 1 execution run log (2026-12-06, WIB +07:00)

1. **~22:30-22:35 WIB | Read-Only OOXML Extraction, Structural Diff & Ground-Truth Audit:** Extracted `337` body paragraphs/SDTs, `22` tables, `4` media entries, `6` footers, and `65` `DAFTAR PUSTAKA` references from `docs/UAS_Edgi Axel_2023130007.docx`; generated a `138`-line structural diff against `docs/DRAFT_REPORT.docx` and cross-checked `docs/DRAFT_REPORT.md`, `docs/RESEARCH.md`, `docs/EXPERIMENT.md`, `requirements-lock.txt`, `configs/`, `src/rewards/pbrs.py`, `src/hpo.py`, `src/evaluation/analysis.py`, and `results/processed/pilot/` (`p1`-`p6`, `leg_a`). Verified `65/65` bidirectional citation presence (`0` uncited, `0` missing), `3` APA 7th §9.46 ordering errors, `5` incomplete bibliography entries, Pilot P2 `Tabel 8` pre-/post-final-`train()` mixed sources, working-draft drift (`§3.10 -> §2.2.11` dangling hypothesis pointer, `seed = 42` vs `analysis.py` `seed = 0`, `EXPERIMENT.md` §7.3 `T_train` vs `90,000` AUC span, `DRAFT_REPORT.md` `Huang`/`Mnih` sort order), and `13` un-hypothesized/contradictory manuscript items (`P1-01` to `P1-24`).
2. **~22:39-22:42 WIB | Pass 1 Register, Milestone Reopening & Handoff Sync:** Updated `docs/MILESTONES.md` with the `24`-row Pass 1 discrepancy register (`P1-01` to `P1-24`), separated final-thesis correction and presentation clarification lists, Pass 1 exit gate `[!]`, reopened Phase 0/4/6 tasks (`[-]`), and `2026-12-06 22:39 +07:00` handoff; prepended dated Pass 1 entry to `docs/CHANGELOG.md` without modifying `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.*`, specs, configs, code, or pilot results.

## Post-submission Pass 2 execution run log (2026-12-06, WIB +07:00)

1. **~22:57-22:59 WIB | Pilot Metadata, Timestamp Overlap, & HPO SQLite Audit:** Parsed all `39` `experiments/pilot/**/run_metadata.json` (`P1`: 4, `P2`: 15, `P3`: 4, `P5`: 8, `P6`: 8), `eval_summary.csv`, `eval_episodes.csv`, and all `4` `P4` Optuna studies (`20` `trials.csv` rows + `optuna_study.db` `datetime_start`/`complete`). Verified 2-parallel concurrency across `P2`-`P6` except solo `P2_PPO_T2/seed_102` (`215.03 s` solo vs `309.49 s` 2-parallel -> `1.439x` per-job SMT contention, `0.695x` solo factor, `1.390x` net 2-parallel speedup), `+0.05%` DQN / `-0.36%` PPO paired PBRS wall-clock delta at `20k` steps, and caught `P4_PPO_*_HPO` `4/5` completed trials tying at `21.12022` (`100% SLOWER`, `20.025 m/s`, `ent_coef <= 1.77e-4`) while active `T3` was pruned at `8,000` steps.
2. **~22:59-23:02 WIB | Component Timing Model & Option B Recalculation:** Fit training vs single-env eval step rates (`~35.0 s / 1k` eval steps 2-parallel) across `4k` (`P6`), `10k` (`P5`), and `20k` (`P2`/`P3`) runs; recomputed Option B baseline (`39.6-46.5 h` 2-parallel, central `42.5 h`; `55.1-64.8 h` true 1-job solo, central `59.2 h` vs prior mislabeled `84.7 h` worker-hours; `85.0` worker-h, `158-186` physical core-h, `0` GPU-h, `<3 GiB` RAM, `~4.5 GB` disk with `~3.52 GB` max replay buffers at `<= 50k`, up to `21.69M` total env interactions), recommended `30 x 2`-seed HPO (`~46.9 h` 2-parallel), and apples-to-apples `highway-v0` Option B (`~457.4 h` 2-parallel / `~635.6 h` solo).
3. **~23:03 WIB | SB3 2.9.2, Evaluate CLI, & P2/P3 Curve Verification:** Inspected installed `OffPolicyAlgorithm.learn`/`collect_rollouts`, `src/train.py`, `src/hpo.py`, `src/evaluate.py`, `src/evaluation/evaluator.py`, and `src/evaluation/analysis.py`, plus `P1`-`P3` peak/final speed-return profiles; confirmed `src/evaluate.py:44` loads `20` periodic `eval_seeds` (`5000..5019`) instead of `30` final seeds (`M2-05`).
4. **~23:05-23:12 WIB | Pass 1 Closure, Pass 2 Documentation Sync & Gate Verification:** Closed Pass 1 (`[x]` with Axel's overrides), updated `docs/MILESTONES.md`, synchronized `docs/RESEARCH.md` and `docs/EXPERIMENT.md`, prepended the Pass 2 entry in `docs/CHANGELOG.md`, and verified untouched hashes plus zero antislop violations without editing manuscripts, configs, code, or pilot outputs.

## Post-submission Pass 3 execution run log (2026-12-06, WIB +07:00)

1. **~23:16-23:20 WIB | Baseline Hash Lock, Live Runtime Probes & Technical Audit:** Verified baseline SHA-256 digests on untouched documents, fixed/pilot/base configs; matched `67/67` `requirements-lock.txt` pins against `.venv` (`0` mismatches); and ran live `.venv` Python probes confirming `DummyVecEnv` `terminated` (`phi_next = 0.0`) vs `truncated` (`raw_phi_next`) handling, `P3` `train_episodes.csv` collision+horizon boundary steps (`2` in `P3_DQN`, `4` in `P3_PPO`, all handled cleanly as terminal), `SB3 2.9.2` proportional `exploration_fraction` & DQN mid-decay resume state preservation (`eps = 0.5250` at `25/100`), and `P6_E04`/`P6_E08` sampled `gamma -> gamma_shaping` propagation (`0.995` / `0.9`), while uncovering technical bugs `T3-06` to `T3-08` in `src/hpo.py` and `src/utils/config.py`.
2. **~23:20-23:26 WIB | Enactment of Approved Pass 2 Repairs & Code/Config Bugfixes:** Edited `src/utils/seeding.py`, `src/utils/config.py`, `src/hpo.py`, `src/evaluate.py`, `src/evaluation/behavior.py`, `src/train.py`, `src/evaluation/analysis.py`, `src/analyze.py`, `configs/experiments/experiment_matrix.yaml`, and all `12` `configs/main/{e01..e08,hpo_*}.yaml` files, plus added `5` regression tests across `tests/test_hpo.py` and `tests/test_reproducibility.py`.
3. **~23:26-23:29 WIB | Environment, Dry-Run, Package & Full Test Suite Verification (`task-339`, `task-340`):** Passed `.venv/bin/pip check` (`No broken requirements found.`), `.venv/bin/python -m src.environments.verify`, `load_experiment_matrix()`, `4/4` `load_hpo_config()`, `4/4` `train --dry-run` (`e01`, `e02`, `e05`, `e06`), and full `.venv/bin/pytest -v` (`53 passed in 86.77s`).
4. **~23:29-23:38 WIB | Pass 2 Closure, Specification Sync & Exit-Gate Check:** Closed Pass 2 (`[x]`), updated `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md` (`2026-12-06 23:29 +07:00` handoff + `T3-01` to `T3-10` register), corrected doc symbol names (`aggregate_experiment_runs()`, `OptunaPruningCallback`, `run_hpo_study()`), and passed `PASS_3_DOC_CLEAN_OK` without starting Pass 4 or Phase 5.

## Post-submission Pass 4 execution run log (2026-12-07, WIB +07:00)

1. **~00:15-00:16 WIB | Host & Pilot Artifact Inventory:** Verified current machine host `AxelZeed` (`Linux 6.12.107+deb13-amd64 x86_64`, `Intel Core i5-1235U`, `10` cores / `12` logical CPUs), `7` git commits ending at `84e520d`, `30` files in `configs/pilot/`, `39/39` completed `experiments/pilot/**/run_metadata.json` directories with `39/39` `checkpoints/final/model.zip` weights on disk, `4/4` `experiments/pilot/hpo/*` studies (`20` trials), and `55` files under `results/processed/pilot/`.
2. **~00:16-00:18 WIB | Pre-Fix vs Final-Checkpoint Parity Matrix & Config Diffs:** Audited `eval_summary.csv` against `checkpoints/final/model.zip` (`behavior_*.json`) across all `31` non-P4/P6 pilot runs (`0.000` drift on `P1` `4/4`, `P2_PPO` `7/7`, `P3_PPO` `2/2`, `P5_PPO` `4/4`; DQN checkpoint differences quantified including `P2_DQN_T2 s101` `+4.641` / `dC = -0.50` yielding 3-seed checkpoint means `T2 = 20.324` vs `T3 = 19.964`); confirmed `p2_dqn_t3_algo.yaml == dqn_fixed.yaml` and `p2_ppo_t2_algo.yaml == ppo_fixed.yaml` (`True`), `p4_*.yaml` vs Pass 3 `configs/main/hpo_*.yaml` diffs (`buffer_size`, `train_freq`, `gradient_steps`, `ent_coef.low`, `train_seeds`, `warmup`, `n_trials`, `val_eval_seeds`), `p6_*.yaml` lack of `final_eval_seeds` and hardcoded `best_trial_id`, and `p6_audit.json` (`all_checks_passed: True`, `55` reloaded files).
3. **~00:18-00:19 WIB | `P3` Diagnostics, `P4` Trial Table, Aggregated CSV Schema & `tau_R` Check:** Verified `P3` `diag_*.json` (`max_step_additive_error = 0.0`, `terminated_phi_next_nonzero_count = 0`, shaping ratio `2.93%-4.44%`), `P4` `trials.csv` (`20` trials showing `4/5` `P4_PPO` trials at `21.12022` / `20.025 m/s` plus `1` pruned trial), pre-Pass-3 columns in `results/processed/pilot/{all,p6}/per_condition_summary.csv`, and `compute_timesteps_to_threshold(..., tau_c=0.10, consecutive=2)` showing `0/13` `20k` `P2`/`P3` runs reach `tau_R = 22.5` or `23.0`.
4. **~00:21-00:24 WIB | Pass 3 Closure, Pass 4 Documentation Sync & Gate Verification:** Closed Pass 3 (`[x]`), documented the `7`-group pilot classification matrix, `pilot/` vs `pilot_v2/` preservation layout, post-rerun verification plan, and `R4-01` to `R4-03` rerun proposals across `docs/MILESTONES.md`, `docs/EXPERIMENT.md`, `docs/RESEARCH.md`, and `docs/CHANGELOG.md` (`2026-12-07 00:21 +07:00`), and passed `PASS_4_AUDIT_GATE_OK` without modifying code, configs, pilot outputs, or manuscripts.

## Post-submission Pass 5 and Pass 6 execution run log (2026-12-07, WIB +07:00)

1. **~00:43-00:49 WIB | Canva Template Inspection, Pilot Data Check & Palette Contrast Gate:** Extracted text (`pdftotext`) and rendered all `14` slides (`pdftoppm`) of `docs/THESIS - FINAL TERM.pdf`, inspected all `14` slide layouts and existing figures under `docs/figures/`, verified remaining `P2` `behavior_*.json` / `P5` / `P6` pilot CSVs, recorded baseline `SHA-256` checksums on `7` immutable reference files, and verified `48` Light/Dark text and UI-border color pairings via `contrast-check.py` (normal text `>= 5.74:1`, UI borders `>= 4.20:1`).
2. **~00:50 WIB | Pass 5 Presentation Outline Authoring:** Created `docs/PRESENTATION_OUTLINE.md` mapping all `14` slides to Axel's Canva template in Axel's writing voice (`docs/AUTHOR_WRITING_STYLE.md`) with short bullet points, figure/table/chart specs, speaker cues, Backup Slides B1-B2, a 1-page rationale cheat-sheet, and `20` evidence-backed Q&As.
3. **~00:54-00:57 WIB | Pass 6 Standalone HTML Trainer Build & Visual Preview Refinement:** Built `docs/thesis_defense_trainer.html` (`12` modules, interactive Reward/PBRS/Observation/Factorial labs, `P2` parity toggle, `P5` SVG chart, `24` flashcards, `15`-MCQ quiz, `20` mock examiner prompts with 90s timer, Light/Dark themes, global search, JSON backup). Resolved two caught defects via `html_preview` visual inspection: removed `100dvh` viewport locks and non-fixed mobile quickbar overlap, sequentially ordered sidebar groups `01`-`12`, and added `[hidden] { display: none !important; }`; verified clean renders at `1280` Light, `1280` Dark, `768`, and `390` (`0` console messages).
4. **~00:58 WIB | Live Headless Chrome CDP Verification & Documentation Sync:** Executed live `/usr/bin/google-chrome` CDP click-through across all `12` modules, calculators, toggles, flashcard/quiz/timer flows, invalid-JSON import error state, reset modal, and `768`/`390` responsive layouts (`CDP_ALL_PASS`, `0` console errors, `0` exceptions, `0` horizontal overflow, `44px` min mobile tap target); updated `docs/MILESTONES.md`, `docs/CHANGELOG.md`, and `README.md`, and completed post-edit copywriting, hash, and antislop verification.

## Post-submission Pass 1-3 DRAFT_REPORT sync run log (2026-12-07, WIB +07:00)

1. **~09:50-09:58 WIB | Submitted UAS vs Working-Draft Audit & Backup Lock:** Inspected `docs/UAS_Edgi Axel_2023130007.docx`, `docs/DRAFT_REPORT.{md,docx,pdf}`, and `src/utils/export_draft.py`; backed up `docs/DRAFT_REPORT.docx` to scratch (`SHA-256: 833789156c1781bc...`) and recorded baseline SHA-256 digests across `6` immutable files (`UAS`, `RESEARCH.md`, `EXPERIMENT.md`, `LITERATURE.md`, `PRESENTATION_OUTLINE.md`, `thesis_defense_trainer.html`) plus pre-sync `DRAFT_REPORT.{md,docx,pdf}`. Note: pre-edit `DRAFT_REPORT.docx` (`2026-12-04 23:53`) already exported to `76` double-spaced A4 pages in LibreOffice Writer (`pPrDefault` `line="480"`), whereas the earlier `62`-page `DRAFT_REPORT.pdf` (`2026-12-04 23:38`) predated that DOCX edit.
2. **~09:59-10:02 WIB | Pass 1-3 Sync in `DRAFT_REPORT.md` & Surgical OOXML Rebuild:** Applied all Pass 1-3 updates across `docs/DRAFT_REPORT.md` (`P1-01` title, `P1-04` long Bab III title, `P1-05` removal of `H1`-`H4`/`§2.2.11` hypotheses and reframe around `Rumusan Masalah 1`-`4`, `P1-07` `Tabel 16` `n_steps`/`tau`, `P1-09` `(0,0; 0,5]`, `P1-13`/`P1-14` `P2` parity + `SD=3,73`, `P1-15`/`P1-22` PPO `10.240`-step throughput & `457,4 h` `highway-v0` equivalence + `43,8-51,0 h` `2`-parallel / `61,0-71,0 h` solo runtime, `P1-16` P6 integration phrasing, `P1-17`/`M2-05`/`T3-04` disjoint `5000-5019` vs `6000-6029` seeds, `P1-18`/`M2-06` `90,000` AUC span, `P1-19`/`M2-01`/`T3-05` `tau_R = 23,0` + `22,5` fallback, `P1-20`/`M2-07` non-stratified percentile bootstrap `seed = 42`, `P1-21` `PyTorch 2.15.0+cu132`, `P1-23` Gambar 1 prose, `P1-24` APA `Huang`/`Mnih` swaps, `M2-02`/`T3-01` DQN `gradient_steps = 1` & `train_freq {1,2,4}`, `M2-03`/`T3-02` `30 x 2` seeds `[200, 201]` & `60%` warmup `15k`, `M2-04`/`T3-03` PPO `ent_coef >= 1e-3`, `T3-06`..`T3-08` resume/secondary-eval/auto-inherit notes). Applied matching surgical OOXML edits to `docs/DRAFT_REPORT.docx` (`sync_pass1_3_draft_docx.py`), added 6th `SD Return` column in `Tabel 8`-`9`, added `n_steps`/`tau` rows in `Tabel 16`, updated `Tabel 18`-`22` and `SDT[29]`, and ran 2-pass LibreOffice Writer PDF conversion (`77` pages, `50/50` TOC page numbers synced).
3. **~10:04-10:07 WIB | Visual PDF Verification, Column-Width Polish & Gate Check:** Inspected rendered PNG pages (`4, 5, 14, 35, 44, 45, 55, 59, 60, 61, 62, 64, 65, 66, 68, 69`), caught and fixed `Tabel 8`-`9` `SD Return` column insertion index order and header widths (`[1160, 1020, 960, 1180, 1580, 1300]` dxa) so every column aligns with zero mid-word wrapping, re-verified `p-44.png` & `p-45.png` cleanly, removed temporary `/tmp/draft_sync_check`, confirmed `6/6` immutable SHA-256 unchanged (`UAS = 002a510a6e1215db...`), `22` tables, `0` `<w:shd>` tags, dynamic Roman `iii`/`iv` footers, `50/50` TOC parity (`0` mismatches), `65/65` APA ordering/bijection in both `.md` and `.docx`, and zero forbidden dashes, emojis, or antislop buzzwords before syncing `docs/MILESTONES.md` and `docs/CHANGELOG.md`.


## Post-submission Pass 5 & Pass 6 defense-prep revision run log (2026-12-07, WIB +07:00)

1. **~12:57-13:01 WIB | Live Pytest Re-Verification & Baseline Guard:** Verified `experiments/` and `results/processed/` contain only `pilot/` (`E01`-`E08` and `pilot_v2/` not yet executed), recorded baseline `SHA-256` checksums on `7` immutable reference files (`UAS_Edgi Axel_2023130007.docx`, `DRAFT_REPORT.*`, `RESEARCH.md`, `EXPERIMENT.md`, `LITERATURE.md`), and ran `.venv/bin/pytest -v tests/test_environment.py tests/test_algorithms.py tests/test_pbrs.py tests/test_reproducibility.py tests/test_hpo.py` passing **`53 passed in 154.55s`**. Noted transparently that `docs/THESIS - FINAL TERM.pdf` is no longer present in `docs/`, preserving the verified 14-slide template mapping unchanged.
2. **~13:02-13:06 WIB | Pass 5 Revision (`docs/PRESENTATION_OUTLINE.md`):** Preserved the exact `14`-slide Canva mapping and corrected Slide 11 heading to `HASIL STUDI PENDAHULUAN [PILOT P1-P3]` alongside Slides 8, 12, and 13; aligned dates (`8 Desember 2026`), Pass 1-3 sync status, `(5, 5)` observation vs `2 X 2 X 2` factorial separation, and `53/53` pytest count; and appended `§6. Prompt Siap Pakai untuk Canva AI` instructing Canva to retain the existing 14-slide template without inventing a new visual identity.
3. **~13:08-13:17 WIB | Pass 6 3-Track Trainer Build, Chrome CDP & Multi-Viewport Verification:** Rebuilt `docs/thesis_defense_trainer.html` (`393,960` bytes) via modular scratch builders into `3` tracks (`Track 1` 3 modules, `Track 2` Sections A-F, `Track 3` 5 practice modules), consistent 5-part topic rhythm (`18` inline checks), 14-slide Presentation Mode with `84` categorized interruptions and Resume Cues plus Backup B1-B2, Online Quick-Reference Mode, `27`-category `54`-question Bank (`8` styles), Mock Defense 90s timer, `24` flashcards, `15`-MCQ quiz, and grouped search. Fixed one caught `defaultState().pbrsMastered` omission during live Chrome debugging and passed `node --check`, `24/24` WCAG AA `contrast-check.py`, `4` `html_preview` viewports (`1280` Light/Dark, `768`, `390`), and Chrome CDP `CDP_ALL_12_CHECKS_PASS` (`0` errors, `0` horizontal overflow, `44px` min mobile tap targets) before syncing `MILESTONES.md`, `CHANGELOG.md`, and `README.md`.
