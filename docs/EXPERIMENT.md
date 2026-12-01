# Experimental Methodology and Technical Specification

**Status:** Phase 4 (Pilots P1 to P6) completed on 2026-12-01 on the RTX 3050 home PC and frozen post-Pilot P6 (`highway-fast-v0`, `Fixed` DQN/PPO configs, `speed_headway_exp` PBRS, `20 x 25k` Optuna protocol, `T_train = 100,000`, `N = 10` target seeds `{1000..1009}`, `eval_freq = 10,000`, `checkpoint_freq = 25,000`, `tau_R = 20.0`, `tau_c = 0.10`). Ready for Phase 5 Stage 5.1 commit/tag and main runs `E01`-`E08`.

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

### 2.4 Pilot P5 environment comparison, empirical results, and selection freeze

Pilot Stage 4.5 compared `highway-v0` and `highway-fast-v0` side by side using the frozen Pilot P2 algorithms (`configs/algorithms/dqn_fixed.yaml`, `configs/algorithms/ppo_fixed.yaml`), `n_envs = 4` (`SubprocVecEnv`), `device = "cpu"`, `10,000` nominal training timesteps per seed, seeds `100` and `101` run concurrently in parallel pairs (`OMP_NUM_THREADS=1 MKL_NUM_THREADS=1`), and deterministic evaluation across `pilot_eval` seeds `{4000..4009}` (`K = 10`):

| Condition & Variant | Mean Wall-Clock (`2` seeds) | Per-Job Nominal `steps/s` | Speedup (`fast / v0`) | `eval_summary` Return / Col / Suc | Behavior Speed (`m/s`) & Lane Changes / Ep | Clear-Lane Fraction & Mean `d_front` (`m`) |
|---|---:|---:|---:|---|---:|---:|
| `Random` (`highway-fast-v0`) | N/A | N/A | N/A | `8.144` / `1.00` / `0.00` | `24.35` / `3.60` | `0.123` / `38.15` |
| `Random` (`highway-v0`) | N/A | N/A | N/A | `5.398` / `1.00` / `0.00` | `24.09` / `2.40` | `0.096` / `39.12` |
| `P5_DQN` (`highway-fast-v0`) | `143.73 s` (`144.3 s`, `143.2 s`) | `69.58` (`138.64` 2-par) | **`10.35x`** | `8.325` / `1.00` / `0.00` | `27.64` / `0.90` | `0.086` / `39.02` |
| `P5_DQN` (`highway-v0`) | `1488.04 s` (`1469.9 s`, `1506.2 s`) | `6.72` (`13.28` 2-par) | `1.00x` | `10.883` / `1.00` / `0.00` | `25.86` / `0.80` | `0.174` / `36.69` |
| `P5_PPO` (`highway-fast-v0`) | `163.76 s` (`163.9 s`, `163.6 s`) | `61.07` (`62.53` actual; `124.94` 2-par) | **`11.16x`** | `21.320` / `0.00` / `1.00` | `20.03` / `0.00` | `0.053` / `48.70` |
| `P5_PPO` (`highway-v0`) | `1828.23 s` (`1825.8 s`, `1830.7 s`) | `5.47` (`5.60` actual; `11.19` 2-par) | `1.00x` | `28.383` / `0.00` / `1.00` | `20.03` / `0.00` | `0.410` / `60.54` |

**Projected Phase 5 compute (`4` Optuna studies x `20 x 25k` + `8` cells x `N` seeds x `100k`, exported in `results/processed/pilot/p5/p5_comparison_summary.json`):**
- On `highway-fast-v0`: `N = 5` (`40` main runs + `4` HPO) projects `25.26 h` sequential or **`12.66 h`** in 2-parallel pairs (`~13.1 h` with `K_eval = 20/30` eval overhead); `N = 10` (`80` main runs + `4` HPO) projects `42.35 h` sequential or **`21.20 h`** in 2-parallel pairs (`~21.7-23.9 h` with periodic/final eval overhead).
- On `highway-v0`: `N = 5` projects `272.25 h` sequential (`136.44 h` 2-parallel); `N = 10` projects `456.48 h` sequential (`228.55 h` 2-parallel). Because only `~85.3 h` remained between Pilot P5 (`2026-12-01`) and the `2026-12-04 23:59 WIB` submission deadline, `highway-v0` is infeasible for either `N = 5` or `N = 10`.

