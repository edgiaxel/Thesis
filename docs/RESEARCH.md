# Research Definition and Theoretical Foundation

**Status:** Working research definition; literature verification and researcher approval required.

## 1. Working research topic

An empirical investigation of Potential-Based Reward Shaping (PBRS) and its effects on DQN and PPO learning in a highway-driving reinforcement-learning environment, with a comparison between manually tuned fixed hyperparameters and Optuna-based hyperparameter optimization.

This is a working description, not necessarily the final thesis title.

## 2. Problem context

Reinforcement-learning agents learn behavior through interaction with an environment and feedback from a reward function. In autonomous/highway-driving simulations, the reward design influences the behavior encouraged during training. Reward shaping is one approach to modifying learning feedback while attempting to preserve the underlying task objective.

PBRS adds a potential-difference term to the original reward. The study investigates whether this shaping approach changes learning and evaluation outcomes for two different deep RL algorithms, DQN and PPO.

The study also distinguishes between performance under a manually tuned fixed configuration and performance after hyperparameter optimization. This matters because default library hyperparameters are not guaranteed to be suitable for every environment or algorithm application.

All statements about the research gap and the expected benefits of PBRS must be supported by the literature review. The study must not assume PBRS improves performance before testing.

## 3. Main research design

A \(2 \times 2 \times 2\) factorial design:

| Factor | Level 1 | Level 2 |
|---|---|---|
| Algorithm | DQN | PPO |
| Reward condition | Original environment reward | Original reward + PBRS |
| Hyperparameter strategy | Manually tuned fixed configuration | Optuna HPO |

Eight main conditions result after one highway environment variant is selected during pilot testing.

### Environment selection

Highway-v0 and Highway-fast-v0 are candidate environments for the pilot selection study. They have different environment configurations and may differ in task difficulty and behavior. The comparison is intended to determine which is suitable and computationally feasible for the main experiment. It is not automatically a controlled causal comparison of environment speed alone.

## 4. Working research questions

These are proposed formulations and require final alignment with the verified literature and college requirements.

**RQ1.** How does PBRS affect the learning performance and driving behavior of DQN and PPO in the selected highway-driving environment?

**RQ2.** How does hyperparameter optimization affect the performance of DQN and PPO compared with manually tuned fixed hyperparameter configurations?

**RQ3.** Does the effect of PBRS differ between fixed and Optuna-optimized hyperparameter configurations?

**RQ4.** Do the observed effects differ between DQN and PPO?

The final number and wording of research questions should be reduced or revised if the analysis plan cannot answer them credibly.

## 5. Working objectives

- Implement and verify DQN and PPO in the selected highway-driving environment.
- Implement and test a PBRS wrapper that adds a potential-based shaping term without replacing the original reward.
- Establish manually tuned fixed configurations for DQN and PPO through documented pilot experiments.
- Apply Optuna HPO independently to each algorithm × reward condition, subject to a frozen and feasible budget.
- Evaluate performance, safety, learning efficiency, stability, and training cost.
- Analyze main effects and interactions in the \(2 \times 2 \times 2\) design where supported by the data.

## 6. Working hypotheses

Directional hypotheses must be justified by prior evidence. Until the literature synthesis is complete, use these as neutral working hypotheses:

- **H1:** Reward condition is associated with differences in learning and evaluation outcomes.
- **H2:** Hyperparameter strategy is associated with differences in learning and evaluation outcomes.
- **H3:** The effect of reward condition depends on hyperparameter strategy.
- **H4:** The effects of reward condition and hyperparameter strategy may differ between DQN and PPO.

If the college requires directional hypotheses, formulate them only after reviewing evidence. Do not assert that PBRS must improve performance.

## 7. Scope

### Included
- DQN and PPO implemented through the selected Stable-Baselines3 version.
- Original reward and original reward plus PBRS.
- Manually tuned fixed hyperparameters and Optuna HPO.
- One selected highway environment variant in the main experiment.
- Pilot comparison of Highway-v0 and Highway-fast-v0.
- Multiple independent training seeds.
- Evaluation using original unshaped reward.
- Performance, safety, learning efficiency, stability, and computational cost.

### Excluded unless formally approved
- A2C as a main algorithm.
- Additional algorithms.
- Multiple environment variants as a fourth main factorial factor.
- Tuning PBRS potential parameters in the initial Optuna search.
- Claims about real-world autonomous vehicle deployment.
- Claims that Highway-fast-v0 is equivalent to Highway-v0.

