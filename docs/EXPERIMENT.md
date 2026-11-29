# Experimental Methodology and Technical Specification

**Status:** Working protocol. Pilot-dependent values are intentionally unresolved.

## 1. Main experimental matrix

After selecting one environment during pilot testing, the main design contains eight conditions:

| ID | Algorithm | Reward condition | Hyperparameter strategy |
|---|---|---|---|
| E01 | DQN | Original | Fixed |
| E02 | DQN | PBRS | Fixed |
| E03 | DQN | Original | Optuna |
| E04 | DQN | PBRS | Optuna |
| E05 | PPO | Original | Fixed |
| E06 | PPO | PBRS | Fixed |
| E07 | PPO | Original | Optuna |
| E08 | PPO | PBRS | Optuna |

The environment variant is selected before the main experiment. It is not a fourth factorial factor in the current design. Experimental variables, outcomes, and controls align 1-to-1 with [`RESEARCH.md` §4.5](RESEARCH.md#45-alignment-matrix-across-questions-objectives-hypotheses-variables-and-analysis), and mathematical notation follows [`RESEARCH.md` §7.1](RESEARCH.md#71-unified-symbol-and-notation-table) (notably $\epsilon$ for DQN exploration versus $\varepsilon_{\text{clip}}$ for PPO clipping); all pilot-dependent parameters remain open pending Phase 2 design and pilot approval.

## 2. Environment candidates

Candidates:
- `highway-v0`
- `highway-fast-v0`

Do not rely on remembered/default configuration values. Verify the exact installed highway-env version and inspect the actual configuration used by the environment factory.

Record at minimum:
- Environment ID and package version.
- Simulation frequency and policy/control frequency.
- Number of lanes.
- Traffic vehicle count/density.
- Episode duration.
- Ego/vehicle spacing.
- Observation type, shape, features, and normalization.
- Action type and action mapping.
- Reward configuration and component weights.
- Termination and truncation conditions.
- Other configuration values that materially affect task behavior.

These environment variants have been reported in prior project discussion to differ in frequency, lane count, traffic count, duration, and spacing. Those values must be re-verified rather than copied as fact.

### Environment selection criteria

- Behavioral suitability for the highway-driving research question.
- Whether DQN and PPO can learn meaningful behavior.
- Safety/performance behavior and task difficulty.
- Wall-clock throughput under a common timestep budget.
- Estimated feasibility for the planned training, HPO, and evaluation budget.
- Reproducibility and clarity of configuration.

The comparison is a pilot suitability/feasibility assessment. Because the variants may change task semantics, do not interpret it as a pure speed-only comparison or claim their results are directly interchangeable.

### Verified Phase 0 environment and software inventory

Inspected directly in the repository `.venv` (`Python 3.12.16`, `cuda_available=True`):

| Package | Verified Version | Verification Source |
|---|---|---|
| `gymnasium` | `1.4.0` | `.venv` runtime & metadata |
| `highway-env` | `1.12.1` | `.venv` runtime (`Edouard Leurent`) |
| `stable-baselines3` | `2.9.2` | `.venv` runtime (`Antonin Raffin`) |
| `optuna` | `5.1.0` | `.venv` runtime (`Takuya Akiba`) |
| `torch` | `2.15.0+cu132` | `.venv` runtime |
| `numpy` | `2.5.4` | `.venv` runtime |
| `pandas` | `3.1.1` | `.venv` runtime |
| `scipy` | `1.18.1` | `.venv` runtime |

Direct source inspection of installed `highway-env 1.12.1` (`HighwayEnv.default_config()` and `HighwayEnvFast.default_config()`) verified identical observation and action spaces across both candidates: `Kinematics` `Box(-inf, inf, (5, 5), float32)` and `DiscreteMetaAction` `Discrete(5)` with `policy_frequency=1`, `reward_speed_range=[20, 30]`, `collision_reward=-1`, `right_lane_reward=0.1`, `high_speed_reward=0.4`, `lane_change_reward=0`, `normalize_reward=True`, `offroad_terminal=False`, `offscreen_rendering=True`, and `neighbour_vehicles_connected_lanes=False`. `HighwayEnvFast` differs from `HighwayEnv` in exactly five parameters: `simulation_frequency` (`5` vs `15`), `lanes_count` (`3` vs `4`), `vehicles_count` (`20` vs `50`), `duration` (`30` vs `40`), and `ego_spacing` (`1.5` vs `2`). Code inspection also confirmed:

1. `HighwayEnv._rewards()` computes `forward_speed = speed * cos(heading)` scaled clipped onto `[20, 30] -> [0, 1]`; `HighwayEnv._reward()` sums `collision_reward`, `right_lane_reward`, and `high_speed_reward` (note `lane_change_reward` is not summed in `HighwayEnv._rewards()`), scales from `[-1, 0.5]` to `[0, 1]` under `normalize_reward=True`, and multiplies by `on_road_reward`.
2. `_is_terminated()` triggers on `vehicle.crashed or (offroad_terminal and not on_road)`, whereas `_is_truncated()` triggers at `time >= duration`.
3. **Reference conflict vs `docs/HIGHWAY_ENV.md`:** Installed `highway-env 1.12.1` defaults to `offscreen_rendering: True` (rather than `None` in `docs/HIGHWAY_ENV.md`) and includes `neighbour_vehicles_connected_lanes: False`. Keep `highway-v0` vs `highway-fast-v0` selection OPEN pending the Phase 1 pilot.

## 3. Original reward and PBRS

Original condition:
\[
R_{\mathrm{train}} = R_{\mathrm{env}}
\]

PBRS condition:
\[
R_{\mathrm{train}} = R_{\mathrm{env}} + F(s,s')
\]
where:
\[
F(s,s') = \gamma \Phi(s') - \Phi(s)
\]

The original environment reward must remain unchanged and separately logged.

### Candidate potential: `speed_headway_exp`

A candidate previously discussed combines:
- Speed alignment: how closely ego speed matches a desired speed range.
- Forward headway/clearance: how much clearance exists from the vehicle ahead in the ego vehicle's lane.

A previously recalled expression was described verbally as an exponential speed/headway function, but its exact equation and parameters are not established in this project specification. Do not reconstruct or guess the equation from the verbal description.

Before implementation, specify:
- Exact mathematical equation for \(\Phi(s)\).
- Definition and units of each input.
- How desired speed is selected.
- How forward vehicle/headway is identified.
- Behavior when there is no vehicle ahead.
- Normalization and scale.
- Bounds and numerical stability.
- Whether the potential uses only information available in the agent's observation/state.
- Discount factor used in the shaping term.
- Terminal and truncation handling.
- Why the potential is appropriate for the task and supported by literature.

PBRS is not an arbitrary additional speed/headway reward. It adds a discounted potential difference between consecutive states. Its theoretical policy-invariance properties depend on satisfying the formulation's assumptions, including appropriate episodic/terminal treatment.

Specifically, Grześ (2017) proves that in episodic finite-horizon MDPs, allowing nonzero potential values at absorbing or crash terminal states breaks policy invariance across variable episode lengths unless $\Phi(s_{\text{terminal}}) = 0$. Therefore, the Phase 2 PBRS wrapper must force $\Phi(s_{\text{terminal}}) = 0$ on true termination (`terminated=True`, e.g., crash or off-road end) while distinguishing time-limit truncation (`truncated=True`) per Gymnasium semantics (Kwiatkowski et al., 2025). In addition, Wiewiora (2003) and Müller and Kudenko (2025) show that PBRS interacts with initial $Q$-values and base step rewards under DQN bootstrapping; consequently, potential scale, bias alignment, and discount factor consistency must be verified cleanly without claiming `speed_headway_exp` as approved before researcher sign-off.

### Wrapper requirements

- Wrap the environment rather than modifying the underlying reward implementation.
- Preserve observations and actions.
- Preserve environment dynamics and termination behavior.
- Compute potential from approved state information.
- Calculate the shaping term once per transition.
- Keep original reward, shaping term, and shaped reward separately observable/logged.
- Handle terminal and truncated transitions according to the approved formulation.
- Use the correct discount factor consistently.
- Add unit tests for known transitions and boundary cases.
- Verify Original mode is exactly the unshaped reward path.

## 4. Algorithms

Use the exact Stable-Baselines3 version recorded in the dependency specification.

### DQN
Record and freeze:
- Learning rate.
- Replay buffer size.
- Learning starts.
- Batch size.
- Discount factor.
- Target network update interval.
- Train frequency and gradient steps.
- Exploration schedule and epsilon values.
- Network architecture.
- Any other non-default settings.

### PPO
Record and freeze:
- Learning rate.
- Number of steps per rollout.
- Batch size.
- Epoch count.
- Discount factor.
- GAE lambda.
- Policy clip range.
- Entropy coefficient.
- Value-function coefficient.
- Gradient norm clipping.
- Network architecture.
- Any other non-default settings.

Do not copy values from old experiments without verifying the exact code/configuration and context. The previously discussed architectures and learning rates are historical clues, not approved final settings.

### Verified Stable-Baselines3 `2.9.2` defaults and `docs/HYPERPARAMETER.md` reconciliation

Inspected directly against installed `stable-baselines3 2.9.2` `DQN.__init__` and `PPO.__init__`:

| Parameter | SB3 `2.9.2` DQN Default | SB3 `2.9.2` PPO Default | Conflict / Note vs `docs/HYPERPARAMETER.md` |
|---|---|---|---|
| `learning_rate` | `0.0001` (`1e-4`) | `0.0003` (`3e-4`) | Matches `docs/HYPERPARAMETER.md`; HighwayEnv tutorial quickstart (`lr=5e-4`, `gamma=0.8`) is historical context only |
| `buffer_size` / `n_steps` (rollout) | `1000000` (`buffer_size`) | `2048` (`n_steps`) | Matches `docs/HYPERPARAMETER.md` |
| `learning_starts` (DQN) | `100` | N/A | **CONFLICT:** `docs/HYPERPARAMETER.md` recorded `50000`; actual SB3 `2.9.2` defaults to `100` |
| `n_steps` (DQN n-step return) | `1` | N/A | **CONFLICT / NEW:** Present in SB3 `2.9.2` `DQN.__init__`; omitted in `docs/HYPERPARAMETER.md` |
| `batch_size` | `32` | `64` | Matches |
| `gamma` | `0.99` | `0.99` | Matches |
| `tau` / `gae_lambda` | `tau=1.0` | `gae_lambda=0.95` | Matches |
| `train_freq` / `n_epochs` | `train_freq=4` | `n_epochs=10` | Matches |
| `gradient_steps` / `clip_range` | `gradient_steps=1` | `clip_range=0.2` | Matches |
| `target_update_interval` / `ent_coef` | `10000` | `0.0` | Matches |
| `exploration_*` / `vf_coef` | `frac=0.1, init=1.0, final=0.05` | `vf_coef=0.5` | Matches |
| `max_grad_norm` / `normalize_advantage` | `10` / N/A | `0.5` / `True` | Matches |

Exact fixed baseline settings, Optuna search spaces, trial budgets, and tuning vs testing seed partitions remain open pending researcher sign-off after the Phase 1 pilot.

## 5. Hyperparameter conditions

### Fixed
- SB3 defaults are inspected and used as a reference/start point.
- Manual tuning is conducted during pilot.
- The selected fixed configuration is justified by documented pilot evidence.
- DQN and PPO may have different configurations.
- Within an algorithm, the same fixed configuration is used for Original and PBRS conditions.
- Freeze the fixed configurations before main experiments.

This is not a claim that the selected settings are globally optimal.

### Optuna
The planned strategy is independent optimization for each algorithm × reward condition:
- DQN + Original
- DQN + PBRS
- PPO + Original
- PPO + PBRS

The following remain open:
- Search space per algorithm.
- Sampler.
- Objective.
- Safety treatment.
- Trial budget or total compute budget.
- Training timesteps per trial.
- Evaluation episodes/seeds per trial.
- Pruning method and warm-up.
- Final retraining protocol.

Recommended fairness controls:
- Same HPO budget for Original and PBRS within a given algorithm.
- Same per-trial training budget and evaluation procedure within comparable conditions.
- Algorithm-specific search spaces are acceptable when justified.
- Do not optimize the PBRS shaping parameters in the initial study.
- Do not select HPO trials using shaped return if the purpose is to compare actual task performance. Prefer a predeclared objective based on unshaped evaluation outcomes, with safety handled explicitly.
- Use independent seeds for final retraining; avoid reporting the best noisy trial as the final model result.

Optuna concepts:
- A **study** organizes an optimization task.
- A **trial** is one proposed hyperparameter configuration and its evaluation.
- The **search space** defines possible parameter values.
- The **objective** returns the metric to optimize.
- A **sampler** proposes configurations.
- A **pruner** may stop clearly unpromising trials based on intermediate results.

Axel must understand and approve the objective and budget before the HPO protocol is frozen.

## 6. Seeds, training budget, and checkpoints

Initial planning:
- Independent training seeds: five as an initial target; final count open.
- Training budget: 200,000 timesteps was previously considered; final budget open pending pilot.
- Pilot evaluation: approximately 10 episodes as an initial target.
- Main evaluation: 20–30 episodes per trained model if feasible.
- Checkpoint and evaluation intervals: fixed timestep intervals, exact interval pending throughput and pilot evidence.

Do not treat evaluation episodes as independent training seeds. Preserve each trained seed's results separately.

For each run, record:
- Experiment ID.
- Seed.
- Full resolved configuration.
- Environment ID/configuration/version.
- Algorithm and reward condition.
- Hyperparameter strategy and selected values.
- Training timesteps.
- Original reward, shaping term, and shaped reward where applicable.
- Evaluation results.
- Checkpoint paths.
- Start/end timestamps and wall-clock duration.
- Software/hardware metadata.
- Run status and any restart/failure reason.

Saving a model checkpoint does not necessarily guarantee exact training resumption. Verify SB3's saved state requirements, including replay-buffer state for DQN and optimizer/training state for both algorithms.

## 7. Evaluation protocol

Final evaluation must use the original, unshaped environment reward and consistent evaluation conditions.

Planned metrics:

### Performance
- Mean cumulative original reward per episode.
- Mean speed, with units and measurement window specified.

### Safety
- Collision-free success rate.
- Collision rate.

Define episode success and collision counting precisely. If an episode can terminate for reasons other than collision or time limit, specify how it is classified.

### Learning efficiency
- Learning curve based on fixed evaluation checkpoints.
- Timesteps to reach a predefined performance threshold.
- Threshold must be defined before main runs, using task requirements/literature/pilot evidence, not selected after viewing final results.

### Stability
Across independent training runs:
- Mean.
- Standard deviation.
- Median.
- Interquartile range.
- 95% confidence interval.

State whether intervals summarize across training seeds, evaluation episodes, or another unit. Avoid treating nested episode observations as independent model replications.

### Computational cost
- Training wall-clock time.
- Environment steps per second or another defined throughput measure.
- HPO compute/trial cost where relevant.

## 8. Statistical analysis

The factorial design is intended to investigate:
- Algorithm effect.
- Reward-condition effect.
- Hyperparameter-strategy effect.
- Reward × hyperparameter interaction.
- Other interactions where sample size and assumptions support analysis.

The exact statistical model/test, effect-size measure, confidence-interval method, and assumption checks remain open until the final run structure and sample size are established.

Do not promise statistical significance. Report estimates, uncertainty, sample counts, and limitations.

## 9. Run identifiers and directory convention

Main condition IDs are permanent:
- E01 DQN Original Fixed
- E02 DQN PBRS Fixed
- E03 DQN Original Optuna
- E04 DQN PBRS Optuna
- E05 PPO Original Fixed
- E06 PPO PBRS Fixed
- E07 PPO Original Optuna
- E08 PPO PBRS Optuna

Suggested structure:
```text
experiments/
├── pilot/
└── main/
    ├── E01_DQN_Original_Fixed/
    │   ├── seed_42/
    │   └── ...
    └── ...
```

Keep raw outputs, processed tables, figures, and thesis tables in the corresponding `results/` subdirectories. Every processed result must be traceable to raw run data.

## 10. Pilot-to-main freeze checklist

- [ ] Environment selected and exact config recorded.
- [ ] DQN and PPO smoke tests pass.
- [ ] Fixed configurations selected and frozen.
- [ ] PBRS equation and wrapper validated.
- [ ] Optuna objective/search space/budget frozen.
- [ ] Training budget frozen.
- [ ] Seed count and seed list frozen.
- [ ] Evaluation schedule and episode count frozen.
- [ ] Performance threshold frozen.
- [ ] Statistical analysis plan frozen.
- [ ] Run metadata and checkpoint behavior verified.
- [ ] Axel approves the main-experiment freeze.
