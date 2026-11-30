# Research Milestones and Execution Tracker

**Project:** PBRS effects on DQN and PPO in a highway-driving RL environment  
**Researcher:** Axel  
**Current project deadline:** 4 December 2026, 23:59 WIB (as stated by researcher)  
**Document status:** Initial planning baseline; update throughout the project.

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
- [x] Do not delete old results until their contents and retention decision are recorded. (No historical results removed; `DRAFT_REPORT_ORIGINAL.md` preserved byte-for-byte.)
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
- [x] Rename verified papers using `Author_Year_ShortTitle.pdf`. (All 98 retained PDFs renamed cleanly.)
- [x] Use portable filenames (avoid Windows-invalid characters and control characters). (Verified zero spaces, colons, newlines, or non-ASCII characters across all 98 PDFs.)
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
- [x] Preserve the original draft; do not silently overwrite it. (Diff against `backup/pre-phase0-cleanup` verified empty.)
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
- [x] Define the research objectives. (`RO1`-`RO6` in `RESEARCH.md` §4.3.)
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
- [x] Measure wall-clock throughput and estimate training duration under a common timestep budget. (Observed pre-pilot IDLE stepping: `highway-v0` `3.26`/`3.27 steps/s` vs `highway-fast-v0` `37.59`/`37.58 steps/s` [`11.53x`]; `200k` single-env bounds `17.04 h` vs `1.48 h` in `EXPERIMENT.md` §2.3; full RL training throughput deferred to Pilot P5.)
- [-] Compare behavior, collision rate, speed, and learning feasibility. (In progress / deferred to Phase 4 Pilot P5 after Phase 3 code implementation.)
- [-] Select one environment based on task suitability and computational feasibility. (In progress / deferred to Phase 4 Pilot P5 after Phase 3 code implementation.)
- [-] Document the selection rationale and limits on generalization. (Selection protocol & generalization limits framework written in `EXPERIMENT.md` §2.4; final environment rationale awaits Pilot P5 outcomes.)
- [-] Update Phase 2 if pilot evidence requires it. (Awaits Phase 4 Pilot P1-P6 execution.)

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
- [x] Define factorial main-effect and interaction analysis. (Two-tier bootstrap/permutation/Holm-Bonferroni + secondary 3-way ANOVA / ART ANOVA in `EXPERIMENT.md` §8.1.)
- [x] Check statistical assumptions and sample-size limitations. (Shapiro-Wilk, Levene, and explicit $N=5$ power boundary in `EXPERIMENT.md` §8.1.)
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
- [-] Define checkpoint interval after pilot runtime measurements. (Configurable `checkpoint_freq` implemented and tested; exact numeric freeze deferred until Pilot P5/P6 runtime measurements per `EXPERIMENT.md` §6.1 and D13.)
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

- [ ] Run short DQN training on candidate environment(s).
- [ ] Run short PPO training on candidate environment(s).
- [ ] Confirm learning updates occur.
- [ ] Confirm no NaN/Inf values or API errors.
- [ ] Inspect episode termination and reward logging.
- [ ] Inspect driving behavior, including speed, lane changes, following, and collisions.
- [ ] Record wall-clock throughput.
- [ ] Preserve configs, logs, and checkpoints.
- [ ] Decide whether the default SB3 settings are usable as a reference and whether they are adequate as actual fixed settings.

### Stage 4.2 — Pilot P2: manual tuning and fixed configuration

- [ ] Identify the problematic behavior to address for each algorithm.
- [ ] Choose a small set of justified hyperparameters to investigate.
- [ ] Change one parameter or a clearly documented group at a time where feasible.
- [ ] Record each trial's exact configuration and outcome.
- [ ] Avoid declaring a configuration superior from one noisy run.
- [ ] Check that DQN and PPO both learn meaningful highway behavior.
- [ ] Compare against SB3 default reference runs.
- [ ] Select algorithm-specific fixed configurations.
- [ ] Freeze those configurations for both Original and PBRS fixed conditions.
- [ ] Record why each setting was selected and what remains uncertain.

### Stage 4.3 — Pilot P3: PBRS functional and learning test

