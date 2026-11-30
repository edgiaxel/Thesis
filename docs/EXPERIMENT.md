# Experimental Methodology and Technical Specification

**Status:** Phase 2 Stages 2.1 to 2.5 methodology, Pilot-to-Main freeze criteria, and Phase 3 Exit Gate (Stages 3.1 to 3.6) approved by Axel on 2026-11-30; empirical pilot-dependent locks (`highway-v0` vs `highway-fast-v0`, Fixed hyperparameters, Optuna budgets, seed count, timestep budget, performance thresholds, numeric `checkpoint_freq`, and statistical tier) remain open until Phase 4 Pilots P1 to P6 complete on the home PC.

---

## 1. Main factorial design (Stage 2.1)

After selecting one highway environment variant during Pilot P5 (`§2`), the main experiment implements a balanced $2 \times 2 \times 2$ full-factorial design yielding eight permanent condition IDs:

| ID | Algorithm (`A`) | Reward Condition (`R`) | Hyperparameter Strategy (`H`) | Primary Role in Study |
|---|---|---|---|---|
| `E01` | DQN | Original (`R_env`) | Fixed (manual pilot) | Off-policy unshaped baseline |
| `E02` | DQN | PBRS (`R_env + F`) | Fixed (identical HPs to `E01`) | DQN fixed-setting shaping test |
| `E03` | DQN | Original (`R_env`) | Optuna HPO (independent study) | Off-policy unshaped HPO reference |
| `E04` | DQN | PBRS (`R_env + F`) | Optuna HPO (matched budget to `E03`) | DQN HPO-adapted shaping test |
| `E05` | PPO | Original (`R_env`) | Fixed (manual pilot) | On-policy unshaped baseline |
| `E06` | PPO | PBRS (`R_env + F`) | Fixed (identical HPs to `E05`) | PPO fixed-setting shaping test |
| `E07` | PPO | Original (`R_env`) | Optuna HPO (independent study) | On-policy unshaped HPO reference |
| `E08` | PPO | PBRS (`R_env + F`) | Optuna HPO (matched budget to `E07`) | PPO HPO-adapted shaping test |

