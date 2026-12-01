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
- [-] Verify results can be regenerated/read on the second machine. (All `55` CSV/JSON pilot result files reloaded cleanly with repo-relative paths on PC; physical laptop `git pull` read-back pending next laptop sync.)
- [x] Estimate total main-experiment runtime. (`~21.2-23.9 h` 2-parallel across `4` HPO `20x25k` studies + `80` runs at `N=10, T=100k`, or `~12.7-13.1 h` at `N=5` Batch 1; `EXPERIMENT.md` §6.1.)
- [x] Freeze training budget, evaluation schedule, seed count, checkpoint schedule, and HPO budget. (Frozen in `configs/experiments/experiment_matrix.yaml` and `configs/main/*.yaml`: `T_train=100,000`, `N=10` `{1000..1009}`, `eval_freq=10,000`, `checkpoint_freq=25,000`, `K_eval=20/30`, `tau_R=20.0`, `tau_c=0.10`, `HPO=20x25k`.)
- [x] Update Phase 2 and Phase 3 decisions based on pilot evidence. (Updated `EXPERIMENT.md`, `RESEARCH.md`, `MILESTONES.md`, `CHANGELOG.md`, `README.md`.)
- [x] Obtain Axel's formal approval to start the main experiment. (Phase 4 Stages 4.1-4.6 executed and frozen under Axel's 2026-12-01 instruction `"Approve anything because i need to go outside, finish the run"`; paused cleanly before Phase 5 Stage 5.1 commit/tag and execution so Axel can review disk/git policy for `replay_buffer.pkl` first.)

**Exit gate:** [x] Complete (`2026-12-01`): `highway-fast-v0` selected, all `P1`-`P6` evidence audited (`47/47` pytest tests passing, `8/8` P6 `0.00e+00` eval parity), and Phase 5 configurations frozen in `configs/main/` (second-machine physical read-back `[-]` tracked cleanly ahead of manuscript sync).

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
| D02 | Main design has eight conditions after selecting one environment | Confirmed (`highway-fast-v0`) |
| D03 | Fixed settings are manually tuned and frozen, not blindly SB3 defaults | Confirmed (`configs/algorithms/{dqn,ppo}_fixed.yaml` post-Pilot P2) |
| D04 | SB3 defaults are retained as a reference/baseline for investigation | Confirmed (`experiments/pilot/P1_*` reference runs complete) |
| D05 | Optuna independently optimizes each algorithm × reward condition | Confirmed (`Option A` retained; `N_trials=20, T_trial=25k, K_val=20` frozen in `configs/main/hpo_*.yaml`) |
| D06 | PBRS potential parameters are not included in initial Optuna search | Confirmed (programmatically enforced in `src/hpo.py`) |
| D07 | Highway-v0 versus Highway-fast-v0 is resolved by pilot selection | Confirmed (`highway-fast-v0` selected post-Pilot P5) |
| D08 | Environment choice considers behavior, task semantics, throughput, and runtime | Confirmed (`10.35x`-`11.16x` speedup + traffic validity recorded) |
| D09 | PBRS adds a shaping term; original reward implementation remains intact | Confirmed (`max_step_additive_error = 0.0` in Pilot P3/P6) |
| D10 | Candidate `speed_headway_exp` potential needs investigation; not yet finalized | Confirmed (`alpha=0.5, bias=0.0` validated in Pilot P3 and frozen) |
| D11 | Five independent seeds is the initial planning target; higher count may be considered | Confirmed at `N = 10` (`{1000..1009}`, Batch 1 `{1000..1004}` + Batch 2 `{1005..1009}`) |
| D12 | Training budget initially considered around 200,000 timesteps; pilot may revise it | Confirmed at `T_train = 100,000` (`5x` P2/P3 learning horizon; fits `N=10` inside `2026-12-04`) |
| D13 | Pilot and main evaluation use fixed timestep intervals | Confirmed (`eval_freq = 10,000`, `checkpoint_freq = 25,000`) |
| D14 | Pilot evaluation starts around 10 episodes; main evaluation target 20–30 if feasible | Confirmed (`K_eval = 10` pilot, `20` periodic `{5000..5019}`, `30` final `{5000..5029}`) |
| D15 | Final evaluation uses original unshaped reward | Confirmed (`0.00e+00` standalone eval parity verified in Pilot P6) |
| D16 | Evaluation includes performance, safety, learning efficiency, stability, and training cost | Confirmed (`tau_R = 20.0`, `tau_c = 0.10`, `consecutive = 2` frozen) |
| D17 | Factorial effects/interactions will be analyzed if data and assumptions support it | Confirmed (`N = 10` Tier 1 Holm-Bonferroni permutation/bootstrap + Tier 2 ART ANOVA) |
| D18 | Every meaningful session/decision is recorded in CHANGELOG.md | Confirmed |
| D19 | `AUTHOR_WRITING_STYLE.md` remains the writing-style authority | Confirmed |
| D20 | Persona/behavior files are for conversational mode, not a replacement for execution instructions | Confirmed |

## Current unresolved decisions