## 8. Algorithm selection rationale

DQN and PPO represent different deep RL learning approaches and are the two selected algorithms for the study.

A2C is excluded because of scope and time constraints. Do not justify the exclusion by saying A2C is a special case of PPO without exact qualification. Huang et al. (2022) proved in Stable-Baselines3 that A2C produces identical models to PPO only when PPO is constrained to single-epoch full-batch updates without advantage normalization or value clipping (`n_epochs=1`, `batch_size = n_envs * n_steps`, `gae_lambda=1`, `clip_range_vf=None`, `lr=7e-4`, and `RMSprop` instead of `Adam`). Standard PPO uses multi-epoch minibatch clipped updates (`n_epochs=10`, Adam), which differ empirically from A2C. Therefore, the thesis retains DQN and standard PPO as its two primary algorithms and excludes A2C strictly for compute and experimental scope control (`2 x 2 x 2` factorial matrix).

## 9. Hyperparameter rationale

Stable-Baselines3 defaults are a starting/reference point, not proof of fair or optimal settings for the selected environment.

The fixed condition will use manually investigated configurations that are shown in pilot testing to train meaningfully and are then frozen. DQN and PPO may have different fixed configurations. Within each algorithm, the same fixed configuration must be used for Original and PBRS conditions.

Optuna will independently optimize each algorithm × reward condition if the compute budget permits. The optimization protocol must define search spaces, objective, trial/compute budget, training budget per trial, evaluation procedure, sampler, pruning, and final retraining.

The fixed-versus-HPO comparison is an empirical comparison of two configuration-selection procedures under declared budgets. It does not establish that either configuration is globally optimal.

## 10. PBRS theoretical definition

The intended shaping form is:

\[
R'(s,a,s') = R(s,a,s') + \gamma \Phi(s') - \Phi(s)
\]