Experimental variables, primary outcomes, and alignment with research questions and hypotheses follow [`RESEARCH.md` §4.5](RESEARCH.md#45-alignment-matrix-across-questions-objectives-hypotheses-variables-and-analysis), and mathematical notation follows the Unified Symbol Table in [`RESEARCH.md` §7.1](RESEARCH.md#71-unified-symbol-and-notation-table) (separating DQN exploration $\epsilon$ from PPO clipping $\varepsilon_{\text{clip}}$).

### 1.1 Independent, dependent, and controlled variables

| Variable Category | Specification | Exact Operationalization |
|---|---|---|
| **Independent Variable 1 (`A`)** | RL Algorithm (`DQN` vs `PPO`) | `stable-baselines3 2.9.2` vanilla `DQN` (`MlpPolicy`) vs clipped `PPO` (`MlpPolicy`); `A2C` excluded per `RESEARCH.md` §5.1. |
| **Independent Variable 2 (`R`)** | Reward Condition (`Original` vs `PBRS`) | `Original`: raw unmodified `R_env`; `PBRS`: `R_train = R_env + gamma * Phi(s') - Phi(s)` via wrapper (`§3`). |
| **Independent Variable 3 (`H`)** | Hyperparameter Strategy (`Fixed` vs `Optuna`) | `Fixed`: manually configured during Pilot P2 (`E01==E02` within DQN, `E05==E06` within PPO); `Optuna`: independent HPO per cell (`E03, E04, E07, E08`). |
| **Dependent Variables (`DV`)** | Five outcome dimensions (`§7`) | Performance (`mean_return_raw`, `mean_speed_mps`), Safety (`collision_rate`, `success_rate`, `truncation_rate`), Efficiency (`eval_curve`, `T_thresh`), Stability (`SD`, `IQR`, `IQM`, bootstrap `95% CI`), Compute (`train_wall_clock_sec`, `steps/s`, `hpo_wall_clock_sec`). |
| **Controlled Variables (`CV`)** | Held constant across `E01`-`E08` | Single locked `highway-env 1.12.1` variant and config dict, `gymnasium 1.4.0`, `stable-baselines3 2.9.2`, identical neural observation `(5, 5)` and action `Discrete(5)` spaces, total environment training timesteps $T_{\text{train}}$, held-out test seed list $\mathcal{S}_{\text{test}}$, evaluation episode seeds $\mathcal{S}_{\text{eval}}$, and `deterministic=True` unshaped evaluation harness. |

### 1.2 Unit of analysis

The statistical unit of analysis is **one independently trained random seed** (initialized and trained from scratch with a distinct seed $s \in \mathcal{S}_{\text{test}}$). Evaluation episodes (`20`-`30` rollouts per checkpoint/final model) are nested technical measurements averaged per seed first ($\bar{y}_{c,s}$), never treated as independent replicates in statistical tests or sample sizes (Colas et al., 2018; Bouthillier et al., 2021; Patterson et al., 2024). Each trained seed's trajectory and raw episode outputs remain preserved individually.

### 1.3 Investigation of main and interaction effects

The `2 x 2 x 2` structure isolates four primary structural inquiries (`§8`):
1. **Main Effects (`A`, `R`, `H`):** Marginal shifts between `DQN` vs `PPO`, `Original` vs `PBRS`, and `Fixed` vs `Optuna`.
2. **Primary Interaction (`R x H`):** Within-algorithm difference-in-differences contrasts measuring whether PBRS gains or deficits change under Optuna tuning vs fixed manual configs (`(E04 - E03) - (E02 - E01)` for DQN; `(E08 - E07) - (E06 - E05)` for PPO).
3. **Algorithm Moderations (`A x R`, `A x H`):** Whether PBRS or HPO shifts differ in sign or magnitude between off-policy DQN and on-policy PPO.
4. **Three-Way Interaction (`A x R x H`):** Whether the `Reward x HPO` interaction itself differs across DQN and PPO.

### 1.4 Exclusion of environment variant as a fourth factorial factor

Expanding the design with both `highway-v0` and `highway-fast-v0` would double the matrix from `8` to `16` cells and double Optuna tuning campaigns from `4` to `8`, exceeding single-workstation compute feasibility (`§2.4`) within project timeline constraints. Worse, verified source inspection proves the two candidates differ simultaneously across five structural dynamics parameters (`simulation_frequency`, `lanes_count`, `vehicles_count`, `duration`, `ego_spacing`). Treating them as a fourth factor would confound computational throughput with traffic density, lane-change branching, and horizon length rather than isolating a clean environmental control (`EXPERIMENT.md` §2; `RESEARCH.md` §3). Pilot P5 therefore selects **one** environment variant permanently prior to Phase 5.

---

## 2. Environment selection protocol (Stage 2.3)

### 2.1 Verified runtime software and hardware inventory

Inspected directly inside the active repository `.venv` and verified in a clean Python `3.12.16` virtual environment built from [`requirements.txt`](../requirements.txt) (pinned in [`pyproject.toml`](../pyproject.toml) and [`requirements-lock.txt`](../requirements-lock.txt)):

| Component | PC Training Workstation (Primary Compute) | Laptop Host (Verification & Writing) | Inspection Evidence |
|---|---|---|---|
| Operating System & Kernel | `Ubuntu 26.04.1 LTS` (`Linux 7.0.0-44-generic x86_64`) | `Debian GNU/Linux 13 (trixie)` (`Linux 6.12.107+deb13-amd64 x86_64`) | `/etc/os-release`, `uname -a`, `platform.platform()` |
| Python | `3.12.16` | `3.12.16` | `.venv/bin/python` and clean venv test |
| CPU & System RAM | `AMD Ryzen 3 3100 4-Core Processor` (`8` logical threads), `31.26 GiB` RAM | `12th Gen Intel(R) Core(TM) i5-1235U` (`12` logical threads), `15 GiB` RAM | `/proc/cpuinfo`, `lscpu`, `free -h`, `psutil` |
| GPU & CUDA Stack | `NVIDIA GeForce RTX 3050` (`6144 MiB` VRAM, driver `595.99.02`), CUDA `13.2`, cuDNN `9.26.0.51` (`cuda_available=True`) | None (`NO_NVIDIA_GPU`, CPU-only, `cuda_available=False`) | `nvidia-smi`, `torch.cuda.is_available()` |
| Core RL & Env Libraries | `torch 2.15.0+cu132`, `stable-baselines3 2.9.2`, `gymnasium 1.4.0`, `highway-env 1.12.1`, `optuna 5.1.0` | Identical pinned versions via `requirements-lock.txt` | `.venv` and `requirements-lock.txt` |
| Data, Stats & Plotting | `numpy 2.5.4`, `pandas 3.1.1`, `scipy 1.18.1`, `matplotlib 3.11.2`, `tensorboard 2.21.0` | Identical pinned versions via `requirements-lock.txt` | `.venv` runtime (`seaborn`, `statsmodels`, `scikit-learn` not installed) |
| Config, Testing & Runtime Utils | `PyYAML 6.0.4`, `pytest 9.2.0`, `pygame-ce 2.5.8`, `tqdm 4.70.1`, `psutil 7.2.2` | Identical pinned versions via `requirements-lock.txt` | `.venv` and `requirements-lock.txt` |
| Verification Status | Stage 3.1 clean venv + Stage 3.3 (`12/12` pytest pass) | Stage 3.1 lock install (`pip check` clean) + Stages 3.3 to 3.6 (`38/38` pytest pass on 2026-11-30) | `tests/` execution logs |

### 2.2 Registration behavior and verified 29-key configuration comparison

Direct Gymnasium registry and source inspection (`highway_env 1.12.1`) confirms both `highway-v0` (`highway_env.envs.highway_env:HighwayEnv`) and `highway-fast-v0` (`highway_env.envs.highway_env:HighwayEnvFast`) register with `max_episode_steps=None` (meaning Gymnasium does not wrap them in `TimeLimit`; truncation is governed internally by `HighwayEnv._is_truncated()` when `time >= duration`). Both variants share **24** identical parameters and differ in exactly **5** parameters:

| Parameter Category | Config Key | `highway-v0` (`HighwayEnv`) | `highway-fast-v0` (`HighwayEnvFast`) | Source Note / Impact |
|---|---|---|---|---|
| **Dynamics & Tempo (Diff #1)** | `simulation_frequency` | `15` Hz | `5` Hz | Physics substeps per second (`3x` finer physics in `highway-v0`; identical `policy_frequency=1` Hz). |
| **Road Geometry (Diff #2)** | `lanes_count` | `4` | `3` | Changes available lane shifts, `y` normalization range (`[-16, 16]` vs `[-12, 12]`), and `right_lane_reward = lane / (L - 1)`. |
| **Traffic Density (Diff #3)** | `vehicles_count` | `50` | `20` | `2.5x` more surrounding IDM/MOBIL cars simulated in `highway-v0`; raises step compute and congestion. |
| **Episode Horizon (Diff #4)** | `duration` | `40` s (`40` steps max) | `30` s (`30` steps max) | Maximum unshaped normalized return (`~40.0` vs `~30.0`); prevents comparing raw episode return across variants. |
| **Initial Spacing (Diff #5)** | `ego_spacing` | `2` | `1.5` | Tighter initial longitudinal gap factor in `highway-fast-v0` changes early crash hazard. |
| **Shared Observation (24 identical keys)** | `observation` | `{'type': 'Kinematics'}` | `{'type': 'Kinematics'}` | Shape `(5, 5)` `float32`, `features=['presence','x','y','vx','vy']`, `normalize=True`, `clip=True`, `absolute=False`, `order='sorted'`, `see_behind=False`, `PERCEPTION_DISTANCE=200.0` m, `Vehicle.MAX_SPEED=40.0` m/s, `AbstractLane.DEFAULT_WIDTH=4` m. |
| **Shared Action Space** | `action` | `{'type': 'DiscreteMetaAction'}` | `{'type': 'DiscreteMetaAction'}` | `Discrete(5)`: `{0: 'LANE_LEFT', 1: 'IDLE', 2: 'LANE_RIGHT', 3: 'FASTER', 4: 'SLOWER'}`. |
| **Shared Reward Weights** | `collision_reward`, `right_lane_reward`, `high_speed_reward`, `lane_change_reward`, `reward_speed_range`, `normalize_reward` | `-1`, `0.1`, `0.4`, `0`, `[20, 30]`, `True` | `-1`, `0.1`, `0.4`, `0`, `[20, 30]`, `True` | `_rewards()` computes `forward_speed = speed * cos(heading)` clipped `[20,30]->[0,1]`, scales `[-1, 0.5]->[0,1]`, multiplies by `on_road_reward`; `lane_change_reward` is omitted in `HighwayEnv._rewards()`. |
| **Shared Termination & Rendering** | `offroad_terminal`, `offscreen_rendering`, `neighbour_vehicles_connected_lanes`, `vehicles_density`, `policy_frequency`, etc. | `False`, `True`, `False`, `1`, `1` | `False`, `True`, `False`, `1`, `1` | **Conflict vs `docs/HIGHWAY_ENV.md`:** `1.12.1` sets `offscreen_rendering=True` (not `None`) and adds `neighbour_vehicles_connected_lanes=False`. |

### 2.3 Pre-pilot wall-clock throughput benchmark and feasibility projection

Headless single-environment stepping benchmarks (`policy = IDLE (1)`, `seed = 42`, `.venv` Python `3.12.16` on local CPU/GPU host) quantified raw simulator cost before training overhead:

| Variant | Reset Time | 100-Step Timing (`seed=42`) | 40-Step Timing (`seed=42`) | Observed `features_range` (`y`) | Env-Only Steps/s | Projected Lower Bound: `1 x 200k` | Projected Lower Bound: `40 x 200k` |
|---|---|---|---|---|---:|---:|---:|
| `highway-v0` | `0.014 s` | `30.669 s` (`3.26 steps/s`, `term=4, trunc=0`) | `12.245 s` (`3.27 steps/s`, `term=2, trunc=0`) | `[-16, 16]` | `3.26` | `~17.04 h` | `~681.7 h` (~28.4 days) |
| `highway-fast-v0` | `0.007 s` | `2.660 s` (`37.59 steps/s`, `term=5, trunc=1`) | `1.064 s` (`37.58 steps/s`, `term=1, trunc=1`) | `[-12, 12]` | `37.59` | `~1.48 h` | `~59.1 h` (~2.46 days) |

*Interpretation and compute warning:* `highway-fast-v0` steps **`11.53x` faster** (`37.59 / 3.26`) than `highway-v0` purely in environment physics (`50` vs `20` IDM cars at `5` Hz vs `15` Hz). On single-env stepping without neural updates or evaluation pauses, `40` main runs (e.g., `8 cells x 5 seeds`) at `200,000` timesteps would exceed `681 h` on `highway-v0`, rendering `highway-v0` infeasible on a single workstation unless multi-process vectorization (`SubprocVecEnv`, e.g., `4-6x` over `8` cores) and/or a smaller timestep budget brings total runtime (pilot + HPO + `8` cells x $N$ seeds) cleanly within schedule constraints before `4 December 2026`. Note that full RL training time (`steps/s` including DQN replay / PPO GAE updates and eval rollouts) will be lower or higher depending on vectorized PPO batch collection vs single-env DQN replay overhead and must be measured directly in Pilot P5.

### 2.4 Pilot P5 environment comparison and selection protocol

Pilot Stage 4.5 (executed after Phase 3 software validation) will compare `highway-v0` and `highway-fast-v0` side by side before Phase 5 freeze:

1. **Controlled comparison runs:** Train reference `DQN` and `PPO` policies under unshaped Original reward across identical short pilot budgets (e.g., `25,000-50,000` timesteps across 2-3 pilot seeds, plus vectorized throughput tests where applicable) on both `highway-v0` and `highway-fast-v0`.
2. **Recorded evidence:** Full effective training throughput (`steps/s`, wall-clock duration, GPU/CPU load), unshaped learning trajectory slope, collision rate, average speed (`m/s`), lane-change frequency, and projected total wall-clock hours for `(HPO budget + 8 cells x N_seeds x T_train)`.
3. **Selection criteria (applied sequentially):**
   - *Task validity:* Both DQN and PPO must exhibit measurable learning progress (decreasing collision rate and/or increasing survival/speed over random baseline) without trivial collapse or premature timeout ceilings.
   - *Behavioral richness:* Episodes must involve genuine speed regulation and overtaking interactions rather than unconstrained open-road cruising.
   - *Schedule feasibility:* Projected total runtime for Phase 4 pilots, 4 Optuna HPO studies, and all `E01`-`E08` replicates must complete comfortably inside hardware and deadline constraints.
4. **Generalization boundary & documentation:** Selecting `highway-fast-v0` (or `highway-v0`) locks the study exclusively to that variant's traffic geometry, duration (`30 s` vs `40 s`), and simulation frequency (`5 Hz` vs `15 Hz`). Cross-variant numerical equivalence is explicitly disclaimed (`RESEARCH.md` §5.3). Selection stays **OPEN** until Pilot P5 completes and Axel approves.

---

## 3. Original reward and PBRS methodological specification (Stage 2.4)

### 3.1 Original reward vs canonical PBRS formulation

Original training mode passes the unmodified environment scalar reward directly to the agent (`R_train = R_env`). PBRS training mode wraps the environment via a Gymnasium `RewardWrapper` applying Ng et al. (1999):

$$R_{\mathrm{train}}(s_t, a_t, s_{t+1}) = R_{\mathrm{env}}(s_t, a_t, s_{t+1}) + F(s_t, s_{t+1}), \qquad F(s_t, s_{t+1}) = \gamma_{\mathrm{shaping}} \Phi(s_{t+1}) - \Phi(s_t)$$

Consistent with `MILESTONES.md` D09 and `RESEARCH.md` §10, PBRS leaves `HighwayEnv._rewards()` and `HighwayEnv._reward()` untouched.

### 3.2 Candidate potential specification: `speed_headway_exp` (Proposed Candidate)

Prior project discussions named `speed_headway_exp` verbally without preserving an algebraic definition (`§3` above warns against fabricating or guessing an unrecorded historical formula). The equation below is therefore specified explicitly as a **principled candidate formulation** derived from `highway-env 1.12.1` kinematics and verified PBRS literature (`Ng et al., 1999`; `Grześ, 2017`; `Müller & Kudenko, 2025`; `Choi & Kim, 2025`), submitted for Axel's approval and Pilot P3 verification rather than claimed as a recovered historical equation.

Given the `(5, 5)` normalized ego-centric observation matrix $o \in \mathbb{R}^{5 \times 5}$ (from either `highway-v0` with $L=4$ or `highway-fast-v0` with $L=3$), define the bounded static potential:

$$\Phi(o) = \alpha \left[ w_v\,\phi_{\text{speed}}(o) + w_h\,\phi_{\text{headway}}(o) \right] + b$$

with candidate defaults awaiting Pilot P3 scale calibration and Axel's sign-off: $w_v = 0.5$, $w_h = 0.5$, scale $\alpha = 0.5$, bias $b = 0.0$ (`b` candidate adjustable only prior to Phase 5 freeze if Pilot P3 diagnoses $Q_{\text{init}}$ vs step-reward conflict per Müller & Kudenko, 2025).

1. **Exact observation extraction (`Kinematics` `features=['presence','x','y','vx','vy']`, `normalize=True, clip=True, absolute=False`):**
   - Verified `highway-env 1.12.1` `features_range` values (`§2.2`–`§2.3`) invert linear scaling `lmap(..., [-1, 1])`:
     - Row `0` (ego): `vx_ego = 80.0 * o[0, 3]` (m/s), `vy_ego = 80.0 * o[0, 4]` (m/s), yielding scalar forward/speed $v_{\text{ego}}(o) = \operatorname{clip}\!\left(\sqrt{v_{x,\text{ego}}^2 + v_{y,\text{ego}}^2},\, 0.0,\, 40.0\right)$ m/s (capped at `Vehicle.MAX_SPEED = 40.0`). Note: checking row 0 `o[0, 3]` vs `info["speed"]` in Phase 3 smoke tests guarantees zero sign/heading mismatch.
     - Rows $i \in \{1, 2, 3, 4\}$ (up to 4 nearest vehicles with `see_behind=False`): relative longitudinal gap $\Delta x_i = 200.0 \cdot o[i, 1]$ m (`x` range `[-200, 200]`) and relative lateral offset $\Delta y_i = (4 L) \cdot o[i, 2]$ m (`y` range `[-4L, 4L]` since `AbstractLane.DEFAULT_WIDTH = 4` m).
2. **Speed-alignment component $\phi_{\text{speed}}(o) \in (0, 1]$:**
   $$\phi_{\text{speed}}(o) = \exp\!\left( -\frac{\left(v_{\text{ego}}(o) - v^*\right)^2}{2 \sigma_v^2} \right)$$
   with target $v^* = 30.0$ m/s (upper limit of `reward_speed_range = [20, 30]` m/s in `highway-env`) and spread $\sigma_v = 5.0$ m/s. Evaluates smoothly to `1.000` at $30$ m/s, `0.6065` at $25$ m/s (initial reset speed), `0.1353` at $20$ m/s, and diminishes toward $0$ at low speeds or extreme overspeeds above $35$ m/s (`Vehicle.MAX_SPEED = 40.0` yields `0.1353`), aligning directly with `high_speed_reward` while discouraging stalled cruising.
3. **Forward-headway clearance component $\phi_{\text{headway}}(o) \in [0, 1]$:**
   - Identify candidate lead vehicles currently in the ego vehicle's lane ahead of the ego:
     $$\mathcal{I}_{\text{front}}(o) = \left\{ i \in \{1,2,3,4\} : o[i,0] > 0.5 \;\land\; \Delta x_i > 0 \;\land\; |\Delta y_i| < \frac{W_{\text{lane}}}{2} = 2.0\text{ m} \right\}$$
   - Compute minimum forward distance $d_{\text{front}}(o)$ if $\mathcal{I}_{\text{front}} \neq \emptyset$: $d_{\text{front}}(o) = \min_{i \in \mathcal{I}_{\text{front}}} \Delta x_i$. Define:
     $$\phi_{\text{headway}}(o) = \begin{cases} 1 - \exp\!\left(-\dfrac{\max(d_{\text{front}}(o), 0)}{d_0}\right), & \mathcal{I}_{\text{front}}(o) \neq \emptyset, \\[6pt] 1.0, & \mathcal{I}_{\text{front}}(o) = \emptyset \end{cases}$$
   - Candidate length scale $d_0 = 30.0$ m reflects an informative `1.0-1.5 s` longitudinal time headway at `20-30 m/s` (matching human IDM reference $T = 1.5$ s at `20 m/s` in Liu, 2026): clearance drops smoothly from `0.9502` at `90 m`, `0.6321` at `30 m`, `0.2835` at `10 m`, to `0.0` at contact (`0 m`). When no same-lane vehicle ahead lies within `PERCEPTION_DISTANCE = 200 m`, `1 - exp(-200/30) = 0.9987` joins nearly continuously to the clear-lane cap `1.0`, eliminating sharp jump discontinuities at perception range limits (Petryshyn et al., 2024).

### 3.3 Markov-sufficiency analysis, bounds, discounting, and terminal semantics

- **Markov sufficiency over `o` vs hidden simulator state:** Defining $\Phi$ strictly as a pure deterministic function of the agent's current observation matrix $o_t$ ensures that every transition `(o_t, a_t, o_{t+1})` evaluated by PBRS uses the exact state space seen by DQN and PPO networks, preserving policy-representation alignment without peeking at occluded vehicles. One explicit approximation exists: because `KinematicObservation` returns only the `vehicles_count - 1 = 4` spatially closest non-occluded vehicles (`see_behind=False`), four nearby adjacent-lane cars can occasionally displace a distant ahead same-lane vehicle (`<200 m`) from the 5-row array, flipping `d_front` to clear-lane (`1.0`). Under `PERCEPTION_DISTANCE = 200 m` and `d_0 = 30 m`, an ahead vehicle displaced beyond four closer neighbors is typically far enough that `1 - exp(-d/30)` approaches `1.0`, limiting boundary discrepancy; Pilot P3 will inspect `d_front` discontinuities empirically alongside raw `o_t` vs road state sanity checks.
- **Numerical bounds & stability:** Since $\phi_{\text{speed}} \in (0, 1]$ and $\phi_{\text{headway}} \in [0, 1]$, for $b=0$ we obtain strict analytical bounds $\Phi(o) \in [0, \alpha]$ (`[0, 0.5]` at $\alpha=0.5$). Every non-terminal transition shaping value obeys $F(o_t, o_{t+1}) = \gamma \Phi(o_{t+1}) - \Phi(o_t) \in [-\alpha, \gamma \alpha]$ (`[-0.5, +0.495]` at $\gamma=0.99$), remaining safely finite without division-by-zero risks and comparable in magnitude to `R_env` $\in [0, 1]$ per step. Note that Pilot P3 must test scale factor $\alpha$ and optional offset $b$ against initial untrained DQN predictions $Q_{\text{init}}$ and `R_env` mean step reward (~`0.5-0.8` during safe driving) per Müller and Kudenko (2025) to ensure shaping does not invert step preferences (`0.5` vs `1.0`) unintentionally.
- **Discount factor consistency:** Shaping discount factor $\gamma_{\text{shaping}}$ must equal the agent's MDP discount factor $\gamma$ identically across **both Fixed runs and every Optuna trial** (`Ng et al., 1999`). Whenever an Optuna trial samples $\gamma$, the PBRS wrapper receives `gamma_shaping = trial_gamma` before training starts.
- **Episodic terminal and truncation handling (exact branch specification):**
  Following Grześ (2017) and Gymnasium step semantics (Kwiatkowski et al., 2025):
  1. On `obs_t = env.reset()`: initialize `phi_prev = Phi(obs_t)`.
  2. On `obs_next, r_env, terminated, truncated, info = env.step(action)`:
     - If **`terminated` is `True`** (collision `vehicle.crashed` or `offroad_terminal` crash/exit): set **`phi_next = 0.0`**, yielding $F_t = \gamma_{\text{shaping}}(0.0) - \Phi_{\text{prev}} = -\Phi_{\text{prev}} \le 0$. This enforces $\Phi(s_{\text{terminal}}) = 0$ strictly across variable crash lengths (Grześ, 2017) while avoiding contradictory positive shaping rewards on terminal crashes.
     - If **`terminated` is `False` and `truncated` is `True`** (time limit `time >= duration`, episode artificially halted rather than terminal failure): compute **`phi_next = Phi(obs_next)`** normally (`$F_t = \gamma \Phi(o_{t+1}) - \Phi(o_t)$`), preserving continuity with SB3's end-of-horizon value bootstrapping (`TimeLimit` handling in `Kwiatkowski et al., 2025`).
     - Update `phi_prev = phi_next` (resetting at next `env.reset()`).

### 3.4 Wrapper requirements and separated logging contract

A dedicated Gymnasium `RewardWrapper` (configured with `enabled: bool` for Original vs PBRS) must satisfy:
- Zero modification to underlying `HighwayEnv` dynamics, observations, action space, termination logic, or `R_env`.
- Exact single calculation of `f_shaping` per step (`no` double evaluation inside vectorized callbacks).
- Separate per-step instrumentation populated in `info["pbrs"] = {"enabled": ..., "r_env": ..., "phi_prev": ..., "phi_next": ..., "f_shaping": ..., "r_train": ..., "gamma_shaping": ..., "terminated": ..., "truncated": ..., "d_front_m": ..., "v_ego_mps": ...}` plus cumulative episode totals (`ep_r_env`, `ep_f_shaping`, `ep_r_train`) exported cleanly on episode completion.
- Automated Phase 3 unit tests covering: (a) `enabled=False` yields `r_train == r_env` and `f_shaping == 0.0` identically; (b) algebraic equality $F = \gamma \Phi(s') - \Phi(s)$ on synthetic `(5, 5)` matrices; (c) discounted telescoping sum identity $\sum_{t=0}^{T-1}\gamma^t F_t = -\Phi(s_0)$ on `terminated=True` vs $\gamma^T\Phi(s_T)-\Phi(s_0)$ on `truncated=True`; (d) clear-lane fallback when `presence == 0` or neighbors are in adjacent lanes $|\Delta y| \ge 2.0$ m; (e) finite bounded values across all extreme normalized inputs `[-1, 1]`.

---

## 4. Algorithms and verified SB3 `2.9.2` defaults (Stage 2.2 baseline reference)

All experiments run inside `stable-baselines3 2.9.2` (`DQN` vanilla off-policy value learning with Huber/`F.smooth_l1_loss` and `PPO` clipped surrogate with GAE($\lambda$) and `normalize_advantage=True`; exact mathematical details in `RESEARCH.md` §§7.5–7.6). Following Stage 0.5 source inspection against `docs/HYPERPARAMETER.md`:

| Parameter | `SB3 2.9.2` DQN Default | `SB3 2.9.2` PPO Default | Notes vs `docs/HYPERPARAMETER.md` & Pilot Role |
|---|---|---|---|
| `learning_rate` | `0.0001` (`1e-4`) | `0.0003` (`3e-4`) | Matches doc; HighwayEnv tutorial quickstart (`lr=5e-4, gamma=0.8`) is historical clue only |
| `buffer_size` / `n_steps` (rollout) | `1000000` (`buffer_size`) | `2048` (`n_steps`) | Matches doc; `buffer_size` & rollout fit horizon checked in Pilot P1/P2 |
| `learning_starts` (DQN) | `100` | N/A | **Conflict resolved:** `docs/HYPERPARAMETER.md` listed `50000`; `SB3 2.9.2` actually uses `100` |
| `n_steps` (DQN n-step return) | `1` | N/A | **New in `2.9.2`:** present in `DQN.__init__`; omitted in `docs/HYPERPARAMETER.md` |
| `batch_size` | `32` | `64` | Matches doc |
| `gamma` | `0.99` | `0.99` | Matches doc |
| `tau` / `gae_lambda` | `tau=1.0` | `gae_lambda=0.95` | Matches doc |
| `train_freq` / `n_epochs` | `train_freq=4` | `n_epochs=10` | Matches doc |
| `gradient_steps` / `clip_range` | `gradient_steps=1` | `clip_range=0.2` | Matches doc |
| `target_update_interval` / `ent_coef` | `10000` | `0.0` | Matches doc |
| `exploration_*` / `vf_coef` | `frac=0.1, init=1.0, final=0.05` | `vf_coef=0.5` | Matches doc |
| `max_grad_norm` / `normalize_advantage` | `10` / N/A | `0.5` / `True` | Matches doc |
| `policy_kwargs` (`net_arch`) | `None` (`[64, 64]`) | `None` (`pi=[64, 64], vf=[64, 64]`) | ReLU/Tanh SB3 defaults; subject to Pilot P2 / Optuna search |

**Role of SB3 defaults:** SB3 `2.9.2` default configurations serve strictly as **Pilot P1 reference baselines** (sanity-checking training updates, gradient stability, and initial learning rates). They are **not** assumed optimal or fair final Fixed configurations without Pilot P2 verification (`Henderson et al., 2018`; `Eimer et al., 2023`; `MILESTONES.md` D03-D04).

---

## 5. Fairness and hyperparameter strategy protocol (Stage 2.2)

### 5.1 Manual fixed configuration protocol (Pilot P2)

Within each algorithm family (`DQN` and `PPO`), the Fixed condition represents a repeatable, pilot-justified manual configuration rather than blindly accepting arbitrary library defaults (`Henderson et al., 2018`; `MILESTONES.md` D03):

1. **Pilot P1 Reference Run:** Execute short baseline runs with `SB3 2.9.2` defaults on the Original reward condition (`E01`-style / `E05`-style diagnostics) using pilot seeds (`100`-`102`) to confirm training updates and observe baseline failure modes (for example, `learning_starts=100` causing premature greedy exploitation in DQN, or oversized rollout batches slowing PPO adaptation).
2. **Targeted Manual Adjustment (Pilot P2):** Adjust one justified parameter group at a time on the Original reward condition (`R_env`) using pilot seeds only, recording every tried setting, rationale, seed average, and training duration. Stop adjustment once both DQN and PPO achieve stable non-trivial highway driving progress (exceeding random policy baselines without degenerate crash saturation) under clean pilot throughput.
3. **Strict Within-Algorithm Parity Freeze:** Once approved by Axel, freeze `Fixed_DQN` (`E01 == E02`) and `Fixed_PPO` (`E05 == E06`) before Phase 5 runs start. Within each algorithm, Original and PBRS conditions must share identical network architecture, learning rate, batch size, buffer/rollout settings, discount factor $\gamma$ (with `gamma_shaping == gamma` in `E02` and `E06`), and exploration/clipping hyperparameters.

### 5.2 Independent Optuna HPO protocol (`E03`, `E04`, `E07`, `E08`)

Optuna (Akiba et al., 2019) independently optimizes four separate `Study` instances corresponding to `E03` (`DQN + Original`), `E04` (`DQN + PBRS`), `E07` (`PPO + Original`), and `E08` (`PPO + PBRS`):

1. **Equalized Compute and Trial Budgets:** Within each algorithm, the trial count `N_trials`, per-trial training timesteps `T_trial`, validation episode count `K_val`, and pruning schedule must be identical across Original and PBRS (`Budget(E03) == Budget(E04)` and `Budget(E07) == Budget(E08)`). Exact numerical trial counts (`N_trials`, e.g., `20`-`40` candidate range) and `T_trial` are calibrated after Pilot P4 wall-clock measurement.
2. **Candidate Algorithm-Specific Search Spaces (Open pending Pilot P4 & Axel approval):**
   Informed by RL HPO sensitivity findings (Ito et al., 2026; Becktepe et al., 2026; Andrychowicz et al., 2021; Jaeger et al., 2025; Ghasemi, 2025), candidate bounds avoid degenerate invalid combinations:
   - **DQN (`E03`, `E04`):** `learning_rate` (log-uniform `[5e-5, 1e-3]`), `gamma` (`[0.90, 0.995]`, discrete/float grid), `buffer_size` (`{50_000, 100_000, 200_000}` constrained by memory/timesteps), `learning_starts` (`{1_000, 5_000, 10_000}`), `batch_size` (`{32, 64, 128, 256}`), `train_freq` (`{1, 4, 8}`), `target_update_interval` (`{500, 1_000, 5_000, 10_000}`), `exploration_fraction` (`[0.10, 0.50]`), `exploration_final_eps` (`[0.01, 0.10]`), and `net_arch` (`{[64, 64], [128, 128], [256, 256]}`). Enforce `batch_size <= learning_starts <= buffer_size`. In `E04`, enforce `gamma_shaping = trial_gamma`.
   - **PPO (`E07`, `E08`):** `learning_rate` (log-uniform `[5e-5, 1e-3]`), `gamma` (`[0.90, 0.995]`), `n_steps` (`{256, 512, 1024, 2048}` per env), `batch_size` (`{32, 64, 128, 256}` filtered strictly to divide `n_envs * n_steps` evenly without truncated remainder batches), `n_epochs` (`{4, 8, 10, 15}`), `gae_lambda` (`[0.85, 0.99]`), `clip_range` (`[0.10, 0.30]`), `ent_coef` (log-uniform `[1e-5, 0.05]`), `vf_coef` (`[0.25, 1.0]`), `max_grad_norm` (`{0.5, 1.0}`), and `net_arch` (`{[64, 64], [128, 128], [256, 256]}`). In `E08`, enforce `gamma_shaping = trial_gamma`.
3. **HPO Objective and Safety Representation (Preventing PBRS Optimization Bias):**
   - *Core fairness rule:* Regardless of whether a trial trains on `R_env` or `R_env + F`, every Optuna trial selects hyperparameters strictly using **deterministic unshaped validation return (`mean_R_env`)** evaluated across held-out tuning validation episodes (`Laidlaw et al., 2025`; `Leike et al., 2017`). Tuning `E04`/`E08` directly on shaped return `R_train` would bias search toward maximizing transient potential offsets rather than driving quality and is prohibited.
   - *Safety representation options (submitted for Axel's approval):* **Option A (Recommended Primary):** Maximize raw `mean_R_env` directly because `collision_reward = -1` inside `R_env` already penalizes collisions heavily relative to positive speed/lane terms, keeping the HPO target identical to the primary performance outcome while logging crash rate alongside every trial. **Option B:** Maximize `mean_R_env - beta * collision_rate` or apply a hard collision threshold filter; kept as fallback only if Pilot P4 reveals high-return/high-crash exploitation under Option A.
4. **PBRS Parameter Freeze Outside HPO (`MILESTONES.md` D06):** All potential coefficients ($w_v, w_h, \alpha, v^*, \sigma_v, d_0, b$) stay strictly fixed outside Optuna (`§3.2`), preventing `E04`/`E08` from inflating HPO dimensionality into reward-function co-tuning (`Özkaya & Gauger, 2026`).
5. **Sampler, Pruner, and Disjoint Retraining:** Use a deterministic-seed `optuna.samplers.TPESampler` paired with a conservative `MedianPruner` calibrated with `n_startup_trials >= 5` and intermediate pruning enabled only **after `>= 40%` of `T_trial` warmup steps** (`Falkner et al., 2018`), avoiding premature pruning of slower-starting exploration schedules. Crucially, the best configuration `theta*` selected by each Optuna study is **retrained cleanly from scratch** over the completely disjoint held-out evaluation seeds $\mathcal{S}_{\text{test}}$ rather than reporting tuning-seed scores (`Eimer et al., 2023`; `Patterson et al., 2024`).

### 5.3 What the Fixed-versus-Optuna comparison can and cannot establish

Comparing `Fixed` vs `Optuna` empirically tests how two bounded configuration-selection workflows (pilot manual tuning vs matched-budget TPE search on disjoint seeds) alter absolute driving metrics and observed PBRS treatment effects. It **cannot** claim that `Fixed` represents human theoretical limits or that finite `N_trials` Optuna results achieve global optimality across unbounded search spaces (`Eimer et al., 2023`; `Ito et al., 2026`).

---

## 6. Seeds, training budget, checkpoints, and run metadata (Stage 2.5)

### 6.1 Seed partitioning, timestep budgets, and checkpointing

To eliminate tuning-seed leakage (`Eimer et al., 2023`; `Patterson et al., 2024`), random seeds are pre-allocated into strictly disjoint ranges prior to Phase 4 execution:

| Seed Partition | Purpose | Candidate Seed List / Range | Final Status |
|---|---|---|---|
| **Pilot Seed Set** | Smoke runs, env selection (P5), P2 manual tuning, P3 PBRS checks | `{100, 101, 102}` (expandable up to `109`) | Candidate open pending Phase 4 |
| **Optuna Tuning Seed Set** | Inner training & validation episode seeds inside `E03, E04, E07, E08` HPO studies | Training `{200, 201}` (1-2 seeds/trial); Validation eval `300-319` | Disjoint from main test seeds; exact count open pending P4 |
| **Main Held-Out Training Seeds (`S_test`)** | Final `E01`-`E08` independent replicates trained from scratch | `N = 5` minimum baseline `{1000..1004}`; **`N = 10` target `{1000..1009}`** if Pilot P5 (`highway-fast-v0`) compute allows | Final `N` frozen post-P5/P6 (`Colas et al., 2018`; `Mathieu et al., 2024`) |
| **Held-Out Evaluation Episodes (`S_eval`)** | Deterministic episode rollouts per checkpoint & final evaluation | `10` episodes pilot `{4000..4009}`; **`20`-`30` episodes main `{5000..5029}`** | Held identical across every condition & checkpoint (`D14`) |

Initial candidate main training budget starts at **`200,000` environment timesteps per trained run** (`D12`), subject to downward or upward adjustment once Pilot P1/P5 establishes actual `steps/s` and learning saturation curves. Fixed evaluation checkpoints and model snapshots occur at fixed step multiples (e.g., every `10,000` or `20,000` timesteps so 10-20 curve points are captured evenly across DQN and PPO; exact interval locked after Pilot P5/P6 runtime measurements). **Resumability verified in Stage 3.6:** Per `AGENTS.md` §5, standard SB3 `model.save()` preserves network weights and optimizer state only, **omitting DQN's replay buffer**; `CheckpointManager` therefore invokes `model.save_replay_buffer()` and `load_replay_buffer()` for DQN, records factual `checkpoint_meta.json` state (`weights_and_optimizer_saved`, `replay_buffer_saved`, `env_and_rng_state_saved: false`, and `resumability_level`), saves an emergency `checkpoints/interrupted/` snapshot on `KeyboardInterrupt`, and caps `--resume-from` continuation steps at `total_timesteps - model.num_timesteps` with `reset_num_timesteps=False` (environment and RNG state are not preserved across process restarts, so resumed runs are continuations rather than bit-identical replays).

### 6.2 Mandatory per-run logging schema

Every run directory writes a resolved configuration copy (`resolved_config.yaml`), a machine-readable manifest (`run_metadata.json`), training step telemetry (`train_episodes.csv`), and evaluation logs (`eval_episodes.csv`, `eval_summary.csv`) recording:
- `experiment_id` (`E01`-`E08` or pilot ID), `seed`, `run_id` (timestamp + short UUID), `attempt_index`, `config_sha256`, `run_status` (`planned`, `running`, `completed`, `failed_infra`, `failed_nan`, `interrupted`), `resumed_from`, `restarted_from`, `attempt_history`, and `raw_artifacts`.
- Exact library versions (`Python`, `gymnasium`, `highway-env`, `stable-baselines3`, `optuna`, `torch`, `numpy`), OS, CPU/GPU model, CUDA version, and Git commit SHA.
- Complete resolved `env_config` dict, `algo_params`, `pbrs_config`, `gamma_algo`, `gamma_shaping`, `hpo_study_id` / `best_trial_id` (if applicable).
- Separated reward trajectories (`r_env`, `f_shaping`, `r_train`, `phi_prev`, `phi_next`), evaluation metrics per episode (`ep_return_raw`, `ep_length`, `ep_mean_speed_mps`, `terminated`, `truncated`, `crashed`, `on_road_final`, `outcome_label`), checkpoint paths, start/end ISO timestamps, and `wall_clock_sec`.

---

## 7. Evaluation protocol and exact metric definitions (Stage 2.5)

All final evaluations execute trained models with **`deterministic=True`** inside an unshaped `highway-env` wrapper across the identical evaluation seed set $\mathcal{S}_{\text{eval}}$ (`K_eval = 20`-`30` episodes per trained seed; `K_eval = 10` in pilot). Metrics are first aggregated per trained seed $s \in \mathcal{S}_{\text{test}}$, then summarized across seeds per condition $c \in \{\text{E01}\dots\text{E08}\}$ (`§1.2`).

### 7.1 Performance metrics
- **Final Unshaped Return ($\bar{G}_{\mathrm{raw}}$):** Mean across `K_eval` evaluation episodes of $\sum_{t=0}^{L_e - 1} R_{\mathrm{env}, t}$, strictly omitting any PBRS shaping term $F_t$ (`R_env` only). Reported per seed and aggregated across seeds.
- **Mean Speed ($v_{\mathrm{mean}}$, m/s):** Exact step-weighted average forward/ego speed across **all simulated evaluation steps** in the episode set (`sum_e sum_t speed_{e,t} / sum_e L_e`, plus per-episode unweighted mean `mean_e (mean_t speed_{e,t})` recorded alongside survival length `L_e` so short crashed runs never disguise poor survival as high speed).

### 7.2 Safety and episode outcome classification
Every `highway-env 1.12.1` evaluation episode terminates via `_is_terminated()` or truncates via `_is_truncated()` into three mutually exclusive outcomes satisfying `collision_rate + offroad_rate + success_rate == 1.0`:
- **Collision Rate (`crashed`):** Fraction of evaluation episodes ending with `info["crashed"] == True` (`terminated=True`).
- **Off-road Exit Rate (`offroad`):** Fraction of evaluation episodes ending with `terminated == True` and `not crashed` (e.g., if `offroad_terminal` is triggered without vehicle collision; zero whenever `offroad_terminal=False` and ego stays on road).
- **Collision-Free Success Rate (`success`):** Fraction of evaluation episodes reaching the full episode horizon without crashing or terminal off-road failure (`terminated == False and truncated == True`, e.g., surviving `40` steps in `highway-v0` or `30` steps in `highway-fast-v0`). Mean survival steps (`mean_episode_length`) is reported alongside success rate to capture partial survival gains before horizon completion.

### 7.3 Learning efficiency metrics
- **Learning Curves:** Periodic deterministic evaluation checkpoints recorded at fixed environment-step intervals (`T_eval_interval`) across training, plotting across-seed central tendency (`IQM` / `mean`) alongside shaded uncertainty bands (`95%` bootstrap CI / `SD`). Also log Area Under the Learning Curve (`AUC_return`, trapezoidal integral of `mean_return_raw` over `0..T_train` divided by `T_train`) as a threshold-free overall efficiency index.
- **Timesteps to Threshold ($T_{\mathrm{thresh}}$):** First fixed evaluation checkpoint $t \le T_{\text{train}}$ where deterministic evaluation meets **both** a pre-registered minimum `mean_return_raw >= tau_R` **and** maximum `collision_rate <= tau_c` (sustained for two consecutive checkpoints to filter transient spikes). Exact numeric thresholds `tau_R` and `tau_c` will be locked cleanly **before any Phase 5 run begins** using Pilot P1/P2/P5 empirical bounds (never chosen post hoc; `EXPERIMENT.md` §7). Seeds failing to cross threshold within `T_train` are recorded explicitly as right-censored (`> T_train`, reported as `"did not reach"` fraction alongside median-among-completers or censored survival summaries, never silently omitted).

### 7.4 Stability and uncertainty metrics across seeds
For every condition $c$ across its $N$ independent training seeds (`Y_1, ..., Y_N`):
- Compute parametric summary: **Mean** and sample **Standard Deviation (`SD`, `ddof=1`)**.
- Compute outlier-resistant location & dispersion: **Median**, **Interquartile Range (`IQR = Q75 - Q25`)**, and **Interquartile Mean (`IQM`)** (trimmed mean over the middle 50% of sorted seed outcomes per Agarwal et al., 2021).
- Compute **Stratified / Non-parametric Percentile Bootstrap `95% CI`** (`B = 10,000` bootstrap resamples across the $N$ independent training seeds). **Quantity represented:** The 95% confidence interval estimates sampling uncertainty around the **expected condition-level mean/IQM outcome over repeated independent training initializations** on the locked task, **not** episode-to-episode variance within a single trained model (`Agarwal et al., 2021`; `Colas et al., 2018`).

### 7.5 Computational cost metrics
- **Training wall-clock time (`train_wall_clock_sec`):** Elapsed seconds from training start to end (excluding HPO search) and effective throughput `steps / train_wall_clock_sec`.
- **HPO wall-clock overhead (`hpo_wall_clock_sec`):** Cumulative wall-clock hours spent executing all Optuna trials (`completed + pruned + failed`) for `E03, E04, E07, E08`, reported alongside total end-to-end study compute (`hpo + final retraining`).

---

## 8. Statistical analysis, assumptions, and failed-run policy (Stage 2.5)

### 8.1 Primary and secondary inference plan

Because small-to-moderate deep RL seed counts (`N = 5` to `10`) frequently violate normality and equal-variance assumptions (`Colas et al., 2018`; `Mathieu et al., 2024`), statistical evaluation follows a two-tier protocol finalized cleanly once final $N$ is locked post-Pilot P5:

1. **Primary Analysis (Distribution-Free Estimation & Planned Contrasts):**
   - Report complete per-seed raw outcomes (`N` rows per cell) alongside **IQM, Median, IQR, Mean, SD**, and **10,000-resample bootstrap 95% CIs** (`Agarwal et al., 2021`).
   - Evaluate planned contrasts (`H1` Reward effect per algo/HPO cell, `H2` Fixed vs Optuna per algo/reward cell, `H3` `Reward x HPO` difference-in-differences, `H4` `Algorithm` difference on `R` and `R x H`) via **two-sided exact/Monte-Carlo permutation tests** (or **Welch's *t*-test / Mann-Whitney U** checks; `Colas et al., 2018`), adjusting p-values across family-wise planned hypotheses using **Holm-Bonferroni step-down correction** (`Mathieu et al., 2024`) and reporting standardized effect magnitudes (**Hedges' $g$** and non-parametric **Cliff's $\delta$**).
2. **Secondary Factorial Analysis (`2 x 2 x 2` Model & Assumption Checks):**
   - Fit an exploratory three-way factorial model (`Algorithm x Reward x HPO`) testing all main effects and interaction terms, accompanied by **Aligned Rank Transform (ART) ANOVA** as a non-parametric factorial counterpart whenever assumptions fail.
   - Check parametric residuals using **Shapiro-Wilk** (normality) and **Levene's test** (homoscedasticity across the 8 cells).
   - *Sample-size limitation disclaimer:* If compute limits constrain final replication to $N = 5$ seeds per cell (`40` total models), statistical power suffices only for large effects (`d >= 1.5`-`2.0` per Colas et al., 2018); small-to-medium interaction effects must be reported as uncertain/inconclusive rather than claimed absent ("absence of evidence is not evidence of absence"). Expanding to $N = 10$ seeds (`80` total models) is prioritized if Pilot P5 (`highway-fast-v0`) shows feasible runtime.

### 8.2 Failed runs, NaN divergence, and missing data policy

Pre-specified rules prevent selective seed replacement or survivorship bias (`Patterson et al., 2024`; `Pineau et al., 2020`):
1. **Infrastructure / OS interruption (`failed_infra`):** Hardware crash, wall-clock kill, or transient I/O interruption unrelated to gradient dynamics. Logged in metadata and retried deterministically once from clean initial seed (or verified exact SB3 checkpoint + replay buffer where resumable).
2. **Algorithmic numerical failure (`failed_nan`):** `NaN`/`Inf` gradients, exploding Q-values, or policy-network collapse caused by unstable hyperparameters (more probable inside broad Optuna exploration trials than frozen runs). Inside Optuna trials, catch cleanly and return `TrialPruned` or severe penalty (`-inf`) so TPE avoids the unstable region (`n_failed_trials` reported transparently). Inside final `E01`-`E08` evaluations, **never silently replace a `failed_nan` seed with a new extra seed**: preserve the failed record explicitly, report `n_completed / n_planned` per cell, and analyze continuous metrics strictly over surviving completed runs without mean/zero imputation alongside Fisher/count failure reporting.

---

## 9. Run identifiers and directory convention

Permanent run IDs follow the 8-cell convention (`E01_DQN_Original_Fixed` through `E08_PPO_PBRS_Optuna`) organized cleanly under `experiments/pilot/` and `experiments/main/<EXP_ID>/seed_<SEED>/`, with processed aggregate tables, bootstrap CIs, and plots traced back to raw per-seed files under `results/` (directories created only when Phase 4 runs begin; `README.md` prohibits premature empty placeholders). Completed, failed, or interrupted run directories refuse silent overwrites (`FileExistsError`); explicit restarts require `--allow-restart`, which allocates `seed_<SEED>_attempt_<NN>/` while preserving prior raw artifacts and recording `restarted_from` and distinct `run_id` values.

---

## 10. Phase 2 approval and pilot-to-main freeze checklist

**Stage 2.1-2.5 methodology approval (Phase 2 Exit Gate, approved by Axel on 2026-11-30):**
- [x] Axel approves the `2 x 2 x 2` factorial variables, `seed` unit of analysis, and interaction plan (`§1`).
- [x] Axel approves Pilot P5 environment selection protocol (`highway-v0` vs `highway-fast-v0`) (`§2`).
- [x] Axel approves the candidate `speed_headway_exp` PBRS equation, input bounds, clear-lane fallback, discount lock, and `terminated` (`Phi=0`) vs `truncated` handling for Phase 3 implementation and Pilot P3 verification (`§3`).
- [x] Axel approves Fixed manual protocol (`§5.1`), Optuna candidate search spaces, HPO objective Option A primary / Option B fallback, `MedianPruner` warmup, and seed-disjoint retraining (`§5.2`).
- [x] Axel approves seed partitioning, evaluation metric definitions, Holm-Bonferroni / bootstrap statistical plan, and failed-run policy (`§§6-8`).

**Pilot-to-Main freeze checklist (freeze criteria approved by Axel on 2026-11-30; empirical locks execute after Phase 4 Pilots P1-P6, before Phase 5 runs start):**
- [ ] Environment selected (`highway-v0` vs `highway-fast-v0`) and exact 29-key config frozen.
- [ ] DQN and PPO smoke tests pass (`Phase 3` & Pilot P1).
- [ ] Fixed manual configurations (`E01==E02` and `E05==E06`) selected from Pilot P2 and frozen.
- [ ] PBRS equation, scale/offset ($\alpha, b$), and wrapper validated in Pilot P3 (`Phase 3.5` unit tests passing).
- [ ] Optuna objective (Option A/B), search space, `N_trials`, `T_trial`, and pruner frozen post-Pilot P4.
- [ ] Main training budget (`T_train`), seed count (`N=5` vs `N=10`), checkpoint schedule, and `K_eval` frozen post-Pilot P6.
- [ ] Pre-registered performance thresholds (`tau_R`, `tau_c`) for `T_thresh` frozen post-Pilot P6.
- [ ] Statistical test tier (`N`-adjusted power check) finalized and approved.
- [ ] Run metadata, replay-buffer/checkpoint resumability, and failed-run handling verified.
- [ ] Axel signs off the Phase 4 -> Phase 5 Main Experiment Freeze Gate.