- [x] Exact research questions and directional hypotheses (`RQ0`-`RQ4`, two-sided `H1`-`H4` approved in `RESEARCH.md` §4 on `2026-11-30`).
- [x] Exact PBRS potential equation, input variables, scaling, bounds, and terminal treatment (`speed_headway_exp`, `alpha = 0.5`, `bias = 0.0`, `terminated` $\Phi=0$ validated in Pilot P3 `results/processed/pilot/p3/diag_*.json` and frozen).
- [x] Exact `highway-env` and `SB3` package versions: `highway-env 1.12.1`, `stable-baselines3 2.9.2`, `gymnasium 1.4.0`, `optuna 5.1.0`, `torch 2.15.0+cu132`, Python `3.12.16` (verified in `.venv` and `requirements-lock.txt`; see [`EXPERIMENT.md`](EXPERIMENT.md) §§2, 4).
- [x] Final selected environment variant and its complete configuration (`highway-fast-v0`, `configs/environments/highway_fast_v0.yaml`, selected in Pilot P5 `results/processed/pilot/p5/p5_comparison_summary.json`).
- [x] Exact fixed hyperparameters for DQN and PPO (`configs/algorithms/dqn_fixed.yaml` from `P2_DQN_T3` and `configs/algorithms/ppo_fixed.yaml` from `P2_PPO_T2`, frozen across `E01==E02` and `E05==E06`).
- [x] Optuna search spaces, sampler, objective, pruning policy, trial/compute budget (`configs/main/hpo_*.yaml`: `N_trials = 20`, `T_trial = 25,000`, `eval_freq = 5,000`, `K_val = 20` `{300..319}`, `TPESampler(seed=42)`, `MedianPruner(n_startup_trials=5, warmup=40%)`, `option_a_raw_return`).
- [x] Final seed count (`N = 10` `{1000..1009}`, executed in Batch 1 `{1000..1004}` + Batch 2 `{1005..1009}`).
- [x] Main training timestep budget (`T_train = 100,000` timesteps per main run).
- [x] Checkpoint and evaluation frequency (`eval_freq = 10,000`, `checkpoint_freq = 25,000`).
- [x] Evaluation threshold (`tau_R = 20.0`, `tau_c = 0.10`, `consecutive = 2`, anchored to Pilot P1-P3 `highway-fast-v0` bounds).
- [x] Final statistical test tier (`N = 10` Tier 1 Holm-Bonferroni permutation/bootstrap + Tier 2 3-way / ART ANOVA).
- [x] Feasible schedule against the submission deadline (`~21.2-23.9 h` 2-parallel compute for `4` HPO + `80` main runs fits cleanly before `2026-12-04 23:59 WIB`).
- [-] Replay-buffer version-control decision (`**/replay_buffer.pkl` takes `~11-44 MB` per checkpoint -> `~255 MB` pilot total, `~1.8-7.0 GB` across `40` DQN main runs; confirm Git `.gitignore` retention policy before Phase 5 Stage 5.1 commit/push).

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

**Date / Time:** 2026-12-01 11:08 +07:00  
**Current phase:** Phase 4 (Stages 4.1-4.6) complete and frozen post-Pilot P6 on RTX 3050 home PC; ready for **Phase 5 Stage 5.1 (tag/commit approved code & launch main runs)**  
**What has been done:**
- Executed and audited all Phase 4 pilots (`P1`-`P6`, `39` training runs + `4` Optuna pilot studies):
  - **P1/P2:** Audited SB3 defaults vs manual trials (`P2_DQN_T1..T3`, `P2_PPO_T1..T3`) and froze `configs/algorithms/dqn_fixed.yaml` and `configs/algorithms/ppo_fixed.yaml` (`device="cpu"`, `n_envs=4`).
  - **P3:** Validated `speed_headway_exp` PBRS accounting (`max_additive_error <= 2.84e-14`), `terminated` $\Phi=0$, `4`-neighbor occlusion (`0.00028-0.00043` `Phi` diff), and $Q_{\text{init}}$ scale (`3%-4.4%` shaping ratio).
  - **P4:** Validated all `4` Optuna studies (`5` trials x `12k` steps, `gamma_shaping == gamma_algo`, `MedianPruner`, `0` NaN failures) and added `src/hpo.py`, `src/evaluation/behavior.py`, `src/rewards/diagnostics.py`, and `tests/test_hpo.py`.
  - **P5:** Compared `highway-fast-v0` vs `highway-v0` (`10k` steps, seeds `100, 101`, `10.35x` DQN and `11.16x` PPO speedup, behavioral audit JSONs) and locked **`highway-fast-v0`**.
  - **P6:** Caught and fixed SB3 callback-before-final-`train()` evaluation mismatch in `src/train.py` and `src/hpo.py` (with parity regression test in `tests/test_reproducibility.py`), updated `tests/test_environment.py:273` for post-pilot `--dry-run`, re-ran all `8` `P6_E01`..`P6_E08` conditions (`0.00e+00` standalone eval parity), froze `configs/experiments/experiment_matrix.yaml` + `12` `configs/main/*.yaml` files, synced docs, and passed `pip check`, `src.environments.verify`, main dry-runs, and `47/47` pytest tests.

**What has not been done:**
- Physical laptop `git pull` / read-back check of `results/processed/pilot/` (`Stage 4.6` second-machine item `[-]`).
- Phase 5 Stage 5.1 commit/tag (decision pending on ignoring `**/replay_buffer.pkl` due to `~11-44 MB` per checkpoint), Stage 5.2 main runs (`4` Optuna `20x25k` studies + `80` `E01`-`E08` runs at `100k` steps), Stages 5.3-5.5 evaluation/statistical deliverables, and Phase 6 Stages 6.3-6.5 (Chapters III-V & advisor confirmations).

**Expected next phase:** Axel reviews disk/`replay_buffer.pkl` Git policy (`255M` pilot, `~1.8-7.0 GB` projected for main DQN), signs off Stage 5.1 commit/tag, and starts **Phase 5 (`hpo_e03..hpo_e08` then `E01`-`E08` Batch 1 `{1000..1004}` + Batch 2 `{1005..1009}`)**.  
**Do not start:** Final Chapters IV-V reporting prose until Phase 5 runs and Stage 5.4 statistical analysis complete.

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