- [ ] Test wrapper unit tests independently of training.
- [ ] Run short DQN + PBRS training.
- [ ] Run short PPO + PBRS training.
- [ ] Compare original reward, shaping term, and shaped reward logs.
- [ ] Verify shaping term is not accidentally double-counted.
- [ ] Inspect behavior and learning curves.
- [ ] Check for reward-scale domination or unintended incentives.
- [ ] Review terminal/truncation handling.
- [ ] Decide whether the candidate potential is meaningful and implementable.
- [ ] Revise PBRS specification if needed and obtain Axel's approval.

### Stage 4.4 — Pilot P4: Optuna pipeline validation

- [ ] Explain Optuna study, trial, objective, sampler, and pruning to Axel.
- [ ] Define algorithm-specific search spaces.
- [ ] Define equal trial/compute budget across Original/PBRS within each algorithm.
- [ ] Define a consistent objective based on unshaped evaluation performance.
- [ ] Decide how safety is represented in the objective or selection rule.
- [ ] Test a small number of trials end-to-end.
- [ ] Verify trial parameters, intermediate values, failures, and best-trial metadata are saved.
- [ ] Verify HPO does not tune PBRS potential parameters in the initial design.
- [ ] Estimate the full HPO runtime.
- [ ] Freeze the HPO protocol only after researcher approval.

### Stage 4.5 — Pilot P5: environment comparison and selection

- [ ] Run the approved comparison on Highway-v0.
- [ ] Run the approved comparison on Highway-fast-v0.
- [ ] Record actual configuration for each variant.
- [ ] Compare task semantics and behavior, not only raw speed.
- [ ] Measure wall-clock time per fixed number of environment steps.
- [ ] Estimate duration for proposed training and evaluation budgets.
- [ ] Compare collision/success behavior and learning feasibility.
- [ ] Select one environment for the main study.
- [ ] Document why the other variant was not selected.
- [ ] Update research design, environment specification, and Chapter III plan where needed.

### Stage 4.6 — Pilot P6: end-to-end mini-run

- [ ] Run at least one short end-to-end example for each of the eight planned conditions if feasible.
- [ ] Verify config → training → checkpoint → evaluation → result export.
- [ ] Verify all conditions use the selected environment.
- [ ] Verify original-reward evaluation is consistent.
- [ ] Verify results can be regenerated/read on the second machine.
- [ ] Estimate total main-experiment runtime.
- [ ] Freeze training budget, evaluation schedule, seed count, checkpoint schedule, and HPO budget.
- [ ] Update Phase 2 and Phase 3 decisions based on pilot evidence.
- [ ] Obtain Axel's formal approval to start the main experiment.

**Exit gate:** The full pipeline works, environment is selected, configurations and budgets are frozen, and all pilot-dependent methodology changes are documented.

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
- [-] Finalize scope and limitations. (Drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §1.4 with `[TBD]` placeholder for final `highway-v0` vs `highway-fast-v0` choice, zero symbols, and zero internal IDs.)
- [-] Check alignment with final approved research design. (Aligned with Phase 1-3 specs; final check awaits Pilot P5 freeze and thesis-advisor confirmation on title and Bab III/IV layout.)

### Stage 6.2 — Chapter II

- [x] Finalize RL theoretical foundation. (Plain-word conceptual coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §§2.1-2.2.2 using `Sutton & Barto, 2016` and `Kwiatkowski et al., 2025`, zero equations or notation table.)
- [x] Finalize deep RL foundation. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.3.)
- [x] Finalize DQN section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.4 verified against `stable-baselines3 2.9.2`, zero equations.)
- [x] Finalize PPO section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.5 with plain-word GAE, normalized advantage, clipped objective, and `Huang et al., 2022` qualification, zero equations.)
- [x] Finalize reward engineering section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.6.)
- [x] Finalize PBRS section. (Drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.7 with only `F(s, s') = \gamma \Phi(s') - \Phi(s)` and `R'(s, a, s') = R(s, a, s') + F(s, s')` plus plain-word terminal zero potential and `Ng et al., 1999`, `Grześ, 2017`, `Wiewiora, 2003`, `Müller & Kudenko, 2025`, `Gupta et al., 2023`.)
- [x] Finalize HPO section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.8 covering Optuna and seed separation.)
- [x] Finalize highway environment section. (High-level plain-word coverage drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.9 verified against `highway-env 1.12.1`, zero formulas.)
- [x] Finalize related-work synthesis and research gap. (Prose synthesis without comparison table, 2-mechanism gap, and 4 two-sided hypotheses using `X` notation drafted in `docs/DRAFT_REPORT.{md,docx,pdf}` §2.2.11; `2.3` covers software tools.)
- [x] Verify APA 7th citations and reference list. (65/65 exact 1-to-1 bijection verified against `docs/LITERATURE.md` §2.1 & §2.4 with zero unverified/absent draft citations; `[VERIFY]` publisher fields remain tracked in `LITERATURE.md` prior to final submission.)