**Locked environment selection (`highway-fast-v0`):**
1. **Selected variant:** **`highway-fast-v0`** (`configs/environments/highway_fast_v0.yaml`, exact 29-key config with `simulation_frequency = 5`, `lanes_count = 3`, `vehicles_count = 20`, `duration = 30`, `ego_spacing = 1.5`). Task validity and behavioral richness hold (`close_following_fraction = 0.346` for DQN and `0.187` for PPO, low clear-lane fraction `0.053-0.086` showing persistent multi-car traffic interaction, and full `20k`-step Pilot P2 learning to `0.90-1.00` success rate).
2. **Rejected variant:** `highway-v0` is excluded due to `10.35x`-`11.16x` slower vectorized training throughput (`~136-228 h` 2-parallel compute exceeding workstation schedule limits).
3. **Generalization boundary:** All Phase 5 main claims apply exclusively to `highway-fast-v0` (`5 Hz` physics, `3` lanes, `20` vehicles, `30 s` horizon, `ego_spacing = 1.5`). Cross-variant numerical equivalence with `highway-v0` is disclaimed (`RESEARCH.md` §5.3).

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

### 3.5 Pilot P3 PBRS diagnostics and specification freeze

Pilot P3 (`P3_DQN_PBRS_Candidate`, `P3_PPO_PBRS_Candidate`, seeds `100` and `101`, `20,000` timesteps on `highway-fast-v0`, audited via `src/rewards/diagnostics.py` into `results/processed/pilot/p3/diag_*.json`) verified the candidate `speed_headway_exp` equation without modifying `HighwayEnv`:

