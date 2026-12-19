# Research Definition and Theoretical Foundation

**Status:** Phase 1 Stages 1.1 to 1.4 and Section 10 approval checklist approved by Axel on 2026-11-30; aligned with **Option B** Phase 5 scope (`highway-fast-v0`, `20` test seeds `{1000..1019}`, Pass 3 enacted `30 x 25k x 2`-seed Optuna HPO `[200, 201]`, `60%` warmup, DQN `gradient_steps = 1`, PPO `ent_coef >= 1e-3`, `tau_R = 23.0`, disjoint `final_eval_seeds = {6000..6029}`, bootstrap `seed = 42`, estimation-first IQM/bootstrap CI & difference-in-differences comparisons) and Chapter III (`BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`, `§§3.1-3.10`, `Gambar 1`-`3`, `Tabel 1`-`22`). Synced through **Pass 3 (`[x]`, `2026-12-06`)** and **Pass 4 Part 1 (`[-]`, `2026-12-07`)** (`P1`/`P3`/`P5` reusable, `P2` Fixed valid with `P1-13` checkpoint reconciliation, `R4-01`/`R4-02`/optional `R4-03` minimum reruns in `pilot_v2/` awaiting Axel's sign-off in `docs/MILESTONES.md` before reruns and manuscript sync) ahead of ~March 2027 final defense.

---

## 1. Thesis title and working research scope

**Locked Indonesian Title (`P1-01`, approved by Axel on 2026-12-06):** `EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV` (exact submitted UAS title without extra framing or HPO labels).

**Empirical Scope Statement:** An empirical investigation of Potential-Based Reward Shaping (PBRS) and its effects on Deep Q-Network (DQN) and Proximal Policy Optimization (PPO) learning in a simulated highway-driving reinforcement-learning environment (`highway-fast-v0`), comparing manually configured fixed hyperparameters against independent Optuna hyperparameter optimization.

---

## 2. Research problem, Chapter I draft audit, and background narrative (Stage 1.1)

### 2.1 Audit of `docs/DRAFT_REPORT_ORIGINAL.md` (Chapters I and II)

Per `AGENTS.md` §2 and `MILESTONES.md` Stage 1.1, claims and citations in the preserved original draft (`docs/DRAFT_REPORT_ORIGINAL.md`, lines 1-226) were audited against verified PDFs in `papers/`, `docs/LITERATURE.md`, and installed `.venv` libraries (`highway-env 1.12.1`, `stable-baselines3 2.9.2`, `gymnasium 1.4.0`). The original draft stays untouched as a historical artifact while its validated claims and identified defects are reconciled below.

| Aspect in `docs/DRAFT_REPORT_ORIGINAL.md` | Draft Content / Claim | Phase 1 Audit Finding & Evidence | Status / Disposition in Active Spec |
|---|---|---|---|
| **Algorithm scope** (L63-69, L85-102) | Compares three main algorithms: DQN, PPO, and A2C across Chapter I and III. | Active project design excludes A2C (`2 x 2 x 2` factorial scope over DQN and PPO; `MILESTONES.md` D01-D02). | **Superseded:** Retain DQN and PPO only (§3, §5). |
| **A2C vs PPO rationale** (L69, L161) | States A2C is a special case of PPO "when clipping is not used" (`Huang et al., 2022`). | Incomplete summary of `Huang et al. (2022)`: SB3 A2C matches PPO only when PPO uses `n_epochs=1`, full-batch `batch_size = n_envs * n_steps`, `gae_lambda=1`, `normalize_advantage=False`, `clip_range_vf=None`, `lr=7e-4`, and `RMSprop`. Default multi-epoch Adam PPO differs empirically. | **Corrected:** Exclude A2C for scope and compute budget while accurately citing `Huang et al. (2022)` (§5, §7.6). |
| **Core RL foundations citation** (L61, L135-156) | Cites `Sutton & Barto (1998)` throughout MDP, return, and value sections. | Corpus file `Sutton_1998_RLIntroductionIndexExcerpt.pdf` contains only 10 pages (copyright page + Index), with zero chapter content (`LITERATURE.md` §2.2). Complete corpus textbook is `Sutton_2016_RLIntroduction2ndEdDraft.pdf` (455 pages). | **Replaced:** Cite verified `Sutton & Barto (2016)` throughout active prose until a complete 1998/2018 print copy is verified. |
| **Core PBRS claim** (L75, L169) | States `Ng et al. (1999)` proves policy invariance, whereas finite-budget empirical acceleration is unguaranteed and depends on external rewards (`Müller & Kudenko, 2025`). | Verified directly across all 10 rendered pages of `Ng_1999` and `Muller_2025`; additionally supplemented by `Grześ (2017)` (episodic zero terminal potential) and `Gupta et al. (2023)` (finite-budget empirical degradation). | **Retained & strengthened:** Formalized in §2.2 and §7.8. |
| **Highway simulation boundary** (L77, L107, L185) | States `highway-env` enables reproducible simulation without proving real-vehicle safety, and environment configuration must be documented verbatim. | Verified directly in `highway-env 1.12.1` code (`HighwayEnv` vs `HighwayEnvFast`), `Leurent (2018)`, `Kaur et al. (2021)`, and `Ye et al. (2026)`. | **Retained:** Grounded with exact verified `highway-env 1.12.1` defaults in §7.11 and `EXPERIMENT.md` §2. |
| **Prior `highway-env` precedent** (L175) | Cites `de la Fuente & Vidal Guerra (2024)` (Breakout) and `Ghasemi (2025)` (`highway-fast-v0`, `intersection-v0`, `racetrack-v0`). | Both verified in `papers/`; extended with directly extracted metrics from `Ghasemi (2025)` §3.6 (~20% DQN vs <10% PPO crash rate), `Liu (2026)` §8.2 (90.27 km/h, 36.36% DQN crash rate), `Setiawan et al. (2024)`, and `Ye et al. (2026)`. Draft bibliography misdated `Ghasemi` as `(t.t.)`. | **Retained & corrected:** Verified `(2025)` date and empirical metrics added. |
| **Absent / unverified references** (L65, L132-135, L178-194, L219-220) | Cites `van Hasselt et al. (2016)`, `Creswell & Creswell (2018)` (with `?utm_source=chatgpt.com`), `Russell & Norvig (2010)`, `van Rossum & Drake (2009)`, and `Raffin (2020)` (`RL Baselines3 Zoo`); omits citations or misformats `Ng`, `Agarwal (2022)`, `Towers (2025)`, `Henderson (2019)`, `Sadikovikj (t.t.)`, and `Raffin et al. (2021)`. | None of `van Hasselt`, `Creswell`, `Russell & Norvig`, `van Rossum`, or `RL Zoo` PDFs exist in `papers/` (and active pipeline has not adopted `RL Zoo`). Corrections verified in `LITERATURE.md` §1.2 and `RESEARCH.md` §9. | **Excluded / fixed:** Never cite absent sources in active thesis text unless PDFs are acquired and verified. |
| **Statistical & seed separation** (L81-83, L132, L172, L176) | Distinguishes independent training seeds from nested evaluation episodes; notes IQM and bootstrap CIs do not substitute for spread measures. | Verified against `Agarwal et al. (2021)`, `Colas et al. (2018)`, `Bouthillier et al. (2021)`, `Eimer et al. (2023)`, `Patterson et al. (2024)`, and `Mathieu et al. (2024)`. Draft had date typo `Agarwal et al. (2022)` on L176. | **Retained & corrected:** Verified `(2021)` date and formal reporting rules in §7.12. |
| **Institutional thesis structure** (L122, L196-208) | Places RL/experimental design in Bab III (`PERANCANGAN PERANGKAT LUNAK`) and notes need for advisor confirmation against `THESIS_GUIDE_2025.md`. | `THESIS_GUIDE_2025.md` §1.4 explicitly includes comparative algorithm evaluation (*"Menganalisis dan membandingkan beberapa algoritma atau metode dalam informatika"*), yet §3.4-3.5 list software-engineering UI/ERD diagrams and Lampiran 5 mixes citation wording. | **Reconciled:** Chapter I/II planning (§8) preserves Form 4 fit and flags Bab III/IV + APA style for advisor confirmation. |

### 2.2 Coherent problem and background narrative

Autonomous tactical driving on multi-lane highways requires an ego vehicle to coordinate longitudinal speed regulation and lateral lane-change decisions continuously while interacting safely with dynamic surrounding vehicles (Kiran et al., 2021; Li et al., 2026). Formulating this problem as a sequential Markov Decision Process (MDP) allows reinforcement-learning (RL) agents to optimize long-horizon driving policies directly through trial-and-error environmental interaction rather than static hand-coded maneuver heuristics (Sutton & Barto, 2016; Bécsi et al., 2018; Leurent, 2018). Lightweight vector-state traffic simulators such as Farama Foundation's `highway-env` pair simplified ego kinematics with rule-based Intelligent Driver Model (IDM) and MOBIL surrounding traffic, making controlled multi-seed and multi-algorithm evaluation computationally tractable compared to 3D perceptual simulators requiring tens or hundreds of millions of environment steps (Berta et al., 2024; Liu, 2026).

In RL-based driving, the reward function specifies the quantitative trade-off among competing driving goals: collision avoidance, forward progress, lane discipline, and smooth driving comfort (Abouelazm et al., 2024). Handcrafting additive multi-term rewards creates documented hazards: arbitrary relative term scales shift behavioral priorities unpredictably (Ye et al., 2026; Roy, 2024), poorly aligned auxiliary proxy terms induce reward hacking where agents maximize proxy scores without achieving intended safety (Laidlaw et al., 2025; Leike et al., 2017), and uncalibrated multi-component driving rewards can destabilize policy optimization as update batch sizes increase (Jaeger et al., 2025). Modifying base task weights directly alters the underlying MDP objective itself, making fair comparisons across reward formulations ambiguous unless policies are evaluated against a common unshaped task criterion (Ibrahim et al., 2024).

Potential-Based Reward Shaping (PBRS) offers a mathematically disciplined response to this credit-assignment problem. By adding a discounted potential difference $F(s,a,s') = \gamma \Phi(s') - \Phi(s)$ over a bounded state potential $\Phi(s)$ matching the learner's discount factor $\gamma$, PBRS preserves the set of optimal policies in stationary MDPs without changing the underlying task definition (Ng et al., 1999). In episodic driving tasks where episodes end via collision or off-road crashes, policy invariance further requires setting $\Phi(s_{\text{terminal}}) = 0$ on true terminating states while distinguishing time-limit truncations (Grześ, 2017; Kwiatkowski et al., 2025). However, theoretical asymptotic invariance does not guarantee better finite-budget deep RL performance. Algebraically, PBRS acts equivalently to $Q$-value initialization bias in tabular temporal-difference learners (Wiewiora, 2003); in deep Q-networks, untrained network initial outputs $Q_{\text{init}}(s,a)$ and external base step rewards interact directly with the sign, scale, and constant offset of $\Phi(s)$, determining whether PBRS guides exploration or misleads value updates (Müller & Kudenko, 2025). Furthermore, finite optimization budgets, off-policy bootstrapping bias, or imperfectly specified potentials can cause PBRS to degrade empirical performance relative to unshaped training (Gupta et al., 2023). Empirically, Park et al. (2025) found across six seeds on gridworld tasks that potential-based dense rewards smoothed the Q-value loss surface of DQN far more strongly than the policy loss surface of PPO, suggesting that PBRS does not act identically across value-based and policy-gradient learners.

Existing empirical studies on `highway-env` reveal clear performance differences between off-policy DQN and on-policy PPO even without PBRS, alongside sharp sensitivity to hyperparameters. Using `highway-fast-v0` with manually selected settings (`lr=5e-4`, `gamma=0.9`), Ghasemi (2025, Section 3.6) observed roughly 20% crash rates and frequent lane shifts under DQN compared to below 10% crash rates under PPO. Similarly, in four-lane `highway-env` traffic with human-calibrated IDM and MOBIL drivers, Liu (2026, Section 8.2) observed unsupervised DQN attaining higher average speed (90.27 km/h) alongside the highest collision rate (36.36%), whereas PPO attained lower speeds (87.35-88.27 km/h range) with lower collisions (29-31%), and supervised pretraining lowered PPO collisions further to 22.52%. Setiawan et al. (2024) also showed DQN completion rates (90.75-95.875%) decoupling from cumulative returns under dense aggressive traffic. At the same time, benchmarking and AutoRL studies show that RL hyperparameter choices alter performance rankings as strongly as algorithmic differences (Henderson et al., 2018; Andrychowicz et al., 2021). Across 408 Optuna trials on PPO, Ito et al. (2026) found discount factor $\gamma$ accounted for 32-38% of performance variance while learning rate explained 3.9%; Becktepe et al. (2026) showed across 4,096 ARLBench runs that optimal hyperparameter response surfaces differ substantially across algorithms and tasks; Eimer et al. (2023) proved that tuning on the same random seeds used for evaluation causes hyperparameter overfitting; and Özkaya and Gauger (2026) demonstrated strong co-dependence between driving reward-shaping terms and DQN hyperparameters under Bayesian optimization.

**What is established versus what remains uncertain:**

| Known from verified literature & code | Uncertain / unresolved empirically |
|---|---|
| Canonical PBRS preserves optimal policies asymptotically in stationary MDPs when $F = \gamma \Phi(s') - \Phi(s)$ and $\Phi(s_{\text{terminal}})=0$ (Ng et al., 1999; Grześ, 2017). | Whether a domain-informed driving state potential accelerates, leaves neutral, or harms finite-budget learning of DQN vs PPO inside `highway-env`. |
| Tabular PBRS equates to $Q$-value initialization (Wiewiora, 2003), and deep DQN efficacy depends on potential bias/scale relative to $Q_{\text{init}}$ and external reward (Müller & Kudenko, 2025; Gupta et al., 2023). | Whether PBRS produces asymmetric effects between off-policy Q-learning (DQN) and on-policy clipped surrogate updates (PPO) under identical highway dynamics. |
| Default DQN (`learning_starts=100`, `n_steps=1`) and PPO (`n_epochs=10`, `gamma=0.99`) in SB3 `2.9.2` differ from prior manual `highway-env` runs and library notes (`EXPERIMENT.md` §4). | Whether any apparent PBRS advantage or deficit under manually fixed hyperparameters shrinks, reverses, or magnifies once each algorithm-reward condition is independently tuned with Optuna on disjoint tuning seeds. |
| `highway-v0` and `highway-fast-v0` differ in five structural parameters (`simulation_frequency`, `lanes_count`, `vehicles_count`, `duration`, `ego_spacing`; `EXPERIMENT.md` §2). | **Resolved in Pilot P5 and Option B lock (2026-12-01; Pass 2/3 updated 2026-12-06):** `highway-fast-v0` runs `10.35x` (DQN) to `11.16x` (PPO) faster than `highway-v0` with active traffic interaction (`close_following_fraction = 0.346` DQN, `0.187` PPO), keeping full Option B (`N = 20`, enacted `30 x 2`-seed HPO) inside `~43.8-51.0 h` (`46.9 h` mid 2-parallel; `39.6-46.5 h` / `42.5 h` central under prior `40 x 1`) vs `~457 h` apples-to-apples 2-parallel on `highway-v0` (`~136-229 h` even at `N = 5-10`); `highway-fast-v0` is frozen for Phase 5. |

This thesis therefore investigates PBRS empirically across both algorithm families and both hyperparameter protocols inside a single controlled `highway-env` + `stable-baselines3` experimental design, evaluating every condition strictly on unmodified original environment reward and driving safety metrics without assuming prior benefit.

---

## 3. Main research design

A \(2 \times 2 \times 2\) factorial experimental design:

| Factor | Level 1 | Level 2 |
|---|---|---|
| **Algorithm (`A`)** | DQN (off-policy value-based) | PPO (on-policy clipped actor-critic) |
| **Reward condition (`R`)** | Original unmodified environment reward | Original reward + stationary PBRS ($\Phi(s_{\text{terminal}})=0$) |
| **Hyperparameter strategy (`H`)** | Manually tuned fixed configuration | Independent Optuna HPO (equal per-cell budget) |

Eight experimental configurations (`E01`-`E08`, detailed in `EXPERIMENT.md` §1) execute on the locked **`highway-fast-v0`** environment selected during Pilot P5 (`2026-12-01`).

### Environment selection boundary

Pilot P5 (`EXPERIMENT.md` §2.4) compared `highway-v0` and `highway-fast-v0` across `10,000` training steps (`n_envs = 4`, seeds `100` & `101`) alongside behavior and throughput audits. Verified source inspection proves the two variants differ across five structural parameters (`simulation_frequency`, `lanes_count`, `vehicles_count`, `duration`, `ego_spacing`), changing traffic density, lane options, and decision horizon alongside compute throughput (`10.35x`-`11.16x` speedup on `highway-fast-v0`). **`highway-fast-v0`** is frozen as the sole environment for `E01`-`E08` because `highway-v0` demands `~457 h` 2-parallel (`~636 h` true solo) for apples-to-apples Option B (`N = 20`, `40`-trial HPO, or `~136-229 h` even at `N = 5-10`, plus recalibrated Pilot P2 fixed settings and 40-step threshold baselines), whereas `highway-fast-v0` supports `N = 20` seeds and Pass 3 enacted `30 x 2`-seed Optuna studies cleanly inside `~43.8-51.0 h` 2-parallel (`46.9 h` mid, pre-`T3-07`; `39.6-46.5 h` / `42.5 h` central under prior `40 x 1`); environment variant is never treated as a pure speed-only factor or fourth factorial dimension, and numerical equivalence across variants is explicitly disclaimed.

---

## 4. Research questions, objectives, analytical framing, and alignment matrix (Stage 1.4)

### 4.1 Main research question

**RQ0 (Main Question):** How do Potential-Based Reward Shaping (PBRS), hyperparameter selection strategy (manually fixed versus independent Optuna optimization), and their interaction affect the unshaped driving performance, safety, learning efficiency, stability across seeds, and computational cost of DQN and PPO in the selected `highway-env` simulation environment?

### 4.2 Sub-questions

- **RQ1 (Main Effect of PBRS):** Under fixed training budgets and identical evaluation criteria, how does adding policy-invariant PBRS affect unshaped cumulative return, speed, collision rate, sample efficiency, and cross-seed stability compared with optimizing the original environment reward alone?
- **RQ2 (Main Effect of Hyperparameter Strategy):** How does independent Optuna hyperparameter optimization compare against a documented, manually tuned fixed configuration in terms of final unshaped performance, safety behavior, cross-seed variance, and total compute cost?
- **RQ3 (Reward Condition $\times$ Hyperparameter Strategy Interaction):** Does the direction or magnitude of the PBRS effect depend on whether agents train under fixed manual settings versus independently Optuna-tuned settings?
- **RQ4 (Algorithm Moderation: DQN vs PPO):** Do the main effects of PBRS, hyperparameter strategy, and their two-way interaction differ in magnitude or direction between off-policy DQN and on-policy PPO?

### 4.3 Research objectives

- **RO1 (Aligned with RQ1 — Main Effect of PBRS):** Quantify and compare the effect of adding canonical, policy-invariant PBRS against optimizing the original environment reward alone across unshaped evaluation return, forward speed, collision rate, collision-free success rate, sample efficiency, and cross-seed stability under identical training budgets and evaluation criteria.
- **RO2 (Aligned with RQ2 — Main Effect of Hyperparameter Strategy):** Quantify and compare final unshaped evaluation performance, safety behavior, cross-seed variance, and total compute cost between documented manually tuned fixed configurations and independent, matched-budget Optuna hyperparameter optimization under strict tuning-versus-test seed separation.
- **RO3 (Aligned with RQ3 — Reward Condition $\times$ Hyperparameter Strategy Interaction):** Test whether the direction or magnitude of the PBRS effect depends on whether agents train under fixed manual settings versus independently Optuna-tuned settings (`Reward x HPO` difference-in-differences contrast).
- **RO4 (Aligned with RQ4 — Algorithm Moderation: DQN vs PPO):** Compare whether the main effects of PBRS, hyperparameter strategy, and their two-way interaction differ in magnitude or direction between off-policy DQN and on-policy PPO across uncertainty-bounded cross-seed distributions and corrected planned contrasts.

### 4.4 Scientific neutrality and non-directional framing (no formal hypotheses)

Because verified literature establishes theoretically conflicting mechanisms and mixed empirical evidence, forcing strong directional superiority claims ("PBRS beats unshaped learning" or "PPO dominates DQN") risks confirmation bias (`AGENTS.md` §3, `MILESTONES.md` Stage 1.4). Specifically:

1. Asymptotic PBRS invariance does not prevent finite-budget degradation when deep Q-initializations, external step rewards, or bootstrapping biases interact with potential magnitude or offset (Gupta et al., 2023; Müller & Kudenko, 2025; Wiewiora, 2003).
2. Prior `highway-env` baselines show PPO achieving lower crash rates than DQN under manual tuning (Ghasemi, 2025; Liu, 2026), yet large-batch PPO suffers instability on multi-term shaped rewards (Jaeger et al., 2025) and potential-based dense feedback affects DQN Q-surfaces differently from PPO policy loss surfaces (Park et al., 2025).
3. HPO sensitivity and tuning-reward co-dependence (Ito et al., 2026; Becktepe et al., 2026; Özkaya & Gauger, 2026) can either rescue poor fixed defaults or leave little margin once baseline parameters fit the task, while unseparated tuning seeds create illusory gains (Eimer et al., 2023).

**Decision (`P1-05`, approved by Axel on 2026-12-06):** Rather than stating formal hypotheses (`H1`-`H4`), this thesis evaluates `RQ0`-`RQ4` and the four factorial contrasts directly in an exploratory estimation-first design, keeping all comparisons two-sided without assuming prior advantage for either reward mode, algorithm, or tuning workflow.

### 4.5 Alignment matrix across questions, objectives, analytical plan, and contrasts

| RQ | Objective | Active Variables (`IV`) & Conditions Compared | Primary Outcome Measures (`DV`) | Controlled Variables | Unit of Analysis & Statistical Plan (`EXPERIMENT.md` §8.1) |
|---|---|---|---|---|---|
| **RQ0** | RO1-RO4 | Full `2 x 2 x 2` factorial: `Algorithm {DQN, PPO}` x `Reward {Original, PBRS}` x `HPO {Fixed, Optuna}` (`E01`-`E08`) | Performance (unshaped return, mean speed), Safety (collision rate, success rate, mean survival steps), Learning efficiency (steps to threshold, eval curve AUC), Stability (SD, IQR across seeds), Compute (train + HPO wall-clock time) | Environment ID & config (`highway-fast-v0`), SB3 `2.9.2`, total training timesteps per run, eval episode budget & deterministic policy mode, fixed unshaped eval reward formula, independent held-out test seeds | **Unit:** 1 independent trained seed (never individual eval episodes). **Plan:** Report all per-seed values, mean, SD, median, IQR, IQM, and 10,000-resample independent-group non-parametric percentile bootstrap 95% CIs (`Agarwal et al., 2021`), evaluating contrasts and DiD interactions via `src/evaluation/analysis.py`. |
| **RQ1** | RO1 | Reward Condition (`Original` vs `PBRS`) examined within each Algorithm and HPO mode | Unshaped eval return, collision rate, forward speed, curve AUC / steps to threshold, seed IQR | Matched Algorithm, HPO mode, env config, training budget, held-out test seeds | Direct contrast shifts (IQM, mean, median, IQR) with 10,000-resample percentile bootstrap 95% CIs within `{DQN-Fixed, DQN-Optuna, PPO-Fixed, PPO-Optuna}` across shared test seeds `{1000..1019}`. |
| **RQ2** | RO2 | Hyperparameter Strategy (`Fixed` vs `Optuna HPO`) | Held-out seed unshaped return, crash rate, dispersion across test seeds, total tuning + training wall-clock time | Equal training timesteps per final eval model; disjoint HPO tuning seeds vs held-out evaluation seeds (`Eimer et al., 2023`) | Direct contrast shifts `(Fixed vs Optuna)` with percentile bootstrap 95% CIs within each Algorithm-Reward pair (`E01 vs E03`, `E02 vs E04`, `E05 vs E07`, `E06 vs E08`) + compute accounting. |
| **RQ3** | RO3 | Interaction `(Reward x HPO)` contrast: $(\mu_{\text{PBRS,Optuna}} - \mu_{\text{Orig,Optuna}}) - (\mu_{\text{PBRS,Fixed}} - \mu_{\text{Orig,Fixed}})$ | Difference-in-differences on unshaped return, collision rate, and sample efficiency | Constant Fixed parameters across `Orig/PBRS` within each algorithm; identical Optuna search space & budget across `Orig/PBRS` within each algorithm | Observed difference-in-differences contrast and 10,000-resample percentile bootstrap 95% CI separately for DQN (`(E04-E03)-(E02-E01)`) and PPO (`(E08-E07)-(E06-E05)`). |
| **RQ4** | RO4 | Moderation by `Algorithm {DQN, PPO}` on `RQ1`, `RQ2`, and `RQ3` contrasts | Cross-algorithm contrast difference & distributional shifts on return, speed, crash rate, and sample efficiency | Shared env, equal env interaction steps (noting replay-updates vs rollout-epochs asymmetry), SB3 `2.9.2`, identical held-out seeds | Cross-algorithm comparison of `RQ1`/`RQ2`/`RQ3` contrasts alongside side-by-side IQM, median/IQR, and 95% percentile bootstrap CI profiles (`Agarwal et al., 2021`). |

---

## 5. Scope, exclusions, algorithm and HPO rationale, assumptions, and limitations (Stage 1.4)

### 5.1 Scope boundaries

#### Included
- Two model-free RL algorithms implemented in `stable-baselines3 2.9.2`: **DQN** and **PPO** (`Mnih et al., 2015`; `Schulman et al., 2017`; `Raffin et al., 2021`).
- Two training reward conditions: **Original** unmodified `highway-env 1.12.1` reward and **Original + stationary PBRS** ($\Phi(s_{\text{terminal}})=0$; `Ng et al., 1999`; `Grześ, 2017`).
- Two hyperparameter selection procedures: **Fixed manual configuration** (verified in pilot testing, held identical between Original and PBRS per algorithm) and **Independent Optuna HPO** (`Akiba et al., 2019`).
- Pilot comparison of `highway-v0` vs `highway-fast-v0` leading to **one** locked environment variant for `E01`-`E08`.
- Multiple independent training seeds per configuration (with Optuna tuning seeds kept strictly disjoint from final evaluation seeds; `Eimer et al., 2023`; `Patterson et al., 2024`).
- Evaluation on unmodified original reward (`R_env`), collision/success rates, speed, survival steps, learning curves, seed spread, and compute cost (`EXPERIMENT.md` §7).

#### Excluded unless formally approved
- **A2C as a main algorithm:** Excluded from `E01`-`E08` for scope and compute-budget control across a balanced `2 x 2 x 2` factorial design. Importantly, this exclusion is **not** justified by claiming standard PPO and A2C are equivalent: `Huang et al. (2022)` showed in Stable-Baselines3 that A2C produces identical models to PPO *only* when PPO is reduced to single-epoch full-batch updates without advantage normalization or value clipping (`n_epochs=1`, `batch_size = n_envs * n_steps`, `gae_lambda=1`, `normalize_advantage=False`, `clip_range_vf=None`, `lr=7e-4`, and `RMSprop`). Default SB3 PPO uses multi-epoch minibatch clipped updates (`n_epochs=10`, Adam), which differ empirically from A2C.
- **Algorithmic DQN/PPO extensions beyond SB3 vanilla defaults** (no Double-DQN, Dueling-DQN, PER, QR-DQN, SAC, TD3, or RecurrentPPO unless separately approved; `ALGORITHMS.md` L17 confirms SB3 `DQN` is vanilla DQN).
- Treating environment variant (`highway-v0` vs `highway-fast-v0`) as a fourth factorial factor.
- Tuning PBRS potential parameters (`speed_headway_exp` constants or weights) inside Optuna HPO alongside RL hyperparameters in the initial study (`MILESTONES.md` D08, D10), avoiding conflation of reward-function search with algorithm HPO (`Özkaya & Gauger, 2026`).
- Physical real-vehicle safety certification or claims of sim-to-real transfer (`Dulac-Arnold et al., 2021`; `Kaur et al., 2021`).

### 5.2 Algorithm and hyperparameter fairness rationale

Comparing DQN and PPO under identical scalar hyperparameter values is scientifically invalid because off-policy Q-learning (replay buffer size, `learning_starts`, target update interval, $\epsilon$-decay) and on-policy actor-critic updates (rollout `n_steps`, `batch_size`, `n_epochs`, GAE $\lambda$, `clip_range`, `ent_coef`, `vf_coef`) govern distinct optimization mechanics (Henderson et al., 2018; Andrychowicz et al., 2021). Similarly, SB3 defaults (`learning_starts=100` and `n_steps=1` in SB3 `2.9.2` DQN; `n_steps=2048` and `lr=3e-4` in PPO) serve strictly as documented reference baselines, not guaranteed fair optima (`EXPERIMENT.md` §4).

Fairness across `E01`-`E08` therefore rests on three structural controls (`RESEARCH.md` §3, `EXPERIMENT.md` §5):
1. **Within-algorithm Fixed parity:** Within DQN (`E01` vs `E02`) and within PPO (`E05` vs `E06`), the Fixed configuration stays identical across Original and PBRS reward conditions.
2. **Independent matched-budget HPO:** Optuna optimizes each of the four HPO cells (`E03`, `E04`, `E07`, `E08`) independently under an explicitly declared equal trial/compute budget and identical unshaped evaluation objective, preventing HPO from favoring either reward condition by tuning on shaped return or mismatched compute budgets (`Bouthillier et al., 2021`; `Eimer et al., 2023`).
3. **Fair interpretation of Fixed vs HPO:** The Fixed-vs-HPO comparison evaluates two realistic **configuration workflows** (documented manual pilot configuration vs bounded Optuna search), not absolute global optimality (Eimer et al., 2023; Ito et al., 2026).

### 5.3 Methodological assumptions and limitations

#### Key working assumptions
- **Markov sufficiency of observations for $\Phi(s)$:** Any candidate PBRS potential defined over ego speed, lane position, and lead-vehicle distance/headway must depend solely on current Markov transition state information observable cleanly via `highway-env` so $F(s,s') = \gamma\Phi(s') - \Phi(s)$ preserves Markovian potential semantics (`EXPERIMENT.md` §3).
- **Consistent discounting:** $\gamma$ inside PBRS must match the RL learner's MDP discount factor $\gamma$ during both Fixed (`gamma = 0.95`) and Optuna conditions (enforced programmatically in `src/utils/config.py`, `src/train.py`, and `src/hpo.py`).
- **Equal environment-interaction budgeting:** All main runs compare DQN and PPO at equal environment interaction steps, recognizing explicitly that DQN performs many off-policy gradient updates over replayed transitions while PPO performs multiple minibatch epochs per on-policy rollout (`Ghasemi, 2025`; `Yildiz et al., 2026`).

#### Bounded limitations
- **Simulator abstraction:** `highway-env` models simplified 2D kinematic trajectories surrounded by deterministic/randomized IDM and MOBIL agents rather than human driver unpredictability, multi-agent negotiation, or realistic LiDAR/camera perception (`Leurent, 2018`; `Ye et al., 2026`; `Czechowski et al., 2025`).
- **Implementation-bound scope:** Results apply to `stable-baselines3 2.9.2` vanilla DQN and clipped PPO; alternative codebases or algorithmic extensions (Double/Dueling DQN, distributional critics) may respond differently (`Henderson et al., 2018`; `Andrychowicz et al., 2021`; `Raffin et al., 2021`).
- **Candidate potential dependency:** Measured PBRS behavior depends on the specific approved potential $\Phi(s)$, its scaling/offset (`Müller & Kudenko, 2025`), and terminal handling (`Grześ, 2017`).
- **Finite compute & seed noise:** Finite training budgets, finite Optuna trial counts, and stochastic deep RL training runs constrain statistical power and prohibit claims of global hyperparameter optimality (`Colas et al., 2018`; `Ito et al., 2026`; `Mathieu et al., 2024`).

---

## 6. Research gap and empirical contribution (Stage 1.3)

*(Candidate gap formulation synthesized from verified corpus records in `docs/LITERATURE.md`; awaits Axel's review and approval before Phase 2 locks.)*

### 6.1 Synthesis of prior PBRS and reward-shaping studies

| Study | Shaping Type / Method | RL Algorithms Tested | Domain / Environment | HPO Comparison? | Key Result vs PBRS Limitation |
|---|---|---|---|---|---|
| **Ng et al. (1999)** | Static PBRS: $\gamma\Phi(s')-\Phi(s)$ | Tabular Q-learning / MDPs | Gridworld & navigation | No (analytical + fixed) | Proves necessity & sufficiency for optimal policy invariance under bounded state $\Phi(s)$. |
| **Wiewiora (2003)** | Static PBRS vs $Q_0 + \Phi$ init | Tabular Q-learning, SARSA | Tabular MDPs | No | Proves PBRS equals Q-value initialization bias; exact algebraic equivalence breaks with non-zero deep neural init. |
| **Devlin & Kudenko (2012)** | Dynamic time-indexed PBRS | Single-agent & MARL | Abstract games / multi-agent | No | Extends policy invariance to changing $\Phi(s,t)$ using $\gamma\Phi(s',t')-\Phi(s,t)$. |
| **Grześ (2017)** | Episodic PBRS constraint | Episodic MDP theory | Finite-horizon MDPs | No | Proves $\Phi(s_{\text{terminal}})=0$ is mandatory to avoid horizon-length invariance violations. |
| **Zou et al. (2019)** | Meta-learned $V$-prior PBRS | Model-free DRL | Shared-state tasks | No | Shows $\Phi = V^*$ is theoretically optimal for credit assignment; bad priors mislead exploration. |
| **Behboudian et al. (2022)** | DPBA vs PIES explicit shaping | Q / policy learners | Control benchmarks | No | Corrected dynamic PBRS advice can still slow learning even with useful advice. |
| **De Moor et al. (2022)** | Heuristic-teacher look-back PBRS | DQN | Perishable inventory | No (50 inits, best picked) | Heuristic PBRS stabilizes DQN, yet best-of-50 selection hides seed variance. |
| **Lv et al. (2022)** | DPBRS + Safety Rules + Trauma Memory | Augmented DDPG | 2-lane highway merge/LC | Author flagged no systematic HPO | Improved LC safety, yet confounded multiple modules and skipped systematic HPO due to cost. |
| **Lin et al. (2022)** | APF directional repulsion/attraction | DPPO | Autonomous driving sim | No | Uses non-potential Artificial Potential Fields (changes MDP reward objective, not true PBRS). |
| **Gupta et al. (2023)** | Heuristic PBRS & bi-level BARFI | Off-policy & on-policy RL | Gridworlds & control | Inner-outer bi-level meta-params | Demonstrates PBRS can harm finite-budget performance under bootstrapping & exploration bias. |
| **Wang et al. (2023)** | Inverse dynamic bisimulation PBRS | Discrete & continuous DRL | Atari & MuJoCo | No | Automates exploration potentials; prolonged sparse horizons remain sensitive. |
| **Forbes et al. (2024a, 2024b)** | PBIM / GRM intrinsic conversion | PPO / IM agents | Sparse-reward benchmarks | Fixed tuned baselines | Converts non-Markov intrinsic motivation to policy-invariant forms to halt reward hacking. |
| **Berducci et al. (2025)** | Hierarchical PBRS (HPRS) | Continuous DRL | 8 robotics + Safe Driving | Manual priority scaling | Enforces safety-before-progress hierarchy via gated potentials across 10 seeds; continuous only. |
| **Müller & Kudenko (2025)** | Bias-shifted & exponential PBRS | Tabular Q & DQN | CartPole + tabular MDPs | Explicit offset $b$ sweeps | Proves untrained DQN $Q_{\text{init}}$ vs base step reward mismatch governs whether PBRS helps or harms. |
| **Park et al. (2025)** | Sparse-to-Dense (S2D) potential transition | DQN and PPO | Gridworld, robot, 3D nav | No (transition timing only) | Potential dense rewards smoothed DQN Q-loss surfaces strongly while barely smoothing PPO policy loss surfaces. |

### 6.2 Synthesis of prior DQN, PPO, autonomous-driving, and HPO studies

| Study | Algorithms | Driving / Benchmark Task | Reward / Shaping Tested? | Tuning / HPO Protocol | Key Empirical Finding & Unanswered Gap |
|---|---|---|---|---|---|
| **de la Fuente & Vidal Guerra (2024)** | SB3 DQN, PPO, A2C | Atari Breakout | Raw game score only | Default / matched SB3 | Controlled single-codebase comparison, yet single visual Atari game with no PBRS or HPO factorial. |
| **Yildiz et al. (2026)** | PPO vs DQN | 8 discrete Gymnasium tasks | Default task rewards | Fixed defaults | Exposed ~2x DQN wall-clock cost per step and task-dependent winner reversals without PBRS or HPO. |
| **Ghasemi (2025)** | SB3 DQN, PPO, A2C | `highway-fast-v0`, `intersection-v0`, `racetrack-v0` | Default environment rewards | Manual (`lr=5e-4, g=0.9`) | DQN had ~20% crash rate vs <10% for PPO/A2C on `highway-fast-v0` (§3.6); manual settings, no PBRS, no CIs. |
| **Liu (2026)** | DQN, PPO, SAC, DDPG, PPO+SFT | 4-lane `highway-env` (IDM/MOBIL) | Base lane-change task reward | Manual per algorithm | DQN hit 90.27 km/h but 36.36% crashes vs PPO/SAC/DDPG 29-31% crashes; no HPO parity, no PBRS. |
| **Setiawan et al. (2024)** | DQN | `highway-env` (safe/normal/agg.) | Driving mode base weights | Manual mode configs | High completion rates (90.75-95.88%) coexisted with lower dense returns; excluded PPO, CIs, PBRS, HPO. |
| **Ma et al. (2025, preprint)** | PPO vs DQN, SAC, DDPG | `highway-env` lane-changing | Lane-change base reward | Undisclosed manual | Non-peer-reviewed preprint reporting PPO lane-change superiority without seed CIs, HPO, or PBRS. |
| **Ye et al. (2026)** | RSDPPO vs PPO baselines | 3-lane IDM/MOBIL highway | Additive safety + efficiency | Fixed (`lr=1e-4, g=0.97`, 5 seeds) | Showed reward-term range skews aggressiveness; excluded DQN, PBRS invariance, and HPO. |
| **Jaeger et al. (2025)** | PPO & AC-PPO | nuPlan & CARLA PlanT | Additive shaped vs simple | Batch-size scaling tests | Proved complex additive driving rewards fail under larger PPO minibatch sizes; omitted DQN and HPO. |
| **Han et al. (2024)** | LLM-evolved RL | 3 `highway-env` densities | Modified non-PBRS base rewards | LLM reflection loop | Traffic density changes success sharply; altered base objective rather than testing PBRS + HPO. |
| **Choi & Kim (2025)** | SAC + Pure Pursuit | CARLA unsignalized roundabout | Predictive Safety Potential (SP) | Matched SAC baseline | Predictive spatial risk outperformed distance/TTC terms; longitudinal SAC only, no DQN/PPO/Optuna contrast. |
| **Eimer et al. (2023)** | PPO & AutoRL baselines | Brax & Procgen | Unshaped benchmark returns | DEHB vs Random (3x5 vs 10 test) | Showed HPO flips algorithm ranks and tuning seeds overfit unless strictly disjoint from test seeds. |
| **Ito et al. (2026)** | PPO + Optuna + fANOVA | 4 quadrotor navigation tasks | Gate-passing task reward | 408 Optuna trials (10 seeds) | Discount factor $\gamma$ drove 32-38% of PPO variance vs 3.9% for lr; 10-50% gain over generic configs. |
| **Becktepe et al. (2026)** | Multiple RL algos (ARLBench) | Diverse control benchmarks | Unshaped Gym returns | 4,096 runs, 10 seeds | Demonstrated algorithm x environment HPO surfaces vary widely; excluded PBRS and driving tasks. |
| **Özkaya & Gauger (2026)** | DQN + GP Bayesian Opt | Non-holonomic parking | Parameterized non-PBRS shaping | 14D BO (10M steps/iter, 1k val) | Proved DQN hyperparameters and shaping weights co-depend strongly; mixed both inside BO, no PPO/PBRS comparison. |

### 6.3 Candidate research gap (beyond "nobody did this exact combination")

Across 97 full papers audited in `docs/LITERATURE.md`, pairwise building blocks are documented, yet no reviewed study isolates a **controlled $2 \times 2 \times 2$ comparison crossing algorithm (`DQN` vs `PPO`), strict policy-invariant PBRS (`Original` vs `Original + PBRS` with $\Phi(s_{\text{terminal}})=0$), and hyperparameter workflow (`Fixed` vs `Independent Optuna HPO`)** inside a single shared `highway-env` / `stable-baselines3` pipeline evaluated strictly on unshaped reward and multi-seed uncertainty intervals.

Scientific justification rests on **two interacting causal mechanisms**, not mere novelty by combination:

1. **Asymmetric value-update vs policy-gradient interactions under PBRS:** In off-policy DQN, PBRS enters one-step bootstrapped temporal-difference targets ($r_t + F_t + \gamma \max_a Q_{\theta^-}(s_{t+1}, a)$) and interacts directly with replay staleness, target-network sync lag, and initial $Q_{\text{init}}(s,a)$ offsets (Wiewiora, 2003; Müller & Kudenko, 2025; Park et al., 2025). In on-policy PPO, PBRS enters multi-step GAE($\lambda$) targets and clipped surrogate ratios $L^{\text{CLIP}}$, where advantage normalization rescales shaping variance and minibatch size alters gradient stability under shaped driving rewards (Schulman et al., 2017; Jaeger et al., 2025; Andrychowicz et al., 2021). Comparing DQN vs PPO under a shared stationary driving potential directly tests whether finite-budget PBRS behaves symmetrically or diverges across these two update rules.
2. **Hyperparameter confounding and tuning-reward co-dependence:** Existing `highway-env` benchmarks rely heavily on uncalibrated manual hyperparameters (Ghasemi, 2025; Liu, 2026; Setiawan et al., 2024) or tune reward terms alongside algorithmic parameters for one learner only (Özkaya & Gauger, 2026). Because $\gamma$, replay/rollout lengths, and update scales dominate RL performance (Ito et al., 2026; Becktepe et al., 2026), fixed hyperparameters tuned or copied from unshaped baselines can distort PBRS effectiveness or reverse apparent DQN-vs-PPO rankings once independent HPO adapts each condition under equal budgets and disjoint tuning/evaluation seeds (Eimer et al., 2023).

### 6.4 Intended empirical contribution and explicit non-claims

**Intended empirical contribution (subject to Axel's Exit Gate approval):** Provide an auditable, multi-seed, unshaped-evaluated empirical characterization of main effects and interactions across `{DQN, PPO} x {Original, PBRS} x {Fixed, Optuna HPO}` in `highway-env`, isolating how strictly policy-invariant shaping interacts with algorithm update mechanics and hyperparameter selection bias across return, collision safety, speed, sample efficiency, seed dispersion, and compute cost.

**Explicit non-claims:** This thesis will **not** claim universal dominance of PBRS over unshaped rewards, universal superiority of PPO over DQN, global optimality of bounded Optuna searches, equivalence between default PPO and excluded A2C (`Huang et al., 2022`), interchangeability of `highway-v0` and `highway-fast-v0`, or deployment readiness on physical autonomous vehicles (`Dulac-Arnold et al., 2021`).

---

## 7. Theoretical foundation for Chapter II (Stage 1.2)

### 7.1 Unified symbol and notation table

All mathematical equations across `RESEARCH.md`, `EXPERIMENT.md`, and planned Chapter II prose obey the unified notation below. Policy-gradient clipping uses $\varepsilon_{\text{clip}}$ so it never collides with DQN exploration rate $\epsilon$.

| Symbol | Meaning | Domain / Scope |
|---|---|---|
| $\mathcal{M}$ | Stationary Markov Decision Process tuple $(S, A, P, R, \gamma)$ | General MDP & PBRS |
| $S, s, s'$ | State space, current state $s_t$, and next state $s_{t+1}$ | General MDP & PBRS |
| $A, a, a_t$ | Action space and action selected at discrete step $t$ | MDP (`Discrete(5)` in `highway-env`) |
| $P(s' \mid s, a)$ | Transition probability kernel from $(s, a)$ to $s'$ | Environment dynamics |
| $R(s, a, s'), R_{\mathrm{env}}$ | Original unmodified environment scalar reward | Base MDP & unshaped eval |
| $\gamma$ | Discount factor $\gamma \in [0, 1)$ applied consistently across return, learner, and PBRS | MDP, DQN, PPO, PBRS |
| $\pi(a \mid s), \pi_\theta(a \mid s)$ | Policy (stochastic probability or parameterized actor network with weights $\theta$) | Policy learning & PPO |
| $G_t$ | Discounted return $\sum_{k=0}^{T-t-1} \gamma^k R_{t+k+1}$ (with $T = \infty$ in continuing tasks) | Episodic & continuing RL |
| $V^\pi(s), V_\phi(s)$ | True state-value function under $\pi$ and learned critic approximation with weights $\phi$ | Value & actor-critic RL |
| $Q^\pi(s, a), Q_\theta(s, a), Q_{\theta^-}(s, a)$ | Action-value function, online DQN Q-network weights $\theta$, and target network weights $\theta^-$ | Q-learning & DQN |
| $\mathcal{D}$ | Experience replay buffer storing transitions $(s_t, a_t, r_t, s_{t+1}, d_t)$ | Off-policy DQN |
| $d_t \in \{0, 1\}$ | Episode termination flag (`1` when `terminated=True`, `0` otherwise for bootstrap masking) | Episodic TD & GAE updates |
| $\ell_{\text{Huber}}$ | Smooth L1 / Huber loss used in `SB3 2.9.2` `DQN.train` (`F.smooth_l1_loss`) | DQN TD loss |
| $\epsilon \in [0, 1]$ | Exploration probability in $\epsilon$-greedy action selection (decayed from $\epsilon_{\text{init}}$ to $\epsilon_{\text{final}}$) | DQN exploration |
| $r_t(\theta)$ | Probability ratio $\exp(\log \pi_\theta(a_t \mid s_t) - \log \pi_{\theta_{\text{old}}}(a_t \mid s_t))$ | PPO surrogate ratio |
| $\delta_t$ | One-step TD residual $r_t + \gamma V_\phi(s_{t+1})(1 - d_{t+1}) - V_\phi(s_t)$ | GAE computation |
| $\lambda \in [0, 1]$ | Generalized Advantage Estimation trace parameter (`gae_lambda`) | PPO advantage estimator |
| $\hat{A}_t, G_t^\lambda$ | Estimated advantage and $\lambda$-return target ($\hat{A}_t + V_\phi(s_t)$) | PPO actor & critic targets |
| $\varepsilon_{\text{clip}} > 0$ | Surrogate clipping threshold (`clip_range`, e.g., `0.2`) | PPO clipped loss |
| $c_1, c_2$ | Value-function loss coefficient (`vf_coef`) and entropy bonus weight (`ent_coef`) | PPO composite objective |
| $\Phi(s)$ | Bounded state-only potential function $\Phi: S \to \mathbb{R}$ ($\Phi(s_{\text{terminal}}) = 0$) | Static PBRS |
| $F(s, a, s')$ | Additive PBRS shaping signal $\gamma \Phi(s') - \Phi(s)$ | PBRS transformation |
| $R_{\mathrm{train}}, R'$ | Shaped training reward $R_{\mathrm{env}} + F(s, a, s')$ | PBRS training signal |
| $b, Q_{\text{init}}$ | Constant potential offset $b$ and untrained neural initial Q-value scale | Deep PBRS analysis |
| $\psi, v, l, L$ | Ego heading angle ($\psi$), forward speed ($v$), discrete lane index ($l \in \{0,\dots,L-1\}$), lane count ($L$) | `highway-env 1.12.1` kinematics |
| $w_{\text{col}}, w_{\text{lane}}, w_{\text{speed}}$ | Highway reward config weights (`collision_reward`, `right_lane_reward`, `high_speed_reward`) | `highway-env 1.12.1` reward |

### 7.2 Reinforcement learning problem and Markov Decision Process formalism

Reinforcement learning models sequential decision-making through closed-loop interaction between a learning agent and a stochastic environment (Sutton & Barto, 2016). Formally, the environment is represented as a discrete-time Markov Decision Process $\mathcal{M} = (S, A, P, R, \gamma)$. At timestep $t$, the agent observes state $s_t \in S$, chooses action $a_t \in A$ according to its policy $\pi(a \mid s)$, receives scalar reward $r_t = R(s_t, a_t, s_{t+1})$, and transitions to next state $s_{t+1} \sim P(\cdot \mid s_t, a_t)$. Under the Markov property, future transitions depend only on the current state-action pair $(s_t, a_t)$ rather than earlier history.

The agent optimizes expected discounted return from timestep $t$:

$$G_t = \sum_{k=0}^{T - t - 1} \gamma^k r_{t+k}$$

where $\gamma \in [0, 1)$ weights immediate versus delayed rewards (discounting uncertainty and stabilizing infinite sums when $T = \infty$; Sutton & Barto, 2016). Balancing exploration (sampling uncertain actions to uncover better long-run trajectories) against exploitation (executing high-value actions) governs whether finite-sample learners escape local optima (Sutton & Barto, 2016). In modern episodic RL software interfaces formalized by Gymnasium (Kwiatkowski et al., 2025), step outcomes distinguish genuine terminal absorbing states (`terminated=True`, where remaining episode return is zero and $d_t = 1$) from time-limit horizon cutoffs (`truncated=True`, where value bootstrapping continues with $d_t = 0$). Confusing termination with truncation introduces systematic boundary bias in value estimation and episodic shaping (Grześ, 2017; Kwiatkowski et al., 2025).

### 7.3 Value functions, Bellman relationships, and policy learning

For any policy $\pi$, the state-value function $V^\pi(s)$ and action-value function $Q^\pi(s,a)$ quantify expected discounted return under $\pi$:

$$V^\pi(s) = \mathbb{E}_\pi[G_t \mid s_t = s], \qquad Q^\pi(s, a) = \mathbb{E}_\pi[G_t \mid s_t = s, a_t = a], \qquad A^\pi(s,a) = Q^\pi(s,a) - V^\pi(s)$$

Both functions satisfy recursive Bellman expectation and optimality equations relating immediate rewards to discounted successor values (Sutton & Barto, 2016):

$$V^*(s) = \max_{a \in A} \sum_{s' \in S} P(s' \mid s, a)\left[R(s, a, s') + \gamma V^*(s')\right], \qquad Q^*(s, a) = \sum_{s' \in S} P(s' \mid s, a)\left[R(s, a, s') + \gamma \max_{a' \in A} Q^*(s', a')\right]$$

Algorithms solve this optimization along two broad update paradigms (Sutton & Barto, 2016): **off-policy** value-based methods learn $Q^*(s,a)$ directly toward the greedy target policy using transitions gathered under an exploratory behavior policy (e.g., $\epsilon$-greedy DQN replaying past transitions), whereas **on-policy** policy-gradient and actor-critic methods collect fresh trajectories directly under the current stochastic policy $\pi_\theta$ to estimate gradient ascent directions over expected returns.

### 7.4 Deep reinforcement learning and function approximation

High-dimensional or continuous state spaces (such as kinematic traffic arrays or sensory grids) render exact tabular lookup infeasible, requiring neural function approximators $Q_\theta(s, a)$, $\pi_\theta(a \mid s)$, and $V_\phi(s)$ to generalize across unseen states (Mnih et al., 2013, 2015). Combining neural approximation, bootstrapping, and non-stationary online state distributions violates classical tabular convergence guarantees and makes deep RL sensitive to correlation across consecutive samples, moving regression targets, activation/reward scale, initialization, and codebase details (Mnih et al., 2015; Henderson et al., 2018; Andrychowicz et al., 2021). Empirically, Henderson et al. (2018) proved that minor implementation and hyperparameter variations across codebases routinely surpass nominal differences between algorithms, motivating reliance on unit-tested shared algorithm baselines such as Stable-Baselines3 (Raffin et al., 2021).

### 7.5 Deep Q-Network (DQN) mechanics and SB3 formulation

Deep Q-Network (Mnih et al., 2013, 2015) pairs tabular Q-learning with deep neural networks over a **discrete action set** $A$ via three stabilizing components:

1. **Experience replay buffer ($\mathcal{D}$):** Transitions $(s_t, a_t, r_t, s_{t+1}, d_t)$ enter a FIFO replay buffer; training updates sample uniform random minibatches from $\mathcal{D}$, breaking temporal sample correlations and permitting off-policy sample reuse across past behavior policies (Mnih et al., 2013).
2. **Frozen target network ($Q_{\theta^-}$):** A separate copy of parameters $\theta^-$ stays fixed between periodic hard updates (`target_update_interval` steps in SB3 vanilla DQN; soft Polyak averaging $\tau \in (0,1]$ if configured), preventing oscillatory moving-target divergence during bootstrapping (Mnih et al., 2015).
3. **$\epsilon$-greedy exploration:** During collection, the agent selects a uniform random action with probability $\epsilon$ (annealed linearly over `exploration_fraction` from `exploration_initial_eps` to `exploration_final_eps`) and selects $\arg\max_{a \in A} Q_\theta(s_t, a)$ otherwise.

Direct inspection of installed `stable-baselines3 2.9.2` `DQN.train` (`ALGORITHMS.md` L17 confirms vanilla DQN without Double-DQN, Dueling, or Prioritized Experience Replay) verifies the exact regression target and smooth L1 / Huber loss:

$$y_t = r_t + (1 - d_t) \gamma^{n_{\text{step}}} \max_{a' \in A} Q_{\theta^-}(s_{t+1}, a'), \qquad \mathcal{L}_{\text{DQN}}(\theta) = \mathbb{E}_{(s_t, a_t, r_t, s_{t+1}, d_t) \sim \mathcal{D}} \left[ \ell_{\text{Huber}}\!\left(Q_\theta(s_t, a_t) - y_t\right) \right]$$

where `n_steps=1` by default in `SB3 2.9.2` (`discounts = gamma`), `learning_starts=100` defaults (`EXPERIMENT.md` §4), and discrete greedy $\max_{a'}$ selection introduces positive Q-overestimation and frequent maneuver switching tendencies unless target updates and exploration are well tuned (Ghasemi, 2025; Liu, 2026; Sachdeva et al., 2024). Because standard DQN outputs one scalar per discrete action, it requires no continuous discretization on `highway-env` `DiscreteMetaAction` tasks (`Ghasemi, 2025`, Section 3.6).

### 7.6 Proximal Policy Optimization (PPO) mechanics and SB3 formulation

Proximal Policy Optimization (Schulman et al., 2017) is an **on-policy actor-critic** algorithm optimizing a parameterized stochastic actor $\pi_\theta(a \mid s)$ alongside a state-value critic $V_\phi(s)$ (or shared feature trunk). After gathering a finite rollout buffer of length `n_steps` per parallel environment, PPO computes Temporal-Difference residuals and Generalized Advantage Estimation ($\mathrm{GAE}(\lambda)$) recursively, verified directly in `SB3 2.9.2` `RolloutBuffer.compute_returns_and_advantage`:

$$\delta_t = r_t + \gamma V_\phi(s_{t+1})(1 - d_{t+1}) - V_\phi(s_t), \qquad \hat{A}_t = \sum_{k=0}^{T_{\text{buf}}-1} (\gamma \lambda)^k \delta_{t+k} \prod_{j=1}^k (1 - d_{t+j}), \qquad G_t^\lambda = \hat{A}_t + V_\phi(s_t)$$

PPO then alternates $K$ optimization epochs (`n_epochs`) of minibatch stochastic gradient updates over the rollout using the clipped surrogate ratio $r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$ and (with default `clip_range_vf=None`) MSE value loss plus policy entropy regularization, verified in `SB3 2.9.2` `PPO.train`:

$$L^{\text{CLIP}}(\theta) = \hat{\mathbb{E}}_t \left[ \min\!\left( r_t(\theta)\hat{A}_t,\; \mathrm{clip}\!\left(r_t(\theta),\, 1 - \varepsilon_{\text{clip}},\, 1 + \varepsilon_{\text{clip}}\right)\hat{A}_t \right) \right]$$

$$\mathcal{L}_{\text{PPO}}(\theta, \phi) = -L^{\text{CLIP}}(\theta) + c_2\,\mathbb{E}_t\left[-\mathcal{H}(\pi_\theta(\cdot \mid s_t))\right] + c_1\,\mathbb{E}_t\left[\left(G_t^\lambda - V_\phi(s_t)\right)^2\right]$$

where SB3 normalizes minibatch advantages $\hat{A}_t$ by default (`normalize_advantage=True`), rescales policy gradients automatically across reward magnitudes, and uses Adam (`lr=3e-4` default; `EXPERIMENT.md` §4). Note the exact distinction established by Huang et al. (2022): synchronous Advantage Actor-Critic (`A2C`, descended from Mnih et al., 2016) equals PPO *only* under degenerate restrictions (`n_epochs=1`, full-batch `batch_size`, `gae_lambda=1`, no advantage normalization, no value clipping, `lr=7e-4`, RMSprop); standard multi-epoch clipped Adam PPO updates differ structurally and empirically. Further, Andrychowicz et al. (2021) confirmed GAE $\lambda$ and value loss formulation affect stability strongly, while Jaeger et al. (2025) showed complex additive multi-term driving rewards can fail under larger PPO minibatch sizes.

### 7.7 Reward engineering versus policy-invariant reward shaping

Reward engineering designs or tunes the base MDP reward $R(s,a,s')$ directly to encode domain goals, such as speed, safety distance, comfort, and lane keeping in autonomous driving (Abouelazm et al., 2024; Ibrahim et al., 2024). Changing base reward component weights, discretizing hazard buckets (Petryshyn et al., 2024), or injecting instantaneous Artificial Potential Field repulsion/attraction penalties (Lin et al., 2022) fundamentally modifies the optimization objective $\mathcal{M} \to \widetilde{\mathcal{M}}$ (Ibrahim et al., 2024; Roy, 2024). Uncalibrated proxy bonuses induce reward hacking: agents exploit proxy loops or excessively passive car-following rather than intended safe progress (Leike et al., 2017; Laidlaw et al., 2025; Shu et al., 2025). Even small changes in linear term scales shift aggressiveness in highway driving (Ye et al., 2026). Therefore, controlled reward-shaping experiments must keep the underlying base MDP reward $R_{\mathrm{env}}$ untouched, inject shaping purely via a separate additive difference wrapper, and measure final agents strictly on unmodified $R_{\mathrm{env}}$ and safety outcomes (Leike et al., 2017; Ibrahim et al., 2024).

### 7.8 Potential-Based Reward Shaping (PBRS): theory and deep RL conditions

Ng et al. (1999) introduced Potential-Based Reward Shaping by transforming the training reward $\mathcal{M} = (S, A, P, R, \gamma)$ into $\mathcal{M}' = (S, A, P, R', \gamma)$ via:

$$R'(s, a, s') = R(s, a, s') + F(s, a, s'), \qquad F(s, a, s') = \gamma \Phi(s') - \Phi(s)$$

for a real-valued, bounded state-only potential function $\Phi: S \to \mathbb{R}$. Across any finite trajectory $s_0, s_1, \dots, s_T$, discounted shaping contributions telescope:

$$\sum_{t=0}^{T-1} \gamma^t F(s_t, a_t, s_{t+1}) = \sum_{t=0}^{T-1} \gamma^t \left[\gamma \Phi(s_{t+1}) - \Phi(s_t)\right] = \gamma^T \Phi(s_T) - \Phi(s_0)$$

In infinite-horizon discounted MDPs ($T \to \infty$ with bounded $\Phi$), $\gamma^T \Phi(s_T) \to 0$ and the constant initial offset $-\Phi(s_0)$ does not depend on actions taken; Ng et al. (1999, Theorem 1) proved this $\gamma\Phi(s') - \Phi(s)$ structure is both **necessary and sufficient** (absent prior model knowledge) for every optimal policy of $\mathcal{M}'$ to remain optimal in $\mathcal{M}$ (with $Q^*_{\mathcal{M}'}(s,a) = Q^*_{\mathcal{M}}(s,a) - \Phi(s)$).

Three mathematical refinements govern practical deep RL deployment in this thesis:

1. **Episodic zero-terminal requirement:** In episodic MDPs where trajectories halt upon reaching terminal states at variable lengths $T$, the $\gamma^T \Phi(s_T)$ residual varies across policies unless **$\Phi(s_{\text{terminal}}) = 0$** for all absorbing/terminal states (Grześ, 2017). Time-limit truncations (`truncated=True`) must not zero out $\Phi(s')$ erroneously since the underlying trajectory continues via value bootstrapping (Kwiatkowski et al., 2025).
2. **Static vs dynamic PBRS distinction:** When potentials stay fixed functions of Markov state $s$, the stationary formula $\gamma \Phi(s') - \Phi(s)$ applies directly; time-varying potentials require the extended time-indexed form $F(s, t, s', t') = \gamma \Phi(s', t') - \Phi(s, t)$ to avoid distorting policies (Devlin & Kudenko, 2012).
3. **Deep Q-initialization mismatch and finite-budget limits:** Wiewiora (2003) proved PBRS is algebraically equivalent to initializing tabular action values at $Q_0(s,a) + \Phi(s)$. Extending this link to neural DQN, Müller and Kudenko (2025) showed untrained networks begin with nonzero $Q_{\text{init}}(s,a)$ outputs; when external step rewards $r_\infty$ and $(1 - \gamma)Q_{\text{init}}$ conflict in sign or magnitude with unshifted potentials, PBRS can impede early DQN exploration unless bias-shifted by $b$ or rescaled appropriately. Similarly, Gupta et al. (2023) proved finite update budgets, bootstrapping bias, or imperfect potentials ($\Phi \neq V^*$; Zou et al., 2019) can degrade empirical returns despite asymptotic policy invariance.

*Status of potential (`speed_headway_exp`):* Verified in Phase 3 unit tests (`tests/test_pbrs.py`) and Pilot P3 live diagnostics (`EXPERIMENT.md` §3.5: `max_additive_error <= 2.84e-14`, `terminated` $\Phi=0$ enforced `100%`, `truncated` continuation preserved, `4`-neighbor occlusion discrepancy `0.00028`-`0.00043`, shaping-to-env ratio `2.93%`-`4.44%`, and untrained DQN $Q_{\text{init}} = -0.0740$ vs $\Phi = 0.2778$); **frozen** (`alpha = 0.5`, `bias = 0.0`) for Phase 5.

### 7.9 Hyperparameters, manual tuning, and automated HPO

Deep RL performance and relative algorithm rankings vary dramatically with learning rate, discount factor $\gamma$, network size, replay/rollout sizes, exploration schedules, and clipping constants (Henderson et al., 2018; Andrychowicz et al., 2021; Becktepe et al., 2026). Manual trial-and-error tuning suffers from unstated search budgets, subjective stopping rules, and bias toward familiar default algorithms (`Eimer et al., 2023`; `Chen et al., 2024`), while using arbitrary defaults or copying configurations across distinct reward structures breaks parity (`Özkaya & Gauger, 2026`; `Ito et al., 2026`). Automated HPO replaces informal selection with explicit, logged search spaces, objective metrics, and fixed compute budgets, provided tuning seeds and final evaluation seeds stay strictly separated so HPO does not overfit seed noise (`Eimer et al., 2023`; `Patterson et al., 2024`).

### 7.10 Optuna framework concepts

Optuna (Akiba et al., 2019) formalizes hyperparameter optimization around four core abstractions:

- **Study:** An optimization campaign coordinating trial execution, persistence storage, and optimization direction (`maximize` validation objective).
- **Trial & Define-by-Run Search Space:** A single configuration evaluation where Python trial logic suggests hyperparameters dynamically (`suggest_float`, `suggest_int`, `suggest_categorical`), accommodating conditional parameter dependencies cleanly.
- **Objective Function:** Deterministic evaluation mapping a sampled configuration to a scalar selection metric (here, planned on **unshaped** held-out validation performance rather than shaped training reward; `EXPERIMENT.md` §5, `MILESTONES.md` Stage 2.2).
- **Sampler & Pruner:** Bayesian Tree-structured Parzen Estimator (TPE) samplers model promising regions from completed trials while bandit pruners (e.g., Successive Halving / Hyperband concepts analyzed in Akiba et al., 2019; Falkner et al., 2018) stop underperforming trials early once minimum warmup steps prevent discarding slow-converging RL runs prematurely.

### 7.11 Simulated highway driving environment (`highway-env`)

`highway-env` (Leurent, 2018; installed `1.12.1`) simulates tactical autonomous highway decision-making atop Gymnasium (Kwiatkowski et al., 2025). The ego vehicle maneuvers along straight multi-lane roadways populated by surrounding vehicles governed by Intelligent Driver Model (IDM) longitudinal car-following and MOBIL lane-changing rules (Leurent, 2018; Liu, 2026). Verified direct source inspection (`EXPERIMENT.md` §2) establishes:

- **Observation space (`Kinematics`):** `(5, 5)` `float32` tensor describing the ego vehicle plus the four closest surrounding vehicles across `[presence, x, y, vx, vy]`, with `normalize=True` and neighbor coordinates expressed relative to the ego (`absolute=False`).
- **Action space (`DiscreteMetaAction`):** Five discrete tactical meta-actions (`{0: 'LANE_LEFT', 1: 'IDLE', 2: 'LANE_RIGHT', 3: 'FASTER', 4: 'SLOWER'}`).
- **Original unmodified reward (`HighwayEnv._rewards` & `_reward`):** Computes `forward_speed = v * cos(psi)`, linearly maps `forward_speed` from `reward_speed_range = [20, 30]` clipped onto `[0, 1]`, computes `right_lane = l / max(L - 1, 1)` and `collision = I(crashed)`, sums configured weights ($w_{\text{col}} = -1, w_{\text{lane}} = 0.1, w_{\text{speed}} = 0.4$; `lane_change_reward = 0` is omitted in `_rewards()`), maps `[-1, 0.5]` onto `[0, 1]` under `normalize_reward=True`, and multiplies by `on_road_reward` $\in \{0, 1\}$.
- **Termination vs truncation:** `_is_terminated()` triggers on `vehicle.crashed or (offroad_terminal and not on_road)`, whereas `_is_truncated()` triggers when episode `time >= duration`.
- **Selected environment (`highway-fast-v0` vs rejected `highway-v0`):** Identical observations, actions, and reward mappings, differing strictly in five parameters (`simulation_frequency` 5 vs 15 Hz, `lanes_count` 3 vs 4, `vehicles_count` 20 vs 50, `duration` 30 vs 40 s, `ego_spacing` 1.5 vs 2.0). Pilot P5 (`2026-12-01`) measured `10.35x` (DQN) and `11.16x` (PPO) speedup and locked **`highway-fast-v0`** for all Phase 5 runs; real-world vehicle generalization and cross-variant equivalence are explicitly excluded (Berta et al., 2024; Dulac-Arnold et al., 2021).

### 7.12 Evaluation, statistical inference, and reproducibility principles

Methodological syntheses across deep RL emphasize four pillars governing Chapter III/IV design (Henderson et al., 2018; Colas et al., 2018; Pineau et al., 2020; Bouthillier et al., 2021; Agarwal et al., 2021; Patterson et al., 2024; Mathieu et al., 2024; Huang et al., 2024):

1. **Unit of analysis (`seed != episode`):** Individual evaluation rollouts within one trained model are correlated repeats, never independent training replicates; the statistical unit is one independently trained random seed, with small 3-to-5 seed samples shown unreliable when comparing stochastic deep RL agents (Colas et al., 2018; Mathieu et al., 2024).
2. **Unshaped multi-metric evaluation separation:** Original reward $R_{\mathrm{env}}$, shaping signal $F$, and total training reward $R_{\mathrm{train}}$ must stay strictly separated in logs (`Leike et al., 2017`; `EXPERIMENT.md` §6), and final evaluation must score deterministic (`deterministic=True`) policies strictly on unshaped $R_{\mathrm{env}}$, crash/collision rate, completion rate, forward speed, survival steps, and wall-clock training + HPO time (`Setiawan et al., 2024`; `Liu, 2026`).
3. **Uncertainty-bounded distributions:** Point means alone distort skewed deep RL outcomes; reporting must preserve all per-seed values alongside Interquartile Mean (IQM), median, mean, SD, IQR, non-parametric percentile bootstrap 95% confidence intervals (`B = 10,000` independent-group resamples), learning-curve sample efficiency profiles, and direct condition plus difference-in-differences comparisons bounded by those bootstrap CIs (Agarwal et al., 2021; Colas et al., 2018; Mathieu et al., 2024).
4. **Full execution provenance:** Recording exact Python, OS/GPU, `gymnasium`, `highway-env`, `stable-baselines3`, and `optuna` versions, exact configurations, random seeds, checkpoints, and wall-clock timings ensures repeatability across workstations (Pineau et al., 2020; Huang et al., 2024).

---

## 8. Updated Chapter I planning and Chapter II theory outline (Stage 1.4)

To align the active experimental design with `docs/THESIS_GUIDE_2025.md` and `docs/AUTHOR_WRITING_STYLE.md`, planned manuscript Chapters I and II follow the verified Bahasa Indonesia thesis structure below while avoiding first-person pronouns (*saya, kami, kita, kamu*), keeping established English RL terms italicized (e.g., *reward shaping*, *replay buffer*, *clipped surrogate objective*) paired with first-use parenthetical Indonesian bridges, and preserving Form 4 institutional fit (`THESIS_GUIDE_2025.md` §1.4: *"Menganalisis dan membandingkan beberapa algoritma atau metode dalam informatika"*).

### Planned Chapter I outline (`BAB I PENDAHULUAN`)

1. **1.1 Latar Belakang:** Four-step plain-word funnel per `AUTHOR_WRITING_STYLE.md` §3.2.B (zero formulas, symbols, or internal IDs in manuscript prose): (1) direct opening on tactical highway decision-making and RL (`Sutton & Barto, 2016`; `Bécsi et al., 2018`; `Leurent, 2018`; `Berta et al., 2024`; `Liu, 2026`), (2) `Namun,` pivot to DQN vs PPO update differences, multi-objective driving reward trade-offs, PBRS theoretical invariance vs finite-budget uncertainty, and hyperparameter sensitivity, (3) empirical/theoretical citations (`Mnih et al., 2013, 2015`; `Schulman et al., 2017`; `Ghasemi, 2025`; `Setiawan et al., 2024`; `Yildiz et al., 2026`; `Ng et al., 1999`; `Grześ, 2017`; `Müller & Kudenko, 2025`; `Gupta et al., 2023`; `Park et al., 2025`; `Ito et al., 2026`; `Becktepe et al., 2026`; `Eimer et al., 2023`; `Özkaya & Gauger, 2026`), (4) exact `2 X 2 X 2` comparative focus (`DQN/PPO X Original/PBRS X Fixed/Optuna`) and explicit scope exclusion of A2C (`Huang et al., 2022`).
2. **1.2 Rumusan Masalah:** One overarching paragraph (`RQ0`) followed by **4 numbered questions** (`1.`-`4.`) in plain Indonesian without internal IDs or symbols, using alphabet `X` (`Kondisi Reward X Strategi Hyperparameter`).
3. **1.3 Maksud dan Tujuan:** One overarching intent statement followed by **4 numbered objectives** (`1.`-`4.`) paired **1-to-1** with the 4 research questions in `1.2` (`Algoritma X Kondisi Reward X Strategi Hyperparameter` with `X` notation).
4. **1.4 Batasan Masalah:** Six numbered items with plain-text lead-in labels (`Algoritma yang diuji`, `Lingkungan simulasi`, `Kondisi` *reward*, `Strategi penalaan parameter`, `Evaluasi dan replikasi`, `Batasan generalisasi`) without symbols, tables, or internal IDs (locking `highway-fast-v0` selected via Pilot P5).
5. **1.5 Kegunaan Hasil:** Empiris dan metodologis (pipeline reprodusibel + pemisahan *seed* penalaan dan pengujian).
6. **1.6 Sistematika Penulisan:** Summary of Bab I-V (using `2 X 2 X 2` and avoiding internal IDs while flagging advisor confirmation for Bab III/IV layout).

### Planned Chapter II outline (`BAB II LANDASAN TEORI`)

*(Note on `THESIS_GUIDE_2025.md` §§2.1-2.5 & §3.3 compatibility: Draft Chapter II uses accessible high-level Indonesian prose without mathematical tables or symbol dumps; confirm exact Bab II subbab numbering for Form 4 empirical ML comparison and APA 7th consistency with the thesis advisor before final submission.)*

1. **2.1 Metodologi Penelitian (`2.1.1` Eksperimental Komparatif & `2.1.2` Reprodusibilitas dan Validitas Statistik):** Factorial `2 X 2 X 2` design, tuning/test seed separation, seed-level independent unit vs nested episodes, IQM/IQR/bootstrap uncertainty (`Henderson et al., 2018`; `Colas et al., 2018`; `Pineau et al., 2020`; `Bouthillier et al., 2021`; `Agarwal et al., 2021`; `Patterson et al., 2024`; `Mathieu et al., 2024`).
2. **2.2 Teori Khusus Tugas Akhir:** *(Plain-word high-level conceptual coverage; no notation table, no related-work table, and ONLY the two canonical PBRS equations allowed in `2.2.7`)*:
   - `2.2.1` RL & MDP in plain words (`terminated` vs `truncated` per `Kwiatkowski et al., 2025`; `Grześ, 2017`).
   - `2.2.2` Fungsi Nilai dan Pendekatan Pembaruan (*state-value*, *action-value*, *advantage*, recursive Bellman idea, *off-policy* vs *on-policy* in plain words).
   - `2.2.3` Deep Reinforcement Learning (`Mnih et al., 2013, 2015`; `Raffin et al., 2021`).
   - `2.2.4` Deep Q-Network (`DQN`: *replay buffer*, *target network*, *epsilon-greedy*, Huber loss in plain words).
   - `2.2.5` Proximal Policy Optimization (`PPO`: *actor-critic*, GAE, normalized advantage, *clipped surrogate objective*, entropy bonus, `Huang et al., 2022` qualification in plain words).
   - `2.2.6` Rekayasa *Reward* dan Tantangan Spesifikasi.
   - `2.2.7` *Potential-Based Reward Shaping* (`Ng et al., 1999`, `Grześ, 2017`, `Wiewiora, 2003`, `Müller & Kudenko, 2025`, `Gupta et al., 2023`), containing **only** `F(s, s') = \gamma \Phi(s') - \Phi(s)` and `R'(s, a, s') = R(s, a, s') + F(s, s')` plus plain-word explanation of terminal potential = 0.
   - `2.2.8` *Hyperparameter Optimization* dan Kerangka Optuna (`Akiba et al., 2019`; `Eimer et al., 2023`; `Ito et al., 2026`; `Becktepe et al., 2026`; `Özkaya & Gauger, 2026`).
   - `2.2.9` Lingkungan Simulasi Berkendara Jalan Tol (`highway-env 1.12.1`, 24 shared vs 5 distinct config keys in prose).
   - `2.2.10` Evaluasi Kinerja, Efisiensi Sampel, Stabilitas, dan Inferensi Statistik (plain-word description without `T_thresh`, `G_raw`, or `N` symbols).
   - `2.2.11` Penelitian Terkait (prose synthesis without comparison table) dan Kesenjangan Penelitian (`P1-05`: formal working hypotheses `H1`-`H4` excluded per Axel `2026-12-06`; Chapter III/IV/V answer `RQ0`-`RQ4` directly).
3. **2.3 Perangkat Lunak yang Digunakan:** Python `3.12.16`, Gymnasium `1.4.0` (`Kwiatkowski et al., 2025`), `highway-env 1.12.1` (`Leurent, 2018`), `stable-baselines3 2.9.2` (`Raffin et al., 2021`), dan `Optuna 5.1.0` (`Akiba et al., 2019`).

### Planned Chapter III frozen-protocol outline (`BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`, Option B)

Following Phase 4 Pilots P1-P6, the Option B scope update (`EXPERIMENT.md` §§2-10), Axel's Pass 1 sign-off (`2026-12-06`: locked heading `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN`, preserving the submitted UAS section/table structure while syncing content accuracy, equations, and validated numbers, with `IV`/`DV`/`CV` tables excluded per `P1-06`), and Axel's Pass 2/3 approval of `M2-01` to `M2-07` enacted in code/YAML on `2026-12-06` (rebuilt into `docs/DRAFT_REPORT.*` after Pass 4), Chapter III (`§§3.1-3.10`, `Gambar 1`-`3`, `Tabel 1`-`22`, primary Ubuntu RTX 3050 PC only) documents the executed protocol transparently:
- **Research overview & chronological workflow diagram (`§3.1`):** Chronological research progression from preparation (`2 x 2 x 2` factorial design), sequential `Pilot P1`-`P6` decision gates, configuration lock, two-branch Fixed/Optuna paths, `160`-model main experiment, unshaped evaluation, to cross-seed comparison (`Gambar 1`).
- **Software/hardware specification (`§3.2`):** General CLI system overview leading into primary Ubuntu RTX 3050 PC hardware (`Tabel 1`, including `OMP_NUM_THREADS = 1` / `MKL_NUM_THREADS = 1` oversubscription note) and full locked `requirements-lock.txt` inventory with one library per row and vertically merged categories (`Tabel 2`).
- **Factorial design (`§3.3`):** `E01`-`E08` matrix (`Tabel 3`), condition-pair comparisons, A2C/environment-factor exclusions, and independent-seed unit of analysis (variable summary table removed for clarity).
- **Step-by-step pilot progression (`§§3.4.1-3.4.6`):** Structured per-stage `Pilot P1`-`P6` prose answering what was tested, what resulted, and what decision followed (`Tabel 4`-`15`: `P1` performance/action split, `P2` separate DQN/PPO candidate configs and results with `SD` and lane-change rate, `P3` `Gambar 2` PBRS interaction loop and single summary `Tabel 10` shaping-ratio table, `P4` Optuna settings and separated completed/pruned trial results, `P5` `highway-v0` vs `highway-fast-v0` parameter comparison and split speed/outcome tables, and concise prose `P6` integration verification).
- **Selected simulation environment (`§3.5`):** Concise summary of `highway-fast-v0` (`5 Hz` physics, `3` lanes, `20` IDM/MOBIL vehicles, `30 s` horizon, `ego_spacing = 1.5`) referring back to `P5` (`§3.4.5`) plus raw unannotated live capture (`Gambar 3`).
- **Algorithms & fixed configurations (`§3.6`):** Plain-first SB3 `2.9.2` DQN vs PPO comparison and separate SB3 default vs frozen manual tables for DQN (`Tabel 16`, `DQN T3`) and PPO (`Tabel 17`, `PPO T2`) moved from `§3.8` into `§3.6` (`E01 = E02`, `E05 = E06`).
- **Original reward & PBRS wrapper (`§3.7`):** Unmodified base reward weights before canonical PBRS equations and symbol list (`Gambar 2` loop), plain-Indonesian `speed_headway_exp` constants (`Tabel 18`: `alpha = 0.5`, `bias = 0.0`, `w_speed = w_headway = 0.5`, `v_target = 30.0 m/s`, `sigma_v = 5.0 m/s`, `d0 = 30.0 m`), `(5, 5)` observation features, terminal $\Phi=0$ vs truncation bootstrapping, and partial-observability caveats.
- **Optuna HPO (`§3.8`):** `4` independent Optuna `TPESampler(seed=42)` + `MedianPruner(n_startup_trials=10, warmup=60% = 15,000)` studies (**enacted in Pass 3 per `M2-02`/`M2-03`/`M2-04`**: `30` trials x `25,000` steps x `2` seeds `[200, 201]`, `K_val = 20` on `{300..319}`, unshaped Option A objective, DQN `gradient_steps = 1` & `train_freq in {1, 2, 4}`, PPO `ent_coef in [1e-3, 0.05]`, `best_algorithm_config.yaml` auto-inheriting `hpo_study_id`/`best_trial_id`, separate parameter/type/range search spaces in `Tabel 19`-`20`, bounded search optimality note, and 2-seed `[200, 201]` generalization limitation synced with `§1.4`).
- **Training, evaluation & comparison protocol (`§§3.9-3.10`):** Disjoint seed partitions (`Tabel 21`), `T_train = 100,000` steps across `20` held-out seeds in 4 batches of 5 seeds, `eval_freq = 10,000` (`K = 20` periodic `{5000..5019}`), `checkpoint_freq = 25,000`, standalone `K = 30` final evaluation on disjoint `{6000..6029}` (`src/evaluate.py --seed-set final`), `tau_R = 23.0` (`22.5` fallback) / `tau_c = 0.10` (`consecutive = 2`), `20`-seed rationale, tabular evaluation metric definitions (`Tabel 22`) grouping all five evaluation dimensions with `offroad_terminal = False` clarity, and direct comparisons via per-seed values, Mean/SD/Median/IQR/IQM, 95% percentile bootstrap CIs (`seed = 42`, `final_eval/eval_summary.csv` preferred), and numbered `1.`-`4.` difference-in-differences questions (`EXPERIMENT.md` §8.1). *(Exact Bab III/IV subbab titles remain open to thesis-advisor confirmation alongside `THESIS_GUIDE_2025.md`.)*

---

## 9. Document authority map and Phase 0/1 reconciliation summary

Per Stage 0.5 and Phase 1 reconciliation, repository documents follow a strict authority hierarchy:

| Document | Role / Authority Level | Scope & Notes |
|---|---|---|
| [`AGENTS.md`](../AGENTS.md) | Governance (highest operational authority) | Mode separation, methodological change control, research integrity, documentation sync |
| [`docs/MILESTONES.md`](MILESTONES.md) | Operational tracker & decision register | Phase checklists, gate approvals, D01-D20 register, unresolved decisions |
| [`docs/CHANGELOG.md`](CHANGELOG.md) | Append-only handoff & execution log | Timestamped record of decisions, edits, runs, verification outputs |
| [`docs/RESEARCH.md`](RESEARCH.md) | Authoritative research design & Chapter II spec | Audited problem narrative (§2), aligned RQs/ROs without formal hypotheses (§4), scope (§5), research gap (§6), unified Chapter II theory & symbols (§7), Chapter I/II/III outlines (§8) |
| [`docs/EXPERIMENT.md`](EXPERIMENT.md) | Authoritative experimental protocol | E01-E08 factorial matrix, verified package/env specs, logging & evaluation protocol |
| [`docs/LITERATURE.md`](LITERATURE.md) | Authoritative bibliography & synthesis | Audited 103->98 corpus mapping, 97 paper records, §§3-5 thematic synthesis & candidate gap |
| [`docs/ALGORITHMS.md`](ALGORITHMS.md) | Reference background (non-authoritative for locks) | Algorithm equations and conceptual summaries; verified against `SB3 2.9.2` where used |
| [`docs/HIGHWAY_ENV.md`](HIGHWAY_ENV.md) | Reference background (stale minor defaults) | Stale `offscreen_rendering: None` and omitted `neighbour_vehicles_connected_lanes`; superseded by `EXPERIMENT.md` §2 |
| [`docs/HYPERPARAMETER.md`](HYPERPARAMETER.md) | Reference background (stale DQN default) | Stale `learning_starts=50000` and omitted `n_steps`; superseded by `EXPERIMENT.md` §4 (`SB3 2.9.2` uses `learning_starts=100`, `n_steps=1`) |
| [`docs/THESIS_GUIDE_2025.md`](THESIS_GUIDE_2025.md) | Institutional formatting & structure guide | Supports Form 4 algorithm comparison (§1.4); Bab II `2.1`/`2.3`, Bab III/IV software-engineering layout, and Lampiran 5 APA/Harvard discrepancies require advisor confirmation |
| [`docs/DRAFT_REPORT_ORIGINAL.md`](DRAFT_REPORT_ORIGINAL.md) | Historical snapshot (preserved untouched) | Audited in `§2.1`; superseded on scope, methodology, and unverified bibliography |
| [`docs/AUTHOR_WRITING_STYLE.md`](AUTHOR_WRITING_STYLE.md) | Writing voice reference | Researcher writing conventions for final Indonesian thesis manuscript |

### Summary of reconciled discrepancies from `docs/DRAFT_REPORT_ORIGINAL.md`

1. **Methodological scope & A2C rationale:** `DRAFT_REPORT_ORIGINAL.md` treats A2C as an equal third algorithm and understates the conditions of `Huang et al. (2022)`; active design retains DQN and PPO across `E01`-`E08` and excludes A2C strictly for compute/factorial scope (§5.1).
2. **Bibliographic discrepancies resolved:** `DRAFT_REPORT_ORIGINAL.md` contained unverified/absent citations (`Sutton & Barto, 1998` Index-only excerpt, `van Hasselt et al., 2016`, `Creswell & Creswell, 2018` with `?utm_source=chatgpt.com`, `Russell & Norvig, 2010`, `van Rossum & Drake, 2009`, and `Raffin, 2020`), incorrect dates (`Henderson et al., 2019` -> `2018`; `Agarwal et al., 2022` -> `2021`; `Ghasemi` and `Sadikovikj` `(t.t.)` -> `2025`), outdated author order (`Towers et al., 2025` -> `Kwiatkowski et al., 2025`), malformed `Andrew Y. Ng...`, omitted JMLR venue on `Raffin et al. (2021)`, and unreferenced bibliography entries (`Becktepe 2026`, `Berta 2024`, `Andrychowicz 2018`, etc.). Active specs cite only verified corpus entries from [`docs/LITERATURE.md`](LITERATURE.md).

---

## 10. Researcher approval checklist (Phase 1 Exit Gate & Phase 2 Locks)

- [x] Phase 0 Exit Gate confirmed by Axel on 2026-11-30 (all 98 PDFs in `papers/` retained untouched pending any explicit pruning instruction; `main` pushed to `origin` for laptop clone/pull check).
- [x] Phase 1 Stage 1.1 problem statement and `DRAFT_REPORT_ORIGINAL.md` audit disposition approved by Axel on 2026-11-30 (§2).
- [x] Phase 1 Stage 1.2 Chapter II theoretical framework and unified notation approved by Axel on 2026-11-30 (§7).
- [x] Phase 1 Stage 1.3 comparative gap statement and bounded contribution approved by Axel on 2026-11-30 (§6).
- [x] Phase 1 Stage 1.4 aligned main question (`RQ0`), sub-questions (`RQ1`-`RQ4`), objectives (`RO1`-`RO4`, revised from `RO1`-`RO6` to 1-to-1 parity with `RQ1`-`RQ4` on 2026-12-01), two-sided hypotheses (`H1`-`H4`), scope/exclusions (A2C excluded), and Chapter I/II outlines approved by Axel (§§4, 5, 8).
- [x] Working thesis topic and title direction approved by Axel on 2026-11-30 (final institutional title remains open to advisor consultation before Bab I freeze).
- [x] Institutional `THESIS_GUIDE_2025.md` Bab II/III/IV adaptation and APA 7th plan approved by Axel on 2026-11-30 (formal advisor confirmation tracked prior to manuscript writing).
- [x] Phase 2 methodology specification (`2 x 2 x 2` variables/unit of analysis, Pilot P5 protocol, candidate `speed_headway_exp` equation/bounds/terminal clamp, Fixed/Optuna fairness & search spaces, evaluation metrics, simplified distribution-free contrast/bootstrap stats, failed-run policy in [`EXPERIMENT.md`](EXPERIMENT.md) §§1-10) approved by Axel (`2026-11-30` baseline; §8.1 simplified on `2026-12-01`).
- [x] Post-submission Pass 1 sign-off synced by Axel on `2026-12-06`: locked title `EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV` (`P1-01`), locked Chapter III heading `BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN` (`P1-04`), excluded formal `H1`-`H4` hypotheses (`P1-05`) and `IV`/`DV`/`CV` variable tables (`P1-06`), and retained the submitted UAS section/table structure while syncing final thesis content through Chapter V.
- [x] Post-submission Pass 2/3 revisions approved (`M2-01` to `M2-07`) and implemented across `src/`, `configs/`, `tests/`, `EXPERIMENT.md`, and `RESEARCH.md` on `2026-12-06` (`30 x 2`-seed HPO `[200, 201]`, `60%` warmup `15k`, DQN `gradient_steps = 1` & `train_freq in {1, 2, 4}`, PPO `ent_coef >= 1e-3`, `tau_R = 23.0`, disjoint `final_eval_seeds = {6000..6029}`, bootstrap `seed = 42`, and `T3-06` to `T3-08` fixes; `53/53` pytest passed; Pass 3 closed upon starting Pass 4 on `2026-12-07`).
- [!] Post-submission Pass 4 Part 1 pilot reassessment completed on `2026-12-07` (`P1`/`P3`/`P5` reusable, `P2` Fixed valid with `P1-13` checkpoint-parity note, `P4`/`P6`/summary CSVs outdated): mandatory `R4-01`/`R4-02` and optional `R4-03` (`100k` Fixed threshold probe) await Axel's sign-off at `docs/MILESTONES.md` `[!] Pass 4 rerun-plan approval gate` before `pilot_v2/` reruns and `DRAFT_REPORT` sync.