### Stage 6.3 — Chapter III

- [ ] Describe research design and factorial structure.
- [ ] Describe environment and exact configuration.
- [ ] Describe software/hardware and versions.
- [ ] Describe DQN/PPO implementations.
- [ ] Describe original reward and PBRS formulation.
- [ ] Describe fixed hyperparameter procedure.
- [ ] Describe Optuna search procedure.
- [ ] Describe seeds, training budget, checkpoints, and evaluation.
- [ ] Describe metrics and statistical analysis.
- [ ] Include a reproducible workflow diagram.
- [ ] Ensure every statement matches the frozen protocol actually executed.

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
- [ ] State which hypotheses were supported, unsupported, or inconclusive.
- [ ] Distinguish evidence from speculation.
- [ ] State limitations and threats to validity.
- [ ] Provide future-work recommendations.
- [ ] Verify all citations and references.
- [ ] Verify formatting against the college guide.
- [ ] Verify figure/table numbering and captions.
- [ ] Proofread using `AUTHOR_WRITING_STYLE.md`.
- [ ] Preserve final source files and reproducibility artifacts.
- [ ] Obtain final researcher approval.

**Exit gate:** Final thesis is internally consistent, evidence-backed, formatted, and approved for submission.

---

## Decision register (current baseline)

| ID | Decision | Current status |
|---|---|---|
| D01 | Main design is DQN/PPO × Original/PBRS × Fixed/Optuna | Confirmed |
| D02 | Main design has eight conditions after selecting one environment | Confirmed |
| D03 | Fixed settings are manually tuned and frozen, not blindly SB3 defaults | Confirmed in principle; exact values open |
| D04 | SB3 defaults are retained as a reference/baseline for investigation | Confirmed for Pilot P1 reference role (`configs/algorithms/dqn_sb3_default.yaml`, `ppo_sb3_default.yaml`) |
| D05 | Optuna independently optimizes each algorithm × reward condition | Approved (`Option A` primary / `Option B` fallback); budget & spaces frozen post-Pilot P4 |
| D06 | PBRS potential parameters are not included in initial Optuna search | Confirmed |
| D07 | Highway-v0 versus Highway-fast-v0 is resolved by pilot selection | Confirmed |
| D08 | Environment choice considers behavior, task semantics, throughput, and runtime | Confirmed |
| D09 | PBRS adds a shaping term; original reward implementation remains intact | Confirmed |
| D10 | Candidate `speed_headway_exp` potential needs investigation; not yet finalized | Approved as candidate for Stage 3.2 implementation and Pilot P3 verification; freeze post-P3 |
| D11 | Five independent seeds is the initial planning target; higher count may be considered | Provisional |
| D12 | Training budget initially considered around 200,000 timesteps; pilot may revise it | Provisional |
| D13 | Pilot and main evaluation use fixed timestep intervals | Confirmed in principle; interval open |
| D14 | Pilot evaluation starts around 10 episodes; main evaluation target 20–30 if feasible | Provisional |
| D15 | Final evaluation uses original unshaped reward | Confirmed |
| D16 | Evaluation includes performance, safety, learning efficiency, stability, and training cost | Confirmed |
| D17 | Factorial effects/interactions will be analyzed if data and assumptions support it | Approved (`Holm-Bonferroni` permutation/bootstrap + secondary ART ANOVA); tier locked post-P5 |
| D18 | Every meaningful session/decision is recorded in CHANGELOG.md | Confirmed |
| D19 | `AUTHOR_WRITING_STYLE.md` remains the writing-style authority | Confirmed |
| D20 | Persona/behavior files are for conversational mode, not a replacement for execution instructions | Confirmed |

## Current unresolved decisions