- **Accounting and conservation:** Across `876`-`1,366` training episodes per run (`max_additive_error <= 2.84e-14`) and `265`-`300` live evaluation steps per run (`max_step_additive_error = 0.0`), `r_train == r_env + f_shaping` held exactly with zero double-counting. Gamma parity held (`gamma_algo = gamma_shaping = 0.95`).
- **Terminal vs truncation handling:** All terminal steps enforced zero potential (`terminated_phi_next_nonzero_count = 0` on DQN seed `100`'s `2` live terminal steps; PPO seeds had `0` live crashes and `10/10` truncations), while truncated horizon ends preserved continuation potential (`truncated_phi_next_mean` `0.1973`-`0.2178`).
- **4-neighbor occlusion check:** Across live rollouts, `4`-neighbor occlusion dropped an ahead same-lane vehicle in `4.15%`-`6.00%` of ground-truth-present steps (`11/265` to `18/300`), yet mean potential discrepancy relative to ground-truth full-road `d_front` remained negligible (`0.00028`-`0.00043`) because displaced cars were distant.
- **Scale and $Q_{\text{init}}$ check (Müller & Kudenko, 2025):** Shaping magnitude stayed small relative to base reward (`|ep_f_shaping| / |ep_r_env|` = `4.37%`-`4.44%` for DQN, `2.93%`-`2.95%` for PPO). Untrained DQN predictions averaged `Q_init = -0.0740` (`SD = 0.0895`, range `[-0.2385, +0.0598]`) against mean potential `Phi = 0.2778` and mean step base reward `0.7408` (`Phi / r_env = 0.3749`), and PBRS training improved or matched fixed baselines without reward domination (`DQN` `20.69` & `22.84`; `PPO` `21.42` & `21.35`).
- **Freeze decision:** `configs/experiments/pbrs_speed_headway_exp.yaml` (`alpha = 0.5`, `bias = 0.0`, `w_speed = 0.5`, `w_headway = 0.5`, `v_target_mps = 30.0`, `sigma_v_mps = 5.0`, `d0_m = 30.0`) is frozen unchanged for Phase 5.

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

**Role of SB3 defaults and Pilot P1 findings:** SB3 `2.9.2` default configurations serve strictly as **Pilot P1 reference baselines**, not final Fixed configurations (`Henderson et al., 2018`; `Eimer et al., 2023`; `MILESTONES.md` D03-D04). On `highway-fast-v0` (`20,000` steps, `n_envs = 1`, seeds `100` & `101`, `device = "cpu"`), `P1_DQN_Original_Default` failed completely (`mean_return_raw = 6.107` and `6.674`, `collision_rate = 1.00`, worse than the random baseline `8.144`) because `learning_starts = 100` triggered premature greedy exploitation (`96%`-`100%` `FASTER` actions) while `target_update_interval = 10,000` updated the target network only twice. Meanwhile, `P1_PPO_Original_Default` (`n_steps = 2048`) converged to `21.320` (`collision_rate = 0.00`, `success_rate = 1.00`) via a purely defensive `100% SLOWER` (`20.03 m/s`, `0.00` lane changes) policy.

---

## 5. Fairness and hyperparameter strategy protocol (Stage 2.2)

### 5.1 Manual fixed configuration protocol and Pilot P2 freeze

Within each algorithm family (`DQN` and `PPO`), the Fixed condition is a repeatable, pilot-justified manual configuration rather than unmodified library defaults (`MILESTONES.md` D03). All Pilot P2 trials ran `20,000` steps on `highway-fast-v0` (`n_envs = 4`, `SubprocVecEnv`, `device = "cpu"`):

| Pilot Trial ID | Changed Parameter Group vs Default | Seeds | Mean Return (`R_env`) | Collision / Success | Mean Speed (`m/s`) & Disposition |
|---|---|---:|---:|---:|---|
| `P1_DQN_Original_Default` | SB3 defaults (`n_envs=1`, `ls=100`, `tu=10000`, `lr=1e-4`, `g=0.99`, `[64,64]`) | `100,101` | `6.390` | `1.00` / `0.00` | `28.57`; collapsed to all-`FASTER` |
| `P2_DQN_T1_ReplayTargetEps` | `ls=1000`, `buf=50k`, `bs=64`, `tf=1`, `tu=1000`, `eps_frac=0.30` | `100,101` | `6.286` | `1.00` / `0.00` | `28.46`; still too slow at `lr=1e-4, g=0.99` |
| `P2_DQN_T2_FastLRGamma90Net256` | `lr=5e-4`, `gamma=0.90`, `tu=500`, `[256,256]` | `100-102` | `19.346` | `0.37` / `0.63` | `22.87`; learned overtaking but higher variance |
| **`P2_DQN_T3_BalLRGamma95Net128`** | **`lr=3e-4`, `gamma=0.95`, `tu=1000`, `eps_frac=0.35`, `[128,128]`** | **`100-102`** | **`19.851`** | **`0.17` / `0.83`** | **`21.25`; 2/3 seeds reached `1.00` success; FROZEN as `dqn_fixed.yaml`** |
| `P1_PPO_Original_Default` | SB3 defaults (`n_envs=1`, `n_steps=2048`, `g=0.99`, `ent=0.0`, `[64,64]`) | `100,101` | `21.320` | `0.00` / `1.00` | `20.03`; `100% SLOWER`, zero lane changes |
| `P2_PPO_T1_RolloutCadence` | `n_envs=4`, `n_steps=256` (`1024` rollout) | `100,101` | `21.320` | `0.00` / `1.00` | `20.03`; still `100% SLOWER` at `ent_coef=0.0` |
| **`P2_PPO_T2_Gamma95Ent01Net128`** | **`gamma=0.95`, `ent_coef=0.01`, `[128,128]`** | **`100-102`** | **`21.266`** | **`0.03` / `0.97`** | **`20.05`; non-zero lane changes (`0.17/ep` mean), matches DQN `gamma=0.95, [128,128]`; FROZEN as `ppo_fixed.yaml`** |
| `P2_PPO_T3_LR5e4Gamma90Net128` | `lr=5e-4`, `n_epochs=8`, `gamma=0.90`, `gae=0.92`, `ent=0.005` | `100,101` | `20.801` | `0.05` / `0.95` | `20.17`; slightly noisier than `T2` |

**Frozen within-algorithm Fixed parity (`E01 == E02`, `E05 == E06`):** `configs/algorithms/dqn_fixed.yaml` (`P2_DQN_T3` settings) and `configs/algorithms/ppo_fixed.yaml` (`P2_PPO_T2` settings) run with `device = "cpu"` and `n_envs = 4` across both Original and PBRS Fixed conditions (`gamma_shaping = gamma = 0.95` in `E02` and `E06`).

### 5.2 Independent Optuna HPO protocol (`E03`, `E04`, `E07`, `E08`)

Optuna (Akiba et al., 2019) independently optimizes four separate `Study` instances corresponding to `E03` (`DQN + Original`), `E04` (`DQN + PBRS`), `E07` (`PPO + Original`), and `E08` (`PPO + PBRS`), orchestrated by `src/hpo.py`:

1. **Pilot P4 validation evidence and frozen compute budget:** Pilot P4 ran all four studies (`5` trials each, `T_trial = 12,000`, `eval_freq = 4,000`, `K_val = 10` seeds `{300..309}`, `train_seeds = [200]`, `pruner_n_startup_trials = 3`, `warmup = 40%`, `n_envs = 4`, `device = "cpu"`): `P4_DQN_Original_HPO` (`879.2 s`, `5/5` complete, `0` NaN, best trial `4` = `18.255`), `P4_DQN_PBRS_HPO` (`868.9 s`, `5/5` complete, `0` NaN, best trial `4` = `19.474`, `gamma_shaping = gamma_algo = 0.995`), `P4_PPO_Original_HPO` (`887.1 s`, `4` complete / `1` pruned, `0` NaN, best trial `0` = `21.120`), and `P4_PPO_PBRS_HPO` (`899.8 s`, `4` complete / `1` pruned, `0` NaN, best trial `0` = `21.120`, `gamma_shaping = gamma_algo = 0.9`). Scaling to Phase 5 (**frozen at `N_trials = 20`, `T_trial = 25,000`, `eval_freq = 5,000`, `K_val = 20` `{300..319}`, `train_seeds = [200]`, `pruner_n_startup_trials = 5`, `warmup = 40%`**) projects `8.18 h` sequential or **`~4.1-4.5 h`** in 2-parallel study pairs (`E03 || E04`, `E07 || E08`).
2. **Frozen Algorithm-Specific Search Spaces (`configs/main/hpo_*.yaml`):**
   - **DQN (`E03`, `E04`):** `learning_rate` (log-uniform `[5e-5, 1e-3]`), `gamma` (`{0.90, 0.92, 0.95, 0.97, 0.99, 0.995}`), `buffer_size` (`{50_000, 100_000, 200_000}`), `learning_starts` (`{1_000, 5_000}`), `batch_size` (`{32, 64, 128, 256}`), `train_freq` (`{1, 4, 8}`), `target_update_interval` (`{500, 1_000, 5_000, 10_000}`), `exploration_fraction` (`[0.10, 0.50]`), `exploration_final_eps` (`[0.01, 0.10]`), and `net_arch` (`{"64x64", "128x128", "256x256"}`). `suggest_algorithm_hyperparameters()` enforces `batch_size <= learning_starts <= buffer_size` and sets `gradient_steps = n_envs = 4`. In `E04`, `gamma_shaping = trial_gamma`.
   - **PPO (`E07`, `E08`):** `learning_rate` (log-uniform `[5e-5, 1e-3]`), `gamma` (`{0.90, 0.92, 0.95, 0.97, 0.99, 0.995}`), `n_steps` (`{128, 256, 512, 1024}` per env; shifted down by `2x` from candidate `{256..2048}` because `n_envs = 4` yields `512..4096` total rollout transitions per update inside `T_trial = 25,000`), `batch_size` (`{32, 64, 128, 256}` guaranteed to divide `n_envs * n_steps`), `n_epochs` (`{4, 8, 10, 15}`), `gae_lambda` (`[0.85, 0.99]`), `clip_range` (`[0.10, 0.30]`), `ent_coef` (log-uniform `[1e-5, 0.05]`), `vf_coef` (`[0.25, 1.0]`), `max_grad_norm` (`{0.5, 1.0}`), and `net_arch` (`{"64x64", "128x128", "256x256"}`). In `E08`, `gamma_shaping = trial_gamma`.
3. **HPO Objective and Safety Representation (Frozen `Option A`):** Every Optuna trial is scored strictly on **deterministic unshaped validation return (`option_a_raw_return`: `mean_R_env`)** across `{300..319}` (`Laidlaw et al., 2025`; `Leike et al., 2017`). Tuning `E04`/`E08` directly on shaped return `R_train` is prohibited. Option A was retained over Option B because Pilot P4 showed `mean_R_env` already discriminated safe driving (`21.12` at `0.0` crash) from unsafe high-speed runs (`8.88`-`19.47` at `0.6`-`1.0` crash) while logging `collision_rate` and `success_rate` per trial.
4. **PBRS Parameter Freeze Outside HPO (`MILESTONES.md` D06):** `validate_hpo_config()` rejects any PBRS potential key inside `search_space`, keeping all `speed_headway_exp` constants fixed outside Optuna (`Özkaya & Gauger, 2026`).
5. **Sampler, Pruner, and Disjoint Retraining:** Deterministic `TPESampler(seed=42)` paired with `MedianPruner(n_startup_trials=5, n_warmup_steps=10000)` (`>= 40%` of `25,000` steps; `Falkner et al., 2018`). After each study exports `best_algorithm_config.yaml`, the selected configuration is retrained from scratch over the disjoint test seeds `{1000..1009}` (`Eimer et al., 2023`; `Patterson et al., 2024`). Note that `src/hpo.py` skips the terminal-step callback evaluation so the final validation score is computed strictly after SB3's last `self.train()` update.

### 5.3 What the Fixed-versus-Optuna comparison can and cannot establish

Comparing `Fixed` vs `Optuna` empirically tests how two bounded configuration-selection workflows (pilot manual tuning vs matched-budget TPE search on disjoint seeds) alter absolute driving metrics and observed PBRS treatment effects. It **cannot** claim that `Fixed` represents human theoretical limits or that finite `N_trials` Optuna results achieve global optimality across unbounded search spaces (`Eimer et al., 2023`; `Ito et al., 2026`).

---

## 6. Seeds, training budget, checkpoints, and run metadata (Stage 2.5)

### 6.1 Seed partitioning, timestep budgets, and checkpointing

To eliminate tuning-seed leakage (`Eimer et al., 2023`; `Patterson et al., 2024`), random seeds are pre-allocated into strictly disjoint ranges prior to Phase 4 execution:

| Seed Partition | Purpose | Frozen Seed List / Range | Final Status |
|---|---|---|---|
| **Pilot Seed Set** | Smoke runs, env selection (P5), P2 manual tuning, P3 PBRS checks, P6 mini-run | `{100, 101, 102, 103}` | Executed in Phase 4 Pilots P1-P6 |
| **Optuna Tuning Seed Set** | Inner training & validation episode seeds inside `E03, E04, E07, E08` HPO studies | Training `[200]`; Validation eval `{300..319}` (`K_val = 20`; P4 used `{300..309}`) | **Frozen** disjoint tuning partition |
| **Main Held-Out Training Seeds (`S_test`)** | Final `E01`-`E08` independent replicates trained from scratch | **`N = 10` target `{1000..1009}`** executed as Batch 1 `{1000..1004}` then Batch 2 `{1005..1009}` | **Frozen** (`Colas et al., 2018`; `Mathieu et al., 2024`) |
| **Held-Out Evaluation Episodes (`S_eval`)** | Deterministic episode rollouts per checkpoint & final evaluation | Pilot `{4000..4009}` (`10`); Main periodic **`{5000..5019}` (`20`)**; Main final `src.evaluate` **`{5000..5029}` (`30`)** | **Frozen** (`D14`) |

**Frozen Phase 5 compute, checkpointing, and storage profile (post-Pilot P6):**
- **Training budget (`D12`):** Frozen at **`T_train = 100,000`** environment timesteps per trained run (`5x` the `20k` Pilot P2/P3 budget where DQN/PPO already reached learning progress while keeping `N = 10` feasible within `~21.2-23.9 h` 2-parallel compute; total `4.0 M` steps at `N = 5` Batch 1 or `8.0 M` steps at `N = 10`, plus `2.0 M` HPO steps).
- **Evaluation and checkpoint schedule (`D13`):** Frozen at `eval_freq = 10,000` (`10` curve points per `100k` run across `K_eval_periodic = 20`, followed by `K_eval_final = 30` standalone final evaluation) and `checkpoint_freq = 25,000` (`step_0025000`, `step_0050000`, `step_0075000`, plus `checkpoints/final/`).
- **Resumability and post-P6 evaluation-parity fix:** `CheckpointManager` saves SB3 `model.zip` + optimizer state (`weights_and_optimizer_saved: true`) plus DQN `replay_buffer.pkl` (`replay_buffer_saved: true`, `env_and_rng_state_saved: false`, `resumability_level: "continuation_with_replay_buffer"`), saves `checkpoints/interrupted/` on `KeyboardInterrupt`, and caps `--resume-from` continuation at `total_timesteps - model.num_timesteps`. During Pilot P6 (`2026-12-01`), end-to-end parity auditing exposed a bug when `total_timesteps` fell on an `eval_freq` multiple: SB3 `OffPolicyAlgorithm.learn()` runs `ThesisTrainingCallback._on_step()` before the final `self.train()` call, leaving pre-fix `eval_summary.csv` at `4000` (`748` updates) mismatched against `checkpoints/final` (`752` updates; `1.37` and `2.87` return gap on `P6_E03`/`P6_E04`, and explaining minor `P5_DQN` behavior vs `eval_summary` differences). `src/train.py` and `src/hpo.py` were patched to skip the callback evaluation/checkpoint when `num_timesteps >= total_timesteps`, verify finite final weights, save `checkpoints/final`, and run final evaluation strictly after `model.learn()` exits. Post-fix P6 achieved `0.00e+00` standalone evaluation parity across all 8 conditions.
- **Disk budget disclosure:** Pilot P6 measured exact serialized `replay_buffer.pkl` sizes at `11,001,864` bytes (`~11.0 MB`, `buffer_size = 50,000`) and `44,001,865` bytes (`~44.0 MB`, `buffer_size = 200,000`) per checkpoint (`step_0025000`, `step_0050000`, `step_0075000`, `final` = `4` checkpoints/run). Across `40` DQN main runs (`E01`-`E04`), retaining replay buffers requires `~1.76 GB` at `50k` up to `~7.04 GB` worst-case at `200k` (well within `54 GB` free disk space on `/home`, while Git remote size policy for `**/replay_buffer.pkl` requires Axel's confirmation before Stage 5.1 commit/push).

### 6.2 Mandatory per-run logging schema

Every run directory writes a resolved configuration copy (`resolved_config.yaml`), a machine-readable manifest (`run_metadata.json`), training step telemetry (`train_episodes.csv`), and evaluation logs (`eval_episodes.csv`, `eval_summary.csv`) recording:
- `experiment_id` (`E01`-`E08` or pilot ID), `seed`, `run_id` (timestamp + short UUID), `attempt_index`, `config_sha256`, `run_status` (`planned`, `running`, `completed`, `failed_infra`, `failed_nan`, `interrupted`), `resumed_from`, `restarted_from`, `attempt_history`, and `raw_artifacts`.
- Exact library versions (`Python`, `gymnasium`, `highway-env`, `stable-baselines3`, `optuna`, `torch`, `numpy`), OS, CPU/GPU model, CUDA version, and Git commit SHA.
- Complete resolved `env_config` dict, `algo_params`, `pbrs_config`, `gamma_algo`, `gamma_shaping`, `hpo_study_id` / `best_trial_id` (if applicable).
- Separated reward trajectories (`r_env`, `f_shaping`, `r_train`, `phi_prev`, `phi_next`), evaluation metrics per episode (`ep_return_raw`, `ep_length`, `ep_mean_speed_mps`, `terminated`, `truncated`, `crashed`, `on_road_final`, `outcome_label`), checkpoint paths, start/end ISO timestamps, and `wall_clock_sec`.

---

## 7. Evaluation protocol and exact metric definitions (Stage 2.5)

All periodic evaluations execute with **`deterministic=True`** inside an unshaped `highway-fast-v0` wrapper across `{5000..5019}` (`K_eval = 20`), and final checkpoint evaluation (`src/evaluate.py`) executes across `{5000..5029}` (`K_eval = 30`; `K_eval = 10` in pilot). Metrics are first aggregated per trained seed $s \in \mathcal{S}_{\text{test}}$, then summarized across seeds per condition $c \in \{\text{E01}\dots\text{E08}\}$ (`§1.2`).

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
- **Timesteps to Threshold ($T_{\mathrm{thresh}}$):** First fixed evaluation checkpoint $t \le T_{\text{train}}$ where deterministic evaluation meets **both** **`mean_return_raw >= tau_R = 20.0`** **and** **`collision_rate <= tau_c = 0.10`** sustained for `consecutive = 2` checkpoints. Derived from Pilot P1-P3 `highway-fast-v0` baselines (where random policy scored `8.144` / `1.00` crash, unsafe failing DQN scored `6.1`-`19.7` at `0.50`-`1.00` crash, and safe 30-step solutions scored `20.89`-`22.84` at `0.00`-`0.10` crash) and frozen prior to Phase 5 runs. Seeds failing to cross threshold within `T_train` are recorded explicitly as right-censored (`> T_train`, reported as `"did not reach"` fraction alongside median-among-completers or censored survival summaries, never silently omitted).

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
   - *Sample-size tier (frozen post-Pilot P5):* Target **`N = 10` seeds (`{1000..1009}`, `80` main models)** fits cleanly inside the `2026-12-04 23:59 WIB` deadline (`~21.2-23.9 h` 2-parallel) and runs in two sequential batches (`Batch 1: {1000..1004}`, `Batch 2: {1005..1009}`). Both Tier 1 (permutation/bootstrap + Holm-Bonferroni) and Tier 2 (3-way ANOVA + ART ANOVA) run over `N = 10`, while noting `Colas et al. (2018)` power bounds for small interaction effects. If an external compute cap stops execution after Batch 1 (`N = 5`, `40` models), only large effects (`d >= 1.5`-`2.0`) remain detectable and smaller interactions must be reported as inconclusive.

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

**Pilot-to-Main freeze checklist (freeze criteria approved by Axel on 2026-11-30; empirical locks completed post-Pilot P6 on 2026-12-01):**
- [x] Environment selected (`highway-fast-v0`, rejecting `highway-v0` at `10.35x`-`11.16x` runtime deficit) and exact 29-key config frozen (`configs/environments/highway_fast_v0.yaml`, `results/processed/pilot/p5/p5_comparison_summary.json`).
- [x] DQN and PPO smoke tests pass (`Phase 3` `47/47` pytest & Pilot P1/P2 `experiments/pilot/P1_*`, `P2_*`).
- [x] Fixed manual configurations (`E01 == E02` via `configs/algorithms/dqn_fixed.yaml` and `E05 == E06` via `configs/algorithms/ppo_fixed.yaml`) selected from Pilot P2 and frozen (`device="cpu"`, `n_envs=4`).
- [x] PBRS equation (`speed_headway_exp`, `alpha=0.5`, `bias=0.0`), bounds, terminal `Phi=0`, and wrapper validated in Pilot P3 (`results/processed/pilot/p3/diag_*.json`, `tests/test_pbrs.py`).
- [x] Optuna objective (`option_a_raw_return`), search space (`configs/main/hpo_*.yaml`), `N_trials = 20`, `T_trial = 25,000`, `K_val = 20`, and `MedianPruner(n_startup_trials=5, warmup=40%)` frozen post-Pilot P4 (`results/processed/pilot/p4/p4_hpo_summary.json`).
- [x] Main training budget (`T_train = 100,000`), seed count (`N = 10` `{1000..1009}` in Batch 1/2), evaluation/checkpoint schedule (`eval_freq = 10,000`, `checkpoint_freq = 25,000`), and `K_eval` (`20` periodic / `30` final) frozen post-Pilot P6 (`configs/experiments/experiment_matrix.yaml`, `configs/main/*.yaml`).
- [x] Pre-registered performance thresholds (`tau_R = 20.0`, `tau_c = 0.10`, `consecutive = 2`) for `T_thresh` frozen post-Pilot P6.
- [x] Statistical test tier (`N = 10` Tier 1 Holm-Bonferroni permutation/bootstrap + Tier 2 ART ANOVA) finalized.
- [x] Run metadata, replay-buffer/checkpoint resumability, failed-run handling, and Pilot P6 8-condition end-to-end parity verified (`results/processed/pilot/p6/p6_audit.json`: `8/8` `0.00e+00` standalone eval parity; physical laptop read-back of pilot exports remains pending next laptop `git pull`).
- [x] Phase 4 Stages 4.1-4.6 completed and frozen under Axel's 2026-12-01 authorization (`"Approve anything because i need to go outside, finish the run"`); paused cleanly before Phase 5 Stage 5.1 commit/tag and main execution (`E01`-`E08`).