where:
- \(R(s,a,s')\) is the original environment reward,
- \(\Phi(s)\) is a state potential function,
- \(\gamma\) is the discount factor used consistently with the learning problem,
- \(R'\) is the shaped training reward.

The original reward remains intact. PBRS adds the potential-difference term; it does not replace the environment reward.

A candidate potential mentioned during prior discussion is `speed_headway_exp`, intended to represent desirable driving states through speed alignment and forward headway/clearance. Its exact formula, state inputs, normalization, scale, bounds, and terminal behavior are **not yet approved**. Do not implement it as final until those details are verified against the environment and theory.

PBRS is not simply an extra arbitrary reward for speed or distance. The shaping term is the discounted difference between potential values of consecutive states. Its theoretical properties depend on the formulation and episodic/terminal handling. The implementation must be tested.

## 11. Evaluation concepts

The planned outcome groups are:

- **Performance:** original cumulative return and mean speed.
- **Safety:** collision-free success rate and collision rate.
- **Learning efficiency:** learning curves and timesteps to a predefined performance threshold.
- **Stability:** mean, standard deviation, median, IQR, and 95% confidence intervals across independent runs.
- **Computational cost:** training wall-clock time and throughput.

Final evaluation uses the original unshaped environment reward. Training reward, shaping term, and shaped reward must be logged separately.

## 12. Limitations to acknowledge

Potential limitations include:
- Results depend on the selected simulator configuration.
- Highway-v0 and Highway-fast-v0 have different task settings.
- Findings may not generalize to other simulators or real traffic.
- RL results vary across random seeds.
- Limited compute may constrain seed count, HPO trials, and training duration.
- Manual tuning and HPO have different search procedures and budgets.
- A finite HPO search cannot guarantee global optimality.
- PBRS conclusions depend on the selected potential and its implementation.
- Evaluation episodes are nested within trained models and are not substitutes for independent training seeds.

## 13. Document authority map and Phase 0 reconciliation summary

Per Stage 0.5 reconciliation, repository documents follow a strict authority hierarchy:

| Document | Role / Authority Level | Scope & Notes |
|---|---|---|
| [`AGENTS.md`](../AGENTS.md) | Governance (highest operational authority) | Mode separation, methodological change control, research integrity, documentation sync |
| [`docs/MILESTONES.md`](MILESTONES.md) | Operational tracker & decision register | Phase checklists, gate approvals, D01-D20 register, unresolved decisions |
| [`docs/CHANGELOG.md`](CHANGELOG.md) | Append-only handoff & execution log | Timestamped record of decisions, edits, runs, verification outputs |
| [`docs/RESEARCH.md`](RESEARCH.md) | Authoritative research design spec | RQs, hypotheses, scope, PBRS equation, authority rules |
| [`docs/EXPERIMENT.md`](EXPERIMENT.md) | Authoritative experimental protocol | E01-E08 factorial matrix, verified package/env specs, logging & evaluation protocol |
| [`docs/LITERATURE.md`](LITERATURE.md) | Authoritative bibliography & synthesis | Audited 103->98 corpus mapping, 97 paper records, §§3-5 thematic synthesis & candidate gap |
| [`docs/ALGORITHMS.md`](ALGORITHMS.md) | Reference background (non-authoritative for locks) | Algorithm equations and conceptual summaries; verified against `SB3 2.9.2` where used |
| [`docs/HIGHWAY_ENV.md`](HIGHWAY_ENV.md) | Reference background (stale minor defaults) | Stale `offscreen_rendering: None` and omitted `neighbour_vehicles_connected_lanes`; superseded by `EXPERIMENT.md` §2 |
| [`docs/HYPERPARAMETER.md`](HYPERPARAMETER.md) | Reference background (stale DQN default) | Stale `learning_starts=50000` and omitted `n_steps`; superseded by `EXPERIMENT.md` §4 (`SB3 2.9.2` uses `learning_starts=100`, `n_steps=1`) |
| [`docs/THESIS_GUIDE_2025.md`](THESIS_GUIDE_2025.md) | Institutional formatting & structure guide | Requires Indonesian prose, Arial 10 pt, italicized foreign technical terms, zero first-person pronouns; Bab III/IV software-engineering layout and Lampiran 5 APA/Harvard discrepancies require advisor confirmation |
| [`docs/DRAFT_REPORT_ORIGINAL.md`](DRAFT_REPORT_ORIGINAL.md) | Historical snapshot (preserved untouched) | Retained strictly as historical artifact; superseded on scope, methodology, and bibliography |
| [`docs/AUTHOR_WRITING_STYLE.md`](AUTHOR_WRITING_STYLE.md) | Writing voice reference | Researcher writing conventions for final thesis manuscript |

### Known discrepancies in `docs/DRAFT_REPORT_ORIGINAL.md` and institution alignment

1. **Methodological scope conflict:** `DRAFT_REPORT_ORIGINAL.md` includes A2C alongside DQN and PPO as an equal primary algorithm, whereas approved project scope excludes A2C (`§5`, `§8`).
2. **Bibliographic and citation errors in `DRAFT_REPORT_ORIGINAL.md`:** Contained misformatted author names (`Andrew Y. Ng...`, `Antonin, R. (2020)`), false missing dates `(t.t.)` for papers verified in `papers/` as 2025 (`Ghasemi, 2025`; `Sadikovikj, 2025`), wrong years (`Henderson et al., 2019` instead of `2018`; `Agarwal et al., 2022` instead of `2021`), outdated arXiv v1 author order (`Towers et al., 2025` instead of `Kwiatkowski et al., 2025`), omitted JMLR venue on `Raffin et al. (2021)`, a `?utm_source=chatgpt.com` query string on a reference URL, listed uncited works (`Becktepe 2026`, `Andrychowicz 2018`, `Berta 2024`, etc.), and cited `Creswell & Creswell (2018)` and `Russell & Norvig (2010)` despite both being absent from `papers/`.
3. **Institutional format reconciliation (`docs/THESIS_GUIDE_2025.md`):** STMIK LIKMI S1 Informatika thesis chapters specify Arial 10 pt Indonesian prose without first-person pronouns and provide software-engineering Bab III/IV chapter templates plus mixed Harvard/APA wording in Lampiran 5. Confirm Bab III/IV adaptation for empirical ML research and strict APA 7th formatting with the thesis advisor before drafting manuscript chapters.
4. **Candidate research gap:** See [`docs/LITERATURE.md` §5](LITERATURE.md#5-research-gap-argument-structure) for the evidence-backed candidate gap pending Exit Gate approval.

## 14. Researcher approval checklist

- [ ] Final title approved.
- [ ] Problem statement approved.
- [ ] Research gap supported by literature.
- [ ] Research questions approved.
- [ ] Objectives approved.
- [ ] Hypotheses approved.
- [ ] Scope and exclusions approved.
- [ ] PBRS candidate formulation approved.
- [ ] Final environment and protocol approved after pilot.