- [x] Exact research questions and directional hypotheses (`RQ0`-`RQ4`, two-sided `H1`-`H4` approved in `RESEARCH.md` §4 on `2026-11-30`).
- [-] Exact PBRS potential equation, input variables, scaling, bounds, and terminal treatment (candidate `speed_headway_exp` approved in `EXPERIMENT.md` §3.2 and implemented in `src/rewards/pbrs.py`; Pilot P3 verification and freeze pending).
- [x] Exact `highway-env` and `SB3` package versions: `highway-env 1.12.1`, `stable-baselines3 2.9.2`, `gymnasium 1.4.0`, `optuna 5.1.0`, `torch 2.15.0+cu132`, Python `3.12.16` (verified in `.venv` and clean venv lockfile `requirements-lock.txt`; see [`EXPERIMENT.md`](EXPERIMENT.md) §§2, 4).
- [ ] Final selected environment variant and its complete configuration (awaits Pilot P5).
- [ ] Exact fixed hyperparameters for DQN and PPO (awaits Pilot P2).
- [ ] Optuna search spaces, sampler, objective, pruning policy, trial/compute budget (methodology approved; numeric calibration awaits Pilot P4).
- [ ] Final seed count (`N=5` vs `N=10` awaits Pilot P5 runtime measurement).
- [ ] Main training timestep budget (`200k` candidate awaits Pilot P1/P5/P6).
- [ ] Checkpoint and evaluation frequency (awaits Pilot P5/P6).
- [ ] Evaluation threshold (`tau_R`, `tau_c`) and its derivation (pre-registered post-Pilot P6).
- [ ] Final statistical test tier (`N`-adjusted power check post-Pilot P5).
- [ ] Feasible schedule against the submission deadline (post-Pilot P5 runtime projection).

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

**Date / Time:** 2026-11-30 20:44 +07:00  
**Current phase:** Phase 3 Exit Gate approved; Phase 6 Stages 6.1-6.2 manuscript (`docs/DRAFT_REPORT.{md,docx,pdf}`) complete; all changes verified, committed, and pushed to `origin/main` for PC handoff to **Phase 4**  
**What has been done:**
- Phases 0 to 3 Exit Gates (`RESEARCH.md` §10, `EXPERIMENT.md` §§1-10, and Phase 3 Stages 3.1 to 3.6) formally approved by Axel on `2026-11-30` (all 98 PDFs in `papers/` retained untouched).
- Documented laptop host specifications (`Debian GNU/Linux 13 (trixie)`, `12th Gen Intel(R) Core(TM) i5-1235U`, `15 GiB` RAM, CPU-only) beside home PC workstation specifications in `docs/EXPERIMENT.md` §2.1.
- Completed Phase 6 Stages 6.1-6.2 simplified Indonesian manuscript (`docs/DRAFT_REPORT.{md,docx,pdf}`, `44` A4 pages, `0` tables in body, PBRS-only equations in §2.2.7, `4`-to-`4` Rumusan Masalah / Tujuan alignment, `65/65` 1-to-1 verified APA 7th references) and synced `docs/RESEARCH.md` §8, `README.md`, `docs/MILESTONES.md`, and `docs/CHANGELOG.md`.
- Ran full pre-push verification on laptop (`.venv/bin/pip check`, `src.environments.verify`, `src.train --dry-run`, and `pytest` `38 passed in 56.57s`), committed all changes, and pushed `main` to `origin/main`.

**What has not been done:**
- Phase 4 Pilots P1 to P6 on the RTX 3050 home PC (including Pilot P5 `highway-v0` vs `highway-fast-v0` lock, Fixed HP freeze, Optuna budget freeze, `N`, `T_train`, numeric `checkpoint_freq`, and `tau_R`/`tau_c`).
- Phase 5 main `E01`-`E08` experiments & statistical tests, and Phase 6 Stages 6.3-6.5 (Chapters III, IV, V, Abstrak, Kata Pengantar, Daftar Isi/Gambar/Tabel/Simbol/Lampiran) plus thesis-advisor confirmation on title, Bab III/IV headings, and `[VERIFY]` bibliographic publisher fields in `LITERATURE.md`.

**Expected next phase:** Pull `origin/main` on the RTX 3050 home PC, verify `.venv`, and run **Phase 4 Pilot P1 (Stage 4.1)**.  
**Do not start:** Phase 5 main runs (`E01`-`E08`) or final Chapter III/IV/V protocol/results prose until Phase 4 Pilots P1 to P6 and the Main Experiment Freeze Gate pass.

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
