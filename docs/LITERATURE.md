# Literature Corpus, Bibliography, and Synthesis
**Status:** Phase 0 Stages 0.2, 0.3, and 0.4 completed on 2026-11-30; bibliographic records, thematic synthesis, synthesis matrix, and candidate research-gap argument await researcher review and Phase 0 exit-gate approval.

**Scope note:** All paper metadata, abstracts, methods, experimental settings, and findings below come directly from the PDFs in `papers/` or verified publisher records checked during Phase 0. Unverified venue, volume, page, or DOI fields are explicitly marked `[VERIFY]` rather than guessed.

---

## 1. Corpus Audit, Deduplication, and File Mapping (Stage 0.2)

The initial `papers/` directory held 103 PDF files totaling approximately 127 MB. Hashing, PDF structure checks (`pdfinfo`), text extraction (`pdftotext`), and manual inspection reduced the directory to 98 unique PDFs totaling approximately 124 MB after removing five verified duplicates. All retained files now follow portable ASCII `Author_Year_ShortTitle.pdf` naming with zero spaces, colons, newlines, or Windows-invalid characters.

### 1.1 Deduplication Summary

| Category | Count | Action Taken |
|---|---:|---|
| Original PDFs in `papers/` | 103 | Hashed with SHA-256 and checked against `pdfinfo` / `pdftotext` after creating baseline tag `backup/pre-phase0-cleanup` |
| Exact SHA-256 byte duplicates removed | 1 | Deleted `Implementation Matters in Deep Policy Gradients.pdf`, which was byte-identical (`ce75425677345016...`) to `Deep reinforcement learning that matters.pdf` |
| Ghostscript re-encoded near-duplicates removed | 4 | Deleted four re-encoded copies (`Automated Parking in CARLA_...`, `RLRom_...`, `Uncertainity...` without newline, `VIRAL_...`) that matched original PDFs in text, pages, and DOI/arXiv ID |
| Retained full papers (Section 2.1) | 97 | Renamed to portable `Author_Year_ShortTitle.pdf` and included in bibliography and synthesis |
| Retained incomplete excerpt flagged for deletion (Section 2.2) | 1 | `Sutton_1998_RLIntroductionIndexExcerpt.pdf` (10-page Index only); excluded from synthesis and queued for Axel's deletion approval |
| **Total PDFs currently in `papers/`** | **98** | Core: 37, Supporting: 45, Peripheral: 15, Incomplete: 1 |

### 1.2 Corpus Anomaly and Triage Notes

1. **Misnamed exact duplicate (`Engstrom et al., 2020` missing):** The file previously named `Implementation Matters in Deep Policy Gradients.pdf` had the exact SHA-256 digest of `Deep reinforcement learning that matters.pdf` (Henderson et al., 2018). The actual Engstrom et al. (2020) ICLR paper on PPO/TRPO implementation details is absent from `papers/` and must be downloaded if cited directly.
2. **Font encoding without ToUnicode CMap:** `Ng_1999_PolicyInvarianceRewardShaping.pdf` (10 pages) uses embedded Type 3 fonts without a ToUnicode table, so `pdftotext` outputs garbled characters. Visual inspection of all 10 rendered pages confirmed the file is complete and readable.
3. **Incomplete book excerpt and draft textbook:** `Sutton_1998_RLIntroductionIndexExcerpt.pdf` contains only the front copyright page and back-of-book index (10 pages, zero chapter content). The full textbook in the corpus is `Sutton_2016_RLIntroduction2ndEdDraft.pdf` (455 pages, 2016 complete draft of the second edition rather than the final 2018 print edition).
4. **Conference paper versus extended preprint:** `Forbes_2024a_PBRSIntrinsicMotivation.pdf` (11 pages, February 2024, six authors, AAMAS 2024 version) and `Forbes_2024b_PotentialBasedIntrinsicMotivation.pdf` (37 pages, October 2024, five authors, adding Generalized Reward Matching) share abstract wording but are distinct documents; both are retained and disambiguated.
5. **Non-peer-reviewed preprints flagged:** `Ma_2025_PPOStrategyHighwayLaneChanging.pdf` (Preprints.org, explicitly stamped non-peer-reviewed) and `Sachdeva_2024_UncertaintyNoiseAwareAV.pdf` (TechRxiv preprint) are flagged so thesis claims distinguish peer-reviewed findings from preprints.
6. **Placeholder publisher DOI ignored:** `DeLaFuente_2024_ComparativeDQNPPOA2C.pdf` prints a template placeholder `10.1145/nnnnnnn.nnnnnnn`; this bibliography uses its verified arXiv DOI (`https://doi.org/10.48550/arXiv.2407.14151`).
7. **Author-order shift in Gymnasium v4:** `Kwiatkowski_2025_GymnasiumStandardInterface.pdf` (`arXiv:2407.17032v4`, NeurIPS 2025) lists Ariel Kwiatkowski as first author on page 1, whereas the earlier 2024 v1 cited in `DRAFT_REPORT_ORIGINAL.md` listed Mark Towers first.
8. **Relevance triage (15 peripheral papers retained pending approval):** Fifteen retained PDFs study out-of-domain applications (e.g., HVAC controls, options trading, renal replacement therapy, CMOS circuits, food distribution, ViZDoom games, multi-UAV networks, Pokemon Red, LLM text agents, traffic signal PSO, robotic LiDAR, Acme distributed framework, or unsupervised DMControl pre-training). Per project rules, they remain in `papers/` and Section 2.1 with explicit peripheral labels until Axel decides whether to prune them.

### 1.3 Complete 103-File Mapping and SHA-256 Inventory

| # | Original Filename | Status / Canonical Filename | Size (Bytes) | Full SHA-256 Digest | Pages | Classification | Metadata Status |
|---:|---|---|---:|---|---:|---|---|
| 1 | `A Review of Reward Functions for Reinforcement Learning in the Context of Autonomous Driving.pdf` | `Abouelazm_2024_RewardFunctionsAutonomousDriving.pdf` | 122402 | `2c77e2990de2560b731d9c615403561c7352f27da82dd7d9149ff141b28d0fe7` | 8 | Survey | Core | Verified (arXiv v3 + IEEE IV 2024 note; DOI [VERIFY]) |
| 2 | `A Safe and Efficient Lane Change Decision-Making Strategy of Autonomous Driving Based on Deep Reinforcement Learning.pdf` | `Lv_2022_SafeEfficientLaneChangeDRL.pdf` | 1206165 | `715ec7e7a28afadc6ffd5f3197098603a9f217053e94dffd6f4e53f2a84bb337` | 24 | Empirical | Supporting | Verified (Mathematics 10(9); DOI) |
| 3 | `A Survey of Reinforcement Learning-Based Motion Planning for Autonomous Driving_ Lessons Learned from a Driving-Task Perspective.pdf` | `Li_2026_RLMotionPlanningADSurvey.pdf` | 426016 | `47637a2ae71d9071898cdede4aac39b6ac4cefc5aeeb62a247c3afa4631eadff` | 20 | Survey | Core | Verified (arXiv:2503.23650v2) |
| 4 | `APF-DPPO_ An Automatic Driving Policy Learning Method Based on the Artificial Potential Field Method to Optimize the Reward Function.pdf` | `Lin_2022_APFDPPORewardOptimization.pdf` | 1025021 | `ce6539bd4cfce8d750a248069d4b019e80769414ce36578dd083cbd0f2d0ebe9` | 24 | Empirical | Supporting | Verified (Machines 10(7); DOI) |
| 5 | `Assessing Generalization in Deep Reinforcement Learning.pdf` | `Packer_2019_AssessingGeneralizationDRL.pdf` | 506217 | `5003efb45ac7f28bbbccba25ff24a58642d76a1e83074e9e525ae905a6640c75` | 17 | Empirical | Supporting | Verified (arXiv:1810.12282v2) |
| 6 | `Automated Parking in CARLA:\na Deep Reinforcement Learning-based Approach.pdf` | `Lazzaroni_2024_AutomatedParkingCARLA.pdf` | 342852 | `9dc1467ff815fa6c84cb2c6ae23243f5e1e55fe899e84396f19ee31e939195c0` | 6 | Empirical | Supporting | Partial (ApplePies 2023 / LNEE 2024 [VERIFY]) |
| 7 | `Automated Parking in CARLA_ a Deep Reinforcement Learning-based Approach.pdf` | **REMOVED DUPLICATE** of `Lazzaroni_2024_AutomatedParkingCARLA.pdf` | 263173 | `14d1c01b55700066e365193eff3d53cf6e002fa11168af4815f3f64765790df9` | 6 | Duplicate | Removed (exact/near duplicate) |
| 8 | `Automatic Intrinsic Reward Shaping for Exploration in Deep Reinforcement Learning.pdf` | `Yuan_2023_AutomaticIntrinsicRewardShaping.pdf` | 1303612 | `f84c099d7f822f4d8d9a999fe00d810bda5400e058b848b69d6590ca7a1c2d0d` | 24 | Method / Empirical | Supporting | Verified (ICML 2023; PMLR vol/pages [VERIFY]) |
| 9 | `Automatic Overtaking on Two-way Roads with Vehicle Interactions Based on Proximal Policy Optimization.pdf` | `Chen_2021_AutomaticOvertakingPPO.pdf` | 501207 | `181a77706ad847031c1cc7e9d38f7e0f20d4a80b746c3aca6a1f1aa811c3aa06` | 8 | Empirical | Supporting | Verified (IEEE IV 2021; DOI) |
| 10 | `Bayesian Optimization Enhanced Deep Reinforcement Learning for Trajectory Planning and Network Formation in Multi-UAV Networks.pdf` | `Gong_2022_BayesianOptDRLMultiUAV.pdf` | 1032467 | `9d6976ca8309bceeb9db538728a1b0b79d827de0c1719c2031821b6be41ecae0` | 15 | Empirical | Peripheral | Verified (arXiv:2212.13396v1) |
| 11 | `Benchmarking Deep Reinforcement Learning for Continuous Control.pdf` | `Duan_2016_BenchmarkingDRLContinuousControl.pdf` | 470279 | `9270a9b4a159684b9ec16cdf9c3c878a50daa3b470a67175f40d24ad85aba6f0` | 10 | Benchmark / Empirical | Supporting | Verified (ICML 2016, PMLR 48) |
| 12 | `Benchmarking Multi-Agent Deep Reinforcement Learning Algorithms in Cooperative Tasks.pdf` | `Papoudakis_2021_BenchmarkingMARLCooperative.pdf` | 2609186 | `d5052f1fc1bb277fd81c49302b907661c4adf3a5cc55b0ba59794bae6f0f9bb8` | 33 | Benchmark | Peripheral | Verified (arXiv:2006.07869v4) |
| 13 | `Challenges of real-world reinforcement learning_ definitions, benchmarks and analysis.pdf` | `DulacArnold_2021_ChallengesRealWorldRL.pdf` | 13422295 | `daf7d2e4ed87a306318a0ed1a8bf994b81ab212dd69d41b027b0eaa22032a93b` | 50 | Survey / Benchmark | Supporting | Verified (Machine Learning 110; DOI) |
| 14 | `Comparative Analysis of Novel Deep Reinforcement Learning Methods forFood Distribution Optimization.pdf` | `Hutahaean_2025_DRLFoodDistribution.pdf` | 700984 | `360f7017f749d8c4be9b45684358a45a2308af7ce4af68d1d5ae164d75e05906` | 15 | Empirical | Peripheral | Verified (J. Appl. Data Sci. 6(4); DOI) |
| 15 | `DEEP REINFORCEMENT LEARNING IN AUTONOMOUS CAR PATHPLANNING AND CONTROL_ A SURVEY.pdf` | `Chen_2024_DRLAutonomousCarPathPlanningSurvey.pdf` | 898257 | `99c7a8599fde7fde22631d2f2e6229f0e356c548a263a86929232bf6854a4cdb` | 29 | Survey | Supporting | Verified (arXiv:2404.00340v1) |
| 16 | `Deep Reinforcement Learning Reward Function Design for Autonomous Driving in Lane-Free Traffic.pdf` | `Karalakou_2023_DRLRewardLaneFreeTraffic.pdf` | 937282 | `281a2db4b8fab4e93e87665ddb7270a22146309be0903a84ada0bfa888ea0349` | 28 | Empirical | Supporting | Verified (Systems 11(3); DOI) |
| 17 | `Deep Reinforcement Learning for Autonomous Driving in Amazon Web Services DeepRacer.pdf` | `Petryshyn_2024_DRLAWSDeepRacer.pdf` | 1130633 | `609bb0584ecbe223e567ccc596041c8b07d3336738994ef3dfa14998185d2f79` | 24 | Empirical | Supporting | Verified (Information 15(2); DOI) |
| 18 | `Deep Reinforcement Learning for Autonomous Driving_ A Survey.pdf` | `Kiran_2021_DRLAutonomousDrivingSurvey.pdf` | 428927 | `d827c25096496b112a6ff62ba184370d594d99123850b181579b1f474cc9fd8f` | 18 | Survey | Supporting | Verified (arXiv:2002.00444v2; IEEE TITS [VERIFY]) |
| 19 | `Deep Reinforcement Learning-Based Multi-Agent System with Advanced Actor-Critic Framework for Complex Environment.pdf` | `Cui_2025_DRLMultiAgentActorCritic.pdf` | 820018 | `9ceb50a91a341e126a77d1202d3ad3bacc0860c62fd3d93bce3f205ab44da42f` | 22 | Empirical | Peripheral | Verified (Mathematics 13(5); DOI) |
| 20 | `Deep Reinforcement and IL for Autonomous Driving_ A Review in the CARLA Simulation Environment.pdf` | `Czechowski_2025_DRLILCARLAReview.pdf` | 487563 | `d12510fa79cc785b03c2a19d06bf59b5fae459f137d32b5771a706423306ae31` | 25 | Survey | Supporting | Verified (Applied Sciences 15(16); DOI) |
| 21 | `Deep reinforcement learning and Bayesian optimization based OpAmp design across the CMOS process space.pdf` | `Papageorgiou_2025_DRLBayesianOptOpAmp.pdf` | 948254 | `a6d8ad1b14c129b825fe185a9bb4636c0b479d3e6e178c215bfb1b4c90e46013` | 9 | Empirical | Peripheral | Verified (AEUE 192; DOI) |
| 22 | `Deep reinforcement learning and reward shaping based eco-driving control for automated HEVs among signalized intersectio.pdf` | `Li_2022_DRLRewardShapingEcoDrivingHEV.pdf` | 2413400 | `d00547232099a51e23dc6ac2e69cfba611bd284ab489ac5a1a5351c75e4e5f45` | 17 | Empirical | Supporting | Verified (Energy 251; DOI) |
| 23 | `Deep reinforcement learning that matters.pdf` | `Henderson_2018_DeepRLThatMatters.pdf` | 1818622 | `ce754256773450166ea6b5e7fb86ef8c816324edb8d455dc9c8a6a211494b806` | 8 | Empirical / Methodology | Core | Verified (AAAI-18, 8 pp.; pages [VERIFY]) |
| 24 | `Dynamic Potential-Based Reward Shaping.pdf` | `Devlin_2012_DynamicPBRS.pdf` | 401992 | `6a600cc3cf5936c89b97d275a063c29ab442c8dd77ccd4a7d28723cee17212ac` | 9 | Theoretical / Empirical | Core | Verified (AAMAS 2012, pp. 433-440) |
| 25 | `Efficient Potential-based Exploration in Reinforcement Learning using Inverse Dynamic Bisimulation Metric.pdf` | `Wang_2023_PotentialBasedExplorationIDBM.pdf` | 400833 | `f8018e2312e90d11b6a10fb09a0d1ad763fd17bab01f585d7131f26380d9dc9f` | 12 | Theoretical / Empirical | Supporting | Verified (NeurIPS 2023; pages/DOI [VERIFY]) |
| 26 | `Empirical Design in Reinforcement Learning.pdf` | `Patterson_2024_EmpiricalDesignRL.pdf` | 2047693 | `47dd27bae17516cbd15bedc9eb97366f1dfc80f26b700ef4d5887327a0b15428` | 63 | Methodology | Core | Verified (JMLR 25, pp. 1-63) |
| 27 | `Equivalence Between Policy Gradients and Soft Q-Learning.pdf` | `Schulman_2018_EquivalencePolicyGradientsSoftQ.pdf` | 677119 | `039aa4c738695eecddf7cad7adc22f73cbc04422eb281bea2a5ab38a96a82d30` | 15 | Theoretical | Supporting | Verified (arXiv:1704.06440v4) |
| 28 | `Evaluating the Performance of Reinforcement Learning Algorithms.pdf` | `Jordan_2020_EvaluatingPerformanceRL.pdf` | 347412 | `bac6822ee3e3179f865f51c616faf7f823daa24ae4d1d8d0d51cdfb7d0fb61b1` | 12 | Methodology | Supporting | Verified (ICML 2020, PMLR 119) |
| 29 | `Exploring Decision Transformer for Highway AutomatedDriving.pdf` | `Forneris_2024_DecisionTransformerHighway.pdf` | 235447 | `adf238084bf6c3b6216a9595ffb35dd35bc2523cfca7fcb3d5bad37db234e443` | 8 | Empirical | Supporting | Partial (venue/year [VERIFY]; pre-print/conf PDF) |
| 30 | `Exploring Deep Q-Network for Autonomous DrivingSimulation Across Different Driving Modes.pdf` | `Setiawan_2024_DQNAutonomousDrivingModes.pdf` | 397124 | `90d757931e70242604e794d60736d38a465755f5f241c583cd376a323fd0f266` | 11 | Empirical | Core | Verified (JFAIT 1(3); DOI) |
| 31 | `Generalization in Deep Reinforcement Learning for Robotic Navigation by Reward Shaping.pdf` | `Miranda_2023_GeneralizationRoboticNavRewardShaping.pdf` | 651031 | `0909bc7a6ae2f08e3ecb9abde7f1159a521ee54bc5bce6c3d093471b4fb7bbe0` | 17 | Empirical | Peripheral | Verified (arXiv:2209.14271v2) |
| 32 | `Generating and Evolving Reward Functions for Highway Driving with Large Language Models.pdf` | `Han_2024_LLMRewardFunctionsHighway.pdf` | 342673 | `9a57ace18f7d43559c1b29ccf2831598bf9f3b84dcba004a23e5746f790531db` | 7 | Empirical | Supporting | Verified (arXiv:2406.10540v1) |
| 33 | `Gymnasium for Causal Imitation Learning.pdf` | `Tagor_2025_GymnasiumCausalImitation.pdf` | 963705 | `6a637bb9ae2a723fdb8e3c8f7f5ba3a4db33f16247e70b6e16180b204d89befd` | 15 | Framework / Empirical | Supporting | Verified (Columbia Univ. preprint; venue [VERIFY]) |
| 34 | `Implementation Matters in Deep Policy Gradients.pdf` | **REMOVED DUPLICATE** of `Henderson_2018_DeepRLThatMatters.pdf` | 1818622 | `ce754256773450166ea6b5e7fb86ef8c816324edb8d455dc9c8a6a211494b806` | 8 | Duplicate | Removed (exact/near duplicate) |
| 35 | `LA-RL_ Language Action-guided Reinforcement Learning with Safety Guarantees for Autonomous Highway Driving.pdf` | `Shu_2025_LARLSafetyHighwayDriving.pdf` | 707613 | `2bbab3e3630b46e778f7da74447c09f8cdf9debbd54e070eee2a9f3cd2ba54d5` | 11 | Empirical | Supporting | Verified (arXiv:2512.05686v1; IEEE TVT header) |
| 36 | `Lane Change Decision Planning for Vehicles Based on Reinforcement Learning.pdf` | `Liu_2026_LaneChangeDecisionPlanningRL.pdf` | 734773 | `ccb517c61f1e37eaa6fd8a420501aab6763e5e51704d59eb8cf20501f2ee44f1` | 69 | Thesis / Empirical | Core | Verified (TU Dresden Masterarbeit, Jan 2026) |
| 37 | `Open RL Benchmark_ Comprehensive Tracked Experiments for Reinforcement Learning.pdf` | `Huang_2024_OpenRLBenchmark.pdf` | 15711013 | `a1f51d5f36eb853feea24912aa94821eb0881c10b7ec33bec44cc51110aae13f` | 25 | Benchmark / Framework | Supporting | Verified (arXiv:2402.03046v1) |
| 38 | `Optimal Reward Shaping_ Autonomous Car Parking Case Study.pdf` | `Ozkaya_2026_OptimalRewardShapingParking.pdf` | 381061 | `e7b4282f27e0ed065170401ec66f36f6cf698c8553255a9fa94a02037a8e704a` | 23 | Empirical | Core | Verified (arXiv:2607.23617v1) |
| 39 | `Optuna_ A Next-generation Hyperparameter Optimization.pdf` | `Akiba_2019_OptunaHPOFramework.pdf` | 1378913 | `df942e91b0646c27f900d1e20a4e6fdf4ca3e4234ab03f7560715e809fc1adb9` | 9 | Framework | Core | Verified (KDD 2019; DOI 10.1145/3292500.3330701) |
| 40 | `Path Planning in Sparse Reward Environments_ A DQN Approach with Adaptive Reward Shaping and Curriculum Learning.pdf` | `Yang_2026_DQNAdaptiveRewardShapingCurriculum.pdf` | 509097 | `73b54562fad0725b35d7c7d830b49f4cac9a85e38f1219adef3a7c2aa0a56858` | 17 | Empirical | Supporting | Verified (Algorithms 19(1); DOI) |
| 41 | `Policy invariant explicit shaping_ an efficient alternative to reward shaping.pdf` | `Behboudian_2022_PolicyInvariantExplicitShaping.pdf` | 681883 | `8e298992af0ff4ac590141fd82717336003ed21a54d12a92f67c3401e3d1b187` | 14 | Theoretical / Empirical | Supporting | Verified (Neural Comput. Appl. 34; DOI) |
| 42 | `Potential-Based Intrinsic Motivation_ Preserving Optimality With Complex, Non-Markovian Shaping Rewards.pdf` | `Forbes_2024b_PotentialBasedIntrinsicMotivation.pdf` | 953226 | `202795e41e1f08d54fb39128ef1f0f1b6959faa4ec04b0e740a4b30db80bd049` | 37 | Theoretical / Empirical | Supporting | Verified (arXiv:2410.12197v1; extended version) |
| 43 | `Potential-Based Reward Shaping For Intrinsic Motivation.pdf` | `Forbes_2024a_PBRSIntrinsicMotivation.pdf` | 418761 | `82919a2e2f0f46c1649f8571e6e3a65d0cc06383edb31244926c083df5780046` | 11 | Theoretical / Empirical | Supporting | Verified (AAMAS 2024 / arXiv:2402.07411v1) |
| 44 | `Potential-Based Shaping and Q-Value Initialization are Equivalent.pdf` | `Wiewiora_2003_PBRSQValueInitialization.pdf` | 121364 | `25f7af0c28ffc56c00bbfe12dcdc0d5dac56c4e7efa8a6f2a4086bdfbcd91b7a` | 4 | Theoretical | Core | Verified (JAIR 19, pp. 205-208) |
| 45 | `Proximal Policy Optimization-guided novelty-aware multi-strategy particle swarm optimization for adaptive traffic signal optimization.pdf` | `Manikandan_2026_PPOPSOAdaptiveTrafficSignal.pdf` | 942501 | `6e0cb557ef74aaca54e8b4af65ed5238af871517cbaec80beb0dce28189867ee` | 27 | Empirical | Peripheral | Verified (Frontiers in AI 9; DOI) |
| 46 | `RLRom: Monitoring and Training Reinforcement Learning\nAgents using Signal Temporal Logic.pdf` | `GomezRuiz_2025_RLRomSignalTemporalLogic.pdf` | 1082301 | `f8b5aef9cf600c786b5d55b6a27dbf9d6e0942e120bc8cf75a949285c145924f` | 8 | Framework / Empirical | Supporting | Verified (OVERLAY 2025 / HAL hal-05365980v1) |
| 47 | `RLRom_ Monitoring and Training Reinforcement Learning Agents using Signal Temporal Logic.pdf` | **REMOVED DUPLICATE** of `GomezRuiz_2025_RLRomSignalTemporalLogic.pdf` | 349358 | `7e66aaaac499a3a932ae079607e0ac47571fa0fb18e7eb75e4e743cca9adcbee` | 8 | Duplicate | Removed (exact/near duplicate) |
| 48 | `Reinforcement Learning Approach forHighway Lane-Changing_ PPO-BasedStrategy Design.pdf` | `Ma_2025_PPOStrategyHighwayLaneChanging.pdf` | 501490 | `a1b80a7cc0f4ec104515c02cc0664f03b6e9412e0bd4d00b30d22f17a3bb1141` | 8 | Empirical (Preprint) | Supporting | Verified (Preprints.org non-peer-reviewed; DOI) |
| 49 | `Reinforcement Learning an Intorduction.pdf` | `Sutton_2016_RLIntroduction2ndEdDraft.pdf` | 10029704 | `94b195c3d5f73878039453d8fc771494df0c140fd6978fd0c6d29178a56023b5` | 455 | Textbook (Draft) | Core | Verified (2016 2nd-ed draft; final 2018 print [VERIFY]) |
| 50 | `Reinforcement Learning for Drone Control_ Lessons from Hyperparameter Optimization.pdf` | `Ito_2026_RLDroneControlHPO.pdf` | 145479 | `efca59b91de8bb0eacea206461c22a9ddad1c52bec63037a22029c751b9853c1` | 8 | Empirical | Core | Partial (WCCI/IJCNN 2026 [VERIFY]; PDF lacks header) |
| 51 | `Reinforcement learning in building controls_ A comparative study of algorithms considering model availability and policy representation.pdf` | `Wu_2024_RLBuildingControlsComparative.pdf` | 930283 | `4083c07abef0d1112a7a660c194f45a4552c7771acdd8f3bc474c033cdc5feac` | 16 | Empirical | Peripheral | Verified (J. Building Eng. 90; DOI) |
| 52 | `Reward Shaping in Episodic Reinforcement Learning.pdf` | `Grzes_2017_RewardShapingEpisodicRL.pdf` | 428455 | `5d87164e3adfcdc81254789edb8371a38898407b927b11036a4999841a1ed923` | 10 | Theoretical | Core | Verified (AAMAS 2017, pp. 565-573; DOI [VERIFY]) |
| 53 | `Reward Shaping via Meta-Learning.pdf` | `Zou_2019_RewardShapingMetaLearning.pdf` | 279915 | `5e579be3bedf668f8253fb0d5c183e4c2365bd773d2fc589fc7f9735caec1257` | 12 | Theoretical / Empirical | Supporting | Verified (arXiv:1901.09330v1) |
| 54 | `Reward shaping in DRL_ A novel framework for adaptive resourcemanagement in dynamic environments.pdf` | `Chahoud_2025_RewardShapingResourceManagement.pdf` | 1075115 | `ccc875246cc50072c829773e0ee4904d47f4feb48807c4441bdeeb13d5fa7945` | 19 | Empirical | Peripheral | Verified (Information Sciences 715; DOI) |
| 55 | `Reward shaping to improve the performance of deep reinforcement learning in perishable inventory management.pdf` | `DeMoor_2022_PBRSPerishableInventoryDQN.pdf` | 558925 | `54eb395100b57476226e5cb5c43c7548aaa51f6fe2a34936ca9712fbd386d2a4` | 27 | Empirical | Supporting | Partial (EJOR 2022 [VERIFY] vol/pages/DOI) |
| 56 | `Risk-Aware Proximal Policy Optimization for Time-Series Options Trading.pdf` | `Noor_2025_RiskAwarePPOOptionsTrading.pdf` | 530996 | `92042f7083b99b9337296e627c22509d556a3cd8bebf85255bfdc6b4834e2223` | 19 | Empirical | Peripheral | Verified (Multiagent and Grid Systems 21(3-4); DOI) |
| 57 | `Risk-Sensitive Distributional Proximal Policy Optimization for Safe Highway Lane-Change Decision-Making.pdf` | `Ye_2026_RiskSensitiveDistributionalPPOHighway.pdf` | 1297828 | `09408da69ebdff121937727da85d4e99be95d1453b91d0af2e31dd942b6b0af6` | 23 | Empirical | Core | Verified (Applied Sciences 16(12); DOI) |
| 58 | `URLB_ Unsupervised Reinforcement Learning Benchmark.pdf` | `Laskin_2021_URLBUnsupervisedRLBenchmark.pdf` | 516622 | `0f87ea2aefab45e9d10934b3be116a761857b6252b0b6bb93c4df97a2e930d11` | 24 | Benchmark | Peripheral | Verified (arXiv:2110.15191v1) |
| 59 | `Uncertainity and Noise Aware Decision Making for\nAutonomous Vehicles - A Bayesian Approach.pdf` | `Sachdeva_2024_UncertaintyNoiseAwareAV.pdf` | 1276456 | `9af519fd63feeb3f09a0f64c453e39fe6dddeb25a5983c487a31c42ae0559d99` | 11 | Empirical (Preprint) | Supporting | Verified (TechRxiv preprint; DOI) |
| 60 | `Uncertainity and Noise Aware Decision Making for Autonomous Vehicles - A Bayesian Approach.pdf` | **REMOVED DUPLICATE** of `Sachdeva_2024_UncertaintyNoiseAwareAV.pdf` | 496075 | `dd20bf0eaff7d28b8ee5fecd6bd0d508e731cb0d3b6bb7fc7c305c3c2438ea41` | 11 | Duplicate | Removed (exact/near duplicate) |
| 61 | `VIRAL: VISION-GROUNDED INTEGRATION\nFOR REWARD DESIGN AND LEARNING.pdf` | `CuzinRambaud_2025_VIRALVisionGroundedReward.pdf` | 908158 | `0dc7569a6b2aba899335fb90b489549c11114d490e30705be2720af7540f5a87` | 7 | Empirical / Method | Supporting | Verified (arXiv:2505.22092v3) |
| 62 | `VIRAL_ VISION-GROUNDED INTEGRATION FOR REWARD DESIGN AND LEARNING.pdf` | **REMOVED DUPLICATE** of `CuzinRambaud_2025_VIRALVisionGroundedReward.pdf` | 193130 | `4624afe660c0dc81b80cac86c0bc4ad8c40db9972e1ce666f73008c591037e34` | 7 | Duplicate | Removed (exact/near duplicate) |
| 63 | `What matters for on-policy deep actor-critic methods a large-scale study.pdf` | `Andrychowicz_2021_WhatMattersOnPolicyActorCritic.pdf` | 319939 | `3ef03d8a46669f96479528ffa92aa32a34df4bbf766ae3acca48dfa40b53af7a` | 10 | Empirical | Core | Verified (ICLR 2021; DOI/pages [VERIFY]) |
| 64 | `a-comparative-study-of-deep-reinforcement.pdf` | `DeLaFuente_2024_ComparativeDQNPPOA2C.pdf` | 315758 | `7f613c40ec30073ba48e9d59cb09af169f16d3d74b02ba9557679225cf88ca60` | 8 | Empirical | Supporting | Verified (arXiv:2407.14151v1; placeholder DOI ignored) |
| 65 | `a-practitioners-guide-to-multi-turn-agenticreinforcement-learning.pdf` | `Wang_2025_MultiTurnAgenticRLGuide.pdf` | 1904395 | `1e5f860fb137835141f9155d04fc40d17f46e15a92c5865cbc13b85488487726` | 20 | Empirical | Peripheral | Verified (arXiv:2510.01132v2) |
| 66 | `a-survey-on-simulators-for-testing-self-driving-cars.pdf` | `Kaur_2021_SurveySimulatorsSelfDriving.pdf` | 120981 | `681ee8a7abce998fab93949014f70d146f53030956c62223af62174c2ab02b61` | 10 | Survey | Supporting | Verified (arXiv:2101.05337v1) |
| 67 | `a2c-is-a-special-case-of-ppo.pdf` | `Huang_2022_A2CSpecialCaseOfPPO.pdf` | 171194 | `b6c246df5071b05ebe86b2b14782ea4c7ca797be60fdfbbfaeb22f9c6b6d07bb` | 4 | Theoretical / Empirical | Core | Verified (arXiv:2205.09123v1; IEEE CoG 2022 [VERIFY]) |
| 68 | `accounting-for-variance-in-machine-learning-benchmarks.pdf` | `Bouthillier_2021_AccountingForVarianceMLBenchmarks.pdf` | 626460 | `109f0bb3a81535dfa88a0e6bf3759813a8072cf6c22b589058183e74070d2b42` | 23 | Methodology / Empirical | Core | Verified (arXiv:2103.03098v1; MLSys 2021 [VERIFY]) |
| 69 | `acme-a-research-framework-for-distributed-reinforcement-learning.pdf` | `Hoffman_2022_AcmeDistributedRLFramework.pdf` | 899842 | `4641e35cad9e973fb9b61bfae40b16705e8dc9b1d5ba7f8a84b84077ec85af37` | 36 | Framework | Peripheral | Verified (arXiv:2006.00979v2) |
| 70 | `adastop-adaptive-statistical-testing-for-sound-comparisons.pdf` | `Mathieu_2024_AdaStopAdaptiveStatisticalTesting.pdf` | 749862 | `088807563726903a5bd341b6b2e25f27ca0ebd53b3a865de63b5732a5c9e53fc` | 38 | Methodology | Core | Verified (arXiv:2306.10882v3; TMLR under review) |
| 71 | `ai-safety-gridworlds.pdf` | `Leike_2017_AISafetyGridworlds.pdf` | 1487058 | `4c5b856b0a5bcdac7a45a6c99dfd72c2d174da4e128a4a5d1a2cf1b421496701` | 20 | Benchmark / Empirical | Supporting | Verified (arXiv:1711.09883v2) |
| 72 | `arlbench-flexible-and-efficient-benchmarking-for.pdf` | `Becktepe_2026_ARLBenchHPORL.pdf` | 1367627 | `cd7c944aa63166c95f8cebe8a403b967535d758b23468466b39a6b63d4b2df4f` | 41 | Benchmark / Empirical | Core | Verified (DMLR 2026 / arXiv:2409.18827v2) |
| 73 | `asynchronous-methods-for-deep-reinforcement-learning.pdf` | `Mnih_2016_AsynchronousMethodsDRL.pdf` | 738532 | `eee134607f909c0e67408b09e5968d91b87232716851137255beb7451b6baabb` | 19 | Empirical / Method | Supporting | Verified (arXiv:1602.01783v2; ICML 2016 [VERIFY]) |
| 74 | `behavior-alignment-via.pdf` | `Gupta_2023_BehaviorAlignmentRewardOptimization.pdf` | 807000 | `500ae148a57d3583c0fa1bd44daca101974a76bcc356a588fa2db00cf69c374c` | 33 | Theoretical / Empirical | Core | Verified (arXiv:2310.19007v2) |
| 75 | `bohb-robust-and-efficient-hyperparameter-optimization-at-scale.pdf` | `Falkner_2018_BOHBHyperparameterOptimization.pdf` | 438335 | `cbfa472b9c4bc7bc0b9d4aa7afd7a74288268cc9fd9669b946bd734f638ff1f6` | 10 | Method / Empirical | Supporting | Verified (ICML 2018, PMLR 80, pp. 1437-1446) |
| 76 | `bootstrapped-reward-shaping.pdf` | `Adamczyk_2025_BootstrappedRewardShaping.pdf` | 426048 | `6024824e491139270940944bcd404926c50ea35a6b36750b771c2c26482484e6` | 9 | Empirical / Method | Supporting | Verified (AAAI-25; pages 15302-15310; DOI [VERIFY]) |
| 77 | `carl-learning-scalable-planning.pdf` | `Jaeger_2025_CaRLScalablePlanningSimpleRewards.pdf` | 791662 | `632027ae98c2897e5f40617b4810429ae58282d2dee28150747b7d58fe67810d` | 38 | Empirical | Core | Verified (arXiv:2504.17838v3) |
| 78 | `comparing-the-performance-of-ppo-and-dqn-algorithms-in-different-gameenvironments-using-a-reinforcement-learning-approach.pdf` | `Yildiz_2026_ComparingPPODQNGameEnvs.pdf` | 1060426 | `f57a6f9548ead0f0f84c79b07f45b650b215d2e11eefaf1fd0d5a0630a7366d0` | 20 | Empirical | Supporting | Verified (JISE 10(1), pp. 138-157; DOI) |
| 79 | `comprehensive-overview-of-reward-engineering.pdf` | `Ibrahim_2024_ComprehensiveOverviewRewardEngineering.pdf` | 1343208 | `d730ef36ef10f1358fc6b8d0415616a8788fbf8a80c07c8eb1a5a05a7e4a1476` | 28 | Survey | Core | Verified (IEEE Access 12; DOI) |
| 80 | `correlated-proxies-a-new-definition-and-improved-mitigation-for-reward-hacking.pdf` | `Laidlaw_2025_CorrelatedProxiesRewardHacking.pdf` | 663941 | `49f24190015bb5ed1736e4bf625700b383b1bdb945c70279c448146e0faf060f` | 43 | Theoretical / Empirical | Supporting | Verified (ICLR 2025 / arXiv:2403.03185v4) |
| 81 | `curiosity-driven-exploration-by-self-supervised-prediction.pdf` | `Pathak_2017_CuriosityDrivenExploration.pdf` | 848893 | `904afd6ea0838044ef96c31c6f80e86fa7f42936ed0e6a0eb095fa3458935412` | 12 | Empirical / Method | Supporting | Verified (arXiv:1705.05363v1) |
| 82 | `deep-reinforcement-learning-at-the-edge-of-the.pdf` | `Agarwal_2021_DRLEdgeStatisticalPrecipice.pdf` | 2845260 | `2d5e41debb4da78e24a61c7a5be16797d0d043338d477f436bc1d911b4a38da6` | 28 | Methodology / Empirical | Core | Verified (arXiv:2108.13264v4; NeurIPS 2021 venue [VERIFY]) |
| 83 | `development-of-deep-learning-based-autonomous-agents-for-low-speed-maneuvering-in-unity.pdf` | `Berta_2024_DRLLowSpeedManeuveringUnity.pdf` | 1782219 | `6eb363249f117187ca9c1c2de61a40f384fc21485497df1051e29a95f2279473` | 16 | Empirical | Supporting | Verified (JICV 7(3); DOI) |
| 84 | `effective-reward-specification-in-deep-reinforcement-learning.pdf` | `Roy_2024_EffectiveRewardSpecificationDRL.pdf` | 5628247 | `495de3a66b474c196c1b66e8d34d6df160468f7c14563bc5874b8e8e9c03fe96` | 203 | Thesis / Method | Core | Verified (Polytechnique Montreal PhD / arXiv:2412.07177v1) |
| 85 | `from-sparse-to-dense-toddler-inspired-reward-transition-in-goal-oriented-reinforcement-learning.pdf` | `Park_2025_SparseToDenseRewardTransition.pdf` | 1773817 | `4f5fe98f1e99ce48be4fb3f1ca3a230c2c21c2ef5788687a7c4a945c57772eb1` | 36 | Empirical | Supporting | Verified (arXiv:2501.17842v1) |
| 86 | `gymnasium-a-standardized-interface-for.pdf` | `Kwiatkowski_2025_GymnasiumStandardInterface.pdf` | 308753 | `03686e752d4fa2294aa8fd17518b4ff2d19c87f124ecf9d93e04cfdde8f822b4` | 14 | Framework | Core | Verified (NeurIPS 2025 / arXiv:2407.17032v4) |
| 87 | `highway-environment-model-for-reinforcement-learning.pdf` | `Becsi_2018_HighwayEnvironmentModelRL.pdf` | 352002 | `7e02cde316d185db5e6ce4dda86dcba91b348794a541d4ea0576c64e81f551f8` | 6 | Framework / Empirical | Supporting | Verified (IFAC-PapersOnLine 51(22); DOI) |
| 88 | `hindsight-experience-replay.pdf` | `Andrychowicz_2018_HindsightExperienceReplay.pdf` | 258577 | `042507746cf054fce2cdd2b26852dbf80a49bfbbcba5457e612e99c54b192462` | 15 | Empirical / Method | Supporting | Verified (arXiv:1707.01495v3; NeurIPS 2017 venue [VERIFY]) |
| 89 | `how-many-random-seeds-statistical-power.pdf` | `Colas_2018_HowManyRandomSeedsDRL.pdf` | 463136 | `9f3b8260352786e62307e3c231110017088cdb89d2054710e491c9bc00eaaba2` | 20 | Methodology | Core | Verified (arXiv:1806.08295v2) |
| 90 | `hprs-hierarchical-potential-based-reward-shaping-from-task-specifications.pdf` | `Berducci_2025_HierarchicalPBRS.pdf` | 2331661 | `3c61fa4c772a4ec5e61243883d52f164314aeb63c56198d93dee4ec633bb0366` | 23 | Theoretical / Empirical | Core | Verified (Front. Robot. AI 11; DOI) |
| 91 | `human-level-control-through-deep-reinforcementlearning.pdf` | `Mnih_2015_HumanLevelControlDRL.pdf` | 1565822 | `034e7e2a069fb19f7ee05043836fb212f49d652ac9e7debf096dbcfc679a9d9d` | 13 | Empirical / Method | Core | Verified (Nature 518(7540); DOI) |
| 92 | `hyperparameters-in-reinforcement-learning-and-how-to-tune-them.pdf` | `Eimer_2023_HyperparametersRLHowToTune.pdf` | 2718069 | `f6ca2925c37b0ee7a9b017198020e284d8e0c2e1b113869f7959f64fa6069127` | 46 | Empirical / Methodology | Core | Verified (arXiv:2306.01324v1; ICML 2023 [VERIFY]) |
| 93 | `improving-reproducibility-in-machine-learning-research.pdf` | `Pineau_2020_ImprovingReproducibilityML.pdf` | 717752 | `3e3273a59d333428308b6733238efa3dd9b0b209a09123dfb6fa74f02ce3d8d2` | 22 | Methodology | Core | Verified (arXiv:2003.12206v4; JMLR 2021 [VERIFY]) |
| 94 | `improving-the-effectiveness-of-potential-based-reward-shaping.pdf` | `Muller_2025_ImprovingEffectivenessPBRS.pdf` | 365872 | `decb95ff3fa5c50d31350b27364ef3bc6517fbaddfd27f697b0a8efe54765d2f` | 9 | Theoretical / Empirical | Core | Verified (arXiv:2502.01307v1) |
| 95 | `playing-atari-with-deep-reinforcement-learning.pdf` | `Mnih_2013_PlayingAtariDRL.pdf` | 190009 | `c5986040f595c5838f5f665420827f30c9deef2b074c53af1e6a6250f98ef871` | 9 | Empirical / Method | Core | Verified (arXiv:1312.5602v1) |
| 96 | `pokerl-reinforcement-learning-for-pok-emon-red.pdf` | `Mudireddy_2026_PokeRLPokemonRed.pdf` | 289936 | `3985e71e4afa54668db786a4f0ab943b0af62194ac6db04a90542d3450ff2de0` | 7 | Empirical | Peripheral | Verified (arXiv:2604.10812v1) |
| 97 | `policy-invariance-under-rewards-transformation-theory-and-application-to-reward-shaping.pdf` | `Ng_1999_PolicyInvarianceRewardShaping.pdf` | 211894 | `e83f9d13b8c5415d78a187a0b9000c5ab6aa90f3029d5c957f5c46caaabed207` | 10 | Theoretical | Core | Verified visually (ICML 1999, pp. 278-287; no ToUnicode CMap) |
| 98 | `predictive-risk-aware-reinforcement-learning-for-autonomous-vehicles-using-safety-potential.pdf` | `Choi_2025_PredictiveRiskAwareSafetyPotential.pdf` | 1129140 | `285e4f7646bffce6a2df1ff62168b208636d1b3c53bbd466ce3cf16029ae0301` | 19 | Empirical | Core | Verified (Electronics 14(22); DOI) |
| 99 | `proximal-policy-optimization-algorithms.pdf` | `Schulman_2017_PPOAlgorithms.pdf` | 2496960 | `5a042a3dca2df288d964e0dfa3412e22ab30e126782f42f6643be39a3dadf5d5` | 12 | Theoretical / Empirical | Core | Verified (arXiv:1707.06347v2) |
| 100 | `reinforcement-learning-an-introduction-excerpt.pdf` | `Sutton_1998_RLIntroductionIndexExcerpt.pdf` | 63989 | `a661b019623879a8f028b69f584b1f084aa7d1f37db5ca459158b42377294e44` | 10 | Book Excerpt | Incomplete | Incomplete: Index only (10 pp., no chapter text) |
| 101 | `reinforcement-learning-and-evaluation-for-renal-replacement.pdf` | `Sadikovikj_2025_RLRenalReplacementTherapy.pdf` | 2670487 | `b002f29956dfcc17c244f90938590ce3df9d791ebd55f72bae7cb392cb13a8f3` | 95 | Thesis / Empirical | Peripheral | Verified (TU Wien Master's Thesis, Nov 2025) |
| 102 | `reinforcement-learning-for-scheduling-and-routing-electric-vehicles-charging-and-patrol-scheduling.pdf` | `Ghasemi_2025_RLSchedulingRoutingEVHighway.pdf` | 3499870 | `78d2836e2d93ded23cb2f31244be0d206444dc7d14adf24895f5fa6795bfceb4` | 274 | Thesis / Empirical | Core | Verified (Wilfrid Laurier Univ. M.A.C. Thesis 2025) |
| 103 | `stable-baselines3-reliable-reinforcement-learning.pdf` | `Raffin_2021_StableBaselines3.pdf` | 158156 | `b25128b4affa78991ccf43012cae0bea8b0e356a9a5c571ee685a51f4d0e06e7` | 8 | Framework | Core | Verified (JMLR 22(268), pp. 1-8) |

---


## 2. Bibliography and compact paper records

### 2.1 Full retained paper records (97 papers, alphabetical APA 7th)

#### Abouelazm et al. (2024). Reward functions for RL in autonomous driving [`Abouelazm_2024_RewardFunctionsAutonomousDriving.pdf`]

**APA 7 reference:** Abouelazm, A., Michel, J., & Zöllner, J. M. (2024). A review of reward functions for reinforcement learning in the context of autonomous driving. arXiv:2405.01440v3 (IEEE Intelligent Vehicles Symposium IV 2024/2025 note; DOI [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/2405.01440 (published IEEE IV DOI [VERIFY])

**Classification & relevance tier:** Survey | Core

**Summary (from abstract):** Concise summary from source extract: Autonomous driving tasks combine partially competing goals across safety, comfort, progress, and traffic-rule compliance, making reward function design difficult. The review surveys existing autonomous-driving RL reward formulations, categorizes them into those four objective families, and identifies recurring defects including uncalibrated multi-objective aggregation, context insensitivity, and lack of standardization.

**Research objective:** Categorize autonomous-driving RL reward functions and diagnose why handcrafted multi-objective driving rewards frequently produce unintended or context-insensitive driving behavior.

**Method:** Structured taxonomy and mathematical formulation review of autonomous-driving RL reward functions, discussing conditional vs situational safety rewards, objective scalarization, and finite-state reward transitions such as Reward Machines.

**Main findings:** Prior autonomous-driving rewards commonly sum safety, progress, comfort, and compliance terms with manually tuned weights without transition mechanisms across driving regimes, producing standardization gaps and context-dependent failures.

**Limitations:** Author-noted: Domain-specific terms require manual transition mechanisms across scenarios that remain underdeveloped in autonomous driving. Observed: Conceptual survey without controlled empirical benchmarking across RL algorithms or highway environments.

**Relevance to this thesis:** Establishes why naive additive speed/headway terms alter the driving objective and motivates distinguishing base multi-objective reward engineering from policy-invariant PBRS.

**Evidence notes:** Extracted pages 1-8 (`arXiv:2405.01440v3` header, Abstract, Section IV taxonomy, Section on Reward Machines).

#### Adamczyk et al. (2025). Bootstrapped reward shaping [`Adamczyk_2025_BootstrappedRewardShaping.pdf`]

**APA 7 reference:** Adamczyk, J., Makarenko, V., Tiomkin, S., & Kulkarni, R. V. (2025). Bootstrapped reward shaping. *Proceedings of the AAAI Conference on Artificial Intelligence*, *39* [VERIFY], 15302-15310 (DOI [VERIFY]).

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Empirical / Method | Supporting

**Summary (from abstract):** Concise summary from source extract: PBRS accelerates learning when good state potentials are known, such as Manhattan distance in simple gridworlds, yet designing potentials for complex tasks creates a circular dependency on near-optimal value knowledge. The paper proposes Bootstrapped Reward Shaping (BSRS), which uses the agent's current state-value estimate as the PBRS potential during single-task training.

**Research objective:** Remove the need for prior task-specific value or heuristic knowledge in single-task PBRS by bootstrapping potentials from the agent's own learned value estimates.

**Method:** Theoretical and empirical evaluation of BSRS, dynamically updating $\Phi(s)$ with the agent's evolving value function $V^{(n)}(s)$ across RL benchmarks.

**Main findings:** Bootstrapped potentials leverage improving value estimates without external domain heuristics and avoid circular prior-solution assumptions.

**Limitations:** Observed: Uses dynamic evolving potentials rather than fixed domain-derived potentials; transferability to safety-critical discrete highway driving with off-policy vs on-policy updates is not isolated in a fixed vs HPO factorial test.

**Relevance to this thesis:** Clarifies the difference between learned dynamic value potentials and fixed state-potential PBRS over observable traffic kinematics.

**Evidence notes:** Extracted pages 1-9 (`AAAI-25` header, pp. 15302-15310, Method, Bibliography).

#### Agarwal et al. (2021). Deep RL at the edge of the statistical precipice [`Agarwal_2021_DRLEdgeStatisticalPrecipice.pdf`]

**APA 7 reference:** Agarwal, R., Schwarzer, M., Castro, P. S., Courville, A. C., & Bellemare, M. G. (2021). Deep reinforcement learning at the edge of the statistical precipice. arXiv:2108.13264v4 (NeurIPS 2021 [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/2108.13264

**Classification & relevance tier:** Methodology / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Computationally expensive deep RL benchmarks have pushed researchers to evaluate algorithms over small numbers of random seeds and report point estimates such as mean or median return, masking substantial statistical uncertainty. The paper introduces uncertainty-aware evaluation recommendations and the open-source `rliable` statistical framework using stratified bootstrap confidence intervals, performance profiles, and interquartile mean (IQM) aggregation.

**Research objective:** Prevent misleading conclusions from small-sample point estimates in deep RL by establishing statistically grounded interval estimation, robust aggregate metrics, and significance methodology.

**Method:** Large-scale empirical re-analysis of Arcade Learning Environment, Procgen, and DeepMind Control Suite benchmarks using stratified bootstrap confidence intervals (up to 200,000 resamples in rank distributions), IQM, optimality gap, and performance profiles via `rliable`.

**Main findings:** Single point estimates (mean/median) over few seeds exhibit high false-ranking risk and sensitivity to outlier seeds; stratified bootstrap CIs, IQM, and probability-of-improvement metrics yield reliable statistical comparisons.

**Limitations:** Author-noted: Focused predominantly on benchmark suites evaluated per task aggregate rather than single-environment factorial designs. Observed: Bootstrap CIs still depend on obtaining unbiased, independent evaluation rollouts across sufficient random seeds.

**Relevance to this thesis:** Directly anchors the thesis evaluation protocol for comparing E01-E08 across multiple independent random seeds using IQM, stratified bootstrap CIs, and non-parametric inference.

**Evidence notes:** Extracted pages 1-28 (`arXiv:2108.13264v4`, Appendix Figure A.33).

#### Akiba et al. (2019). Optuna: Next-generation HPO framework [`Akiba_2019_OptunaHPOFramework.pdf`]

**APA 7 reference:** Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining (KDD '19)*, 2623-2631 [VERIFY]. https://doi.org/10.1145/3292500.3330701

**DOI / URL:** https://doi.org/10.1145/3292500.3330701

**Classification & relevance tier:** Framework | Core

**Summary (from abstract):** Concise summary from source extract: Existing HPO libraries struggle with dynamic conditional parameter spaces and tight compute budgets. Optuna addresses these gaps via a define-by-run Python API that constructs search spaces dynamically, pairs efficient sampling (such as TPE and CMA-ES) with pruning algorithms (such as Asynchronous Successive Halving), and scales cleanly across distributed workers.

**Research objective:** Provide an open-source, define-by-run HPO architecture integrating efficient sampling and early trial pruning under constrained compute budgets.

**Method:** Systems architecture design and empirical benchmarking against Hyperopt, SMAC, and Random Search across conditional hyperparameter spaces with automated pruners.

**Main findings:** Combining define-by-run dynamic parameter construction with sampler-pruner coordination improves search cost-effectiveness under finite trial budgets relative to static-space frameworks.

**Limitations:** Observed: General-purpose HPO paper; RL-specific pitfalls such as tuning-seed overfitting and intermediate evaluation noise require separate RL-aware experimental controls.

**Relevance to this thesis:** Foundational citation for the Optuna HPO arms (E05-E08) and TPE/pruning trial workflow in `EXPERIMENT.md`.

**Evidence notes:** Extracted pages 1-9 (KDD '19 Applied Data Science Track header, DOI `10.1145/3292500.3330701`, Section 7 Conclusions).

#### Andrychowicz et al. (2018). Hindsight experience replay [`Andrychowicz_2018_HindsightExperienceReplay.pdf`]

**APA 7 reference:** Andrychowicz, M., Wolski, F., Ray, A., Schneider, J., Fong, R., Welinder, P., McGrew, B., Tobin, J., Abbeel, P., & Zaremba, W. (2018). Hindsight experience replay. arXiv:1707.01495v3 (NeurIPS 2017 [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/1707.01495

**Classification & relevance tier:** Empirical / Method | Supporting

**Summary (from abstract):** Concise summary from source extract: Learning from sparse binary rewards is difficult without hand-engineered shaping. Hindsight Experience Replay (HER) enables sample-efficient off-policy learning by relabeling failed trajectories with achieved goals inside the replay buffer, acting as an implicit curriculum across multi-goal robotic manipulation tasks.

**Research objective:** Overcome sparse binary rewards in off-policy RL without manual reward shaping via replay-time goal relabeling.

**Method:** Evaluated HER combined with DQN and DDPG over 5 random seeds on simulated pushing, sliding, and pick-and-place robotic manipulation tasks plus physical robot deployment.

**Main findings:** HER enables DQN and DDPG to learn multi-step manipulation from pure binary completion rewards where vanilla off-policy baselines fail completely.

**Limitations:** Author-noted / Observed: Requires explicit multi-goal task structure and off-policy replay relabeling; does not apply directly to non-goal-conditioned on-policy PPO or non-goal dense traffic tasks.

**Relevance to this thesis:** Contrasts off-policy goal-relabeling alternatives against potential-based reward shaping for mitigating sparse or delayed credit assignment in DQN.

**Evidence notes:** Extracted pages 1-15 (`arXiv:1707.01495v3`, 5 random seeds, Section 6 Conclusions).

#### Andrychowicz et al. (2021). What matters for on-policy deep actor-critic methods [`Andrychowicz_2021_WhatMattersOnPolicyActorCritic.pdf`]

**APA 7 reference:** Andrychowicz, M., Raichuk, A., Stańczyk, P., Orsini, M., Girgin, S., Marinier, R., Hussenot, L., Geist, M., Pietquin, O., Michalski, M., Gelly, S., & Bachem, O. (2021). What matters for on-policy deep actor-critic methods? A large-scale study. *International Conference on Learning Representations (ICLR 2021)* (pages / URL [VERIFY]).

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: State-of-the-art on-policy actor-critic codebases incorporate numerous undocumented low- and high-level implementation decisions that create discrepancies between published equations and empirical outcomes. The authors conduct a large-scale controlled empirical ablation of policy-gradient and actor-critic choices across continuous control tasks.

**Research objective:** Quantify which implementation and optimization choices drive empirical performance in on-policy actor-critic RL (including PPO-style clipping, advantage estimation, value losses, and normalization).

**Method:** Controlled large-scale study testing over 50 implementation and hyperparameter choices across continuous control benchmarks (3 random seeds per fine-grained ablation sweep; GAE vs V-trace, clipped vs MSE value loss, reward/advantage normalization).

**Main findings:** Low-level design details substantially shift performance: GAE $\lambda \approx 0.9$ performed robustly across tasks, whereas PPO-style clipped value loss and Huber loss consistently degraded performance relative to MSE value loss in their tested continuous-control suite.

**Limitations:** Observed: Focused on continuous-control MuJoCo/physics benchmarks rather than discrete highway driving; 3 seeds in inner ablations reflect compute scale trade-offs.

**Relevance to this thesis:** Justifies holding the RL library (`stable-baselines3`) fixed across all runs and explains why PPO's empirical behavior depends strongly on exact implementation settings (clip range, GAE $\lambda$, value loss, advantage normalization).

**Evidence notes:** Extracted pages 1-10 (ICLR 2021 header, p. 6 conclusions on GAE and value loss clipping, 3 random seeds).

#### Becktepe et al. (2026). ARLBench: Flexible benchmarking for HPO in RL [`Becktepe_2026_ARLBenchHPORL.pdf`]

**APA 7 reference:** Becktepe, J., Dierkes, J., Benjamins, C., Mohan, A., Salinas, D., Rajan, R., Hutter, F., Hoos, H. H., Lindauer, M., & Eimer, T. (2026). ARLBench: Flexible and efficient benchmarking for hyperparameter optimization in reinforcement learning. *Journal of Data-centric Machine Learning Research (DMLR)* (arXiv:2409.18827v2).

**DOI / URL:** https://arxiv.org/abs/2409.18827 (GitHub: https://github.com/automl/arlbench)

**Classification & relevance tier:** Benchmark / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Tuning RL hyperparameters is compute-intensive and often evaluated on single domains or algorithms, limiting generalizability. The authors introduce ARLBench, a configurable AutoRL benchmark and large landscape dataset across diverse algorithms and environments enabling rapid HPO comparison even under modest compute budgets.

**Research objective:** Systematically map RL hyperparameter landscapes across algorithms and environments to provide a standardized, compute-accessible AutoRL/HPO benchmark.

**Method:** Executed 4,096 training runs per configuration (accumulating 10,105.34 CPU hours and 32,588.46 GPU hours) with 10 evaluation seeds across multiple RL algorithms and environments, constructing ARLBench and surrogate datasets.

**Main findings:** Hyperparameter landscapes differ dramatically across algorithm-environment pairs, confirming that fixed defaults rarely transfer universally and motivating representative HPO task benchmarking with 10-seed rigor.

**Limitations:** Author-noted / Observed: Benchmark covers canonical Gym/control tasks rather than custom shaped highway simulations; surrogate fidelity depends on the sampled configuration grid.

**Relevance to this thesis:** Directly supports the thesis's claim that DQN and PPO exhibit structurally different hyperparameter sensitivities and validates 10-seed testing and systematic Optuna evaluation rather than relying solely on library defaults.

**Evidence notes:** Extracted pages 1-41 (`DMLR 2026` header, `arXiv:2409.18827v2`, Table 16 runtime totals, 10 seeds).

#### Bécsi et al. (2018). Highway environment model for RL [`Becsi_2018_HighwayEnvironmentModelRL.pdf`]

**APA 7 reference:** Bécsi, T., Aradi, S., Fehér, Á., Szalay, J., & Gáspár, P. (2018). Highway environment model for reinforcement learning. *IFAC-PapersOnLine*, *51*(22), 429-434. https://doi.org/10.1016/j.ifacol.2018.11.596

**DOI / URL:** https://doi.org/10.1016/j.ifacol.2018.11.596

**Classification & relevance tier:** Framework / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: The authors present a microscopic OpenAI Gym-compatible highway simulation model using classical microscopic traffic flow for surrounding vehicles and a rigid kinematic single-track ego model supporting discrete or continuous actions and configurable multi-term reward functions.

**Research objective:** Build a lightweight Gym-compatible microscopic highway simulator suitable for AI-based autonomous driving controller development.

**Method:** Implemented a microscopic highway traffic simulation (separate from Farama `highway-env`) using kinematic bicycle/single-track dynamics, surrounding traffic flow, high-level sensor observations, and RL evaluation tests.

**Main findings:** Microscopic kinematic highway simulation provides a lightweight, modular Gym testbed for highway RL policy training without heavy 3D physics rendering overhead.

**Limitations:** Author-noted: Initial release lacked traffic signs, curves, and ramps. Observed: Separate early simulator implementation from the Farama `highway-env` package used in this thesis.

**Relevance to this thesis:** Contextualizes lightweight 2D kinematic microscopic highway simulation design choices relative to `highway-env`.

**Evidence notes:** Extracted pages 1-6 (`IFAC-PapersOnLine 51-22 (2018) 429-434`, DOI `10.1016/j.ifacol.2018.11.596`).

#### Behboudian et al. (2022). Policy invariant explicit shaping (PIES) [`Behboudian_2022_PolicyInvariantExplicitShaping.pdf`]

**APA 7 reference:** Behboudian, P., Satsangi, Y., Taylor, M. E., Harutyunyan, A., & Bowling, M. (2022). Policy invariant explicit shaping: An efficient alternative to reward shaping. *Neural Computing and Applications*, *34*, 1673-1686. https://doi.org/10.1007/s00521-021-06259-1

**DOI / URL:** https://doi.org/10.1007/s00521-021-06259-1

**Classification & relevance tier:** Theoretical / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Incorporating arbitrary domain advice into RL through reward shaping often fails one of three desiderata: admitting arbitrary advice, preserving optimal policy invariance, or actually accelerating learning. The authors show dynamic potential-based advice (DPBA) breaks invariance while its corrected version slows learning, and introduce Policy Invariant Explicit Shaping (PIES) to modify action selection directly without altering rewards.

**Research objective:** Analyze the failure modes of dynamic advice-based PBRS variants and propose an explicit action-biasing alternative that preserves policy invariance under arbitrary advice.

**Method:** Theoretical policy-invariance proofs comparing DPBA, corrected DPBA, and PIES, followed by empirical validation.

**Main findings:** Corrected dynamic shaping can slow convergence even with good advice, whereas shifting heuristic bias directly into explicit policy/action-selection terms preserves optimal policies while speeding early exploration.

**Limitations:** Observed: PIES modifies the agent's action-selection mechanism directly rather than acting as a pure environment wrapper, making it less algorithm-agnostic across unmodified SB3 DQN/PPO codebases.

**Relevance to this thesis:** Explains why reward shaping interacts differently with value updates vs action selection and clarifies trade-offs between wrapper-level PBRS and algorithmic shaping mechanisms.

**Evidence notes:** Extracted pages 1-14 (`Neural Computing and Applications (2022) 34:1673-1686`, Sections 4-5).

#### Berducci et al. (2025). HPRS: Hierarchical PBRS from task specifications [`Berducci_2025_HierarchicalPBRS.pdf`]

**APA 7 reference:** Berducci, L., Aguilar, E. A., Ničković, D., & Grosu, R. (2025). HPRS: Hierarchical potential-based reward shaping from task specifications. *Frontiers in Robotics and AI*, *11*, 1444188 [VERIFY issue/article format]. https://doi.org/10.3389/frobt.2024.1444188

**DOI / URL:** https://doi.org/10.3389/frobt.2024.1444188

**Classification & relevance tier:** Theoretical / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Autonomous control tasks combine ordered safety, target, and comfort requirements whose naive linear scalarization causes requirement trade-offs and suboptimal behavior. HPRS automatically translates partially ordered specifications into hierarchical safety-gated target and comfort potentials within a PBRS formulation, preserving optimality while accelerating learning across eight robotics and safe-driving benchmarks.

**Research objective:** Enforce strict priority ordering across safety, progress, and comfort specifications inside a provably policy-invariant PBRS framework.

**Method:** Formal translation of formal task specifications $(\Phi, \prec)$ into hierarchical potential-based shaping rewards, tested across 8 continuous-control benchmarks (including Safe Driving) with 10 random seeds against linear-scalarized MORL, logic-based, and engineered baselines.

**Main findings:** Hierarchical potential gating preserves policy optimality and improves comfort and safety compliance compared to naive linear multi-objective reward scalarization over 10-seed experiments.

**Limitations:** Author-noted / Observed: Focuses on continuous-control environments and requires formal requirement hierarchy specification; does not compare discrete off-policy DQN vs on-policy PPO under fixed vs HPO hyperparameter regimes.

**Relevance to this thesis:** Demonstrates both a principled way to structure safety-gated potential functions (relevant if a driving potential encodes headway/speed safety hierarchy) and the pitfalls of unranked additive multi-term rewards.

**Evidence notes:** Extracted pages 1-23 (`Frontiers in Robotics and AI`, published Feb 2025, 10 seeds, Section 5.2.2.1 Safe driving, Section 8).

#### Berta et al. (2024). DRL autonomous agents for low-speed maneuvering in Unity [`Berta_2024_DRLLowSpeedManeuveringUnity.pdf`]

**APA 7 reference:** Berta, R., Lazzaroni, L., Capello, A., Cossu, M., Forneris, L., Pighetti, A., & Bellotti, F. (2024). Development of deep-learning-based autonomous agents for low-speed maneuvering in Unity. *Journal of Intelligent and Connected Vehicles*, *7*(3), 229-244. https://doi.org/10.26599/JICV.2023.9210039

**DOI / URL:** https://doi.org/10.26599/JICV.2023.9210039

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: The authors analyze compute-intensive DRL training for simulated low-speed autonomous driving maneuvers in Unity ML-Agents, finding that decision-period/tick calibration and staged obstacle complexity govern sample requirements (11M steps target reaching, 36.5M single obstacle, 363.5M multi-obstacle generalization).

**Research objective:** Quantify training compute budgets, simulation tick/decision-period sensitivity, and curriculum obstacle generalization in Unity DRL driving agents.

**Method:** Systematic training experiments in Unity ML-Agents with dense/CNN architectures, incrementally introducing obstacles over tens to hundreds of millions of environment steps.

**Main findings:** Simulation step frequency, decision period, and obstacle density dramatically alter sample complexity (up to 363.5M steps), highlighting the computational bottleneck of 3D physics simulators compared to lightweight `highway-env`.

**Limitations:** Author-noted: Unity ML-Agents limits built-in network architectures (no native attention layers) and lacks standardized Gym documentation compared to `highway-env`.

**Relevance to this thesis:** Explains why lightweight vector-state simulators like `highway-env` are critical for running multi-seed factorial + Optuna HPO studies within single-GPU/desktop budgets.

**Evidence notes:** Extracted pages 1-16 (`JICV 2024, 7(3): 229-244`, Section on step counts 11M / 36.5M / 363.5M, highway-env comparison note).

#### Bouthillier et al. (2021). Accounting for variance in machine learning benchmarks [`Bouthillier_2021_AccountingForVarianceMLBenchmarks.pdf`]

**APA 7 reference:** Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Sepah, N., Raff, E., Madan, K., Voleti, V., Kahou, S. E., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. arXiv:2103.03098v1 (MLSys 2021 [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/2103.03098

**Classification & relevance tier:** Methodology / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Empirical benchmarks routinely compare algorithms under uncontrolled variance from data ordering, weight initialization, and ad-hoc hyperparameter choices, producing non-reproducible rankings. Modeling the full stochastic benchmarking pipeline, the authors provide statistical-power and false-positive control procedures across multiple sources of experimental variance.

**Research objective:** Quantify how data sampling, initialization, and HPO variance distort ML benchmark comparisons and specify statistical tests that control Type I and Type II errors.

**Method:** Variance-decomposition modeling of full ML experimental pipelines and formal statistical test design (bounding false positives and estimating statistical power and sample size for $P(A > B)$).

**Main findings:** Controlling only a single noise source (or reporting one hyperparameter setting per method) yields high false-positive rates and low power; valid comparisons require multi-seed/multi-source randomization alongside hyperparameter parity.

**Limitations:** Observed: General supervised/ML benchmarking framework requiring adaptation of sample-size power approximations for temporally correlated RL training trajectories.

**Relevance to this thesis:** Underpins the fairness rationale in `RESEARCH.md` and `EXPERIMENT.md` for separating tuning seeds from evaluation seeds and applying formal variance/power analysis across E01-E08.

**Evidence notes:** Extracted pages 1-23 (`arXiv:2103.03098v1`, Abstract, Methodology, Sections C.1-C.4).

#### Chahoud et al. (2025). Reward shaping in DRL for resource management [`Chahoud_2025_RewardShapingResourceManagement.pdf`]

**APA 7 reference:** Chahoud, M., Mourad, A., Sami, H., Mizouni, R., Otrok, H., Bentahar, J., & Talhi, C. (2025). Reward shaping in DRL: A novel framework for adaptive resource management in dynamic environments. *Information Sciences*, *715*, 122238. https://doi.org/10.1016/j.ins.2025.122238

**DOI / URL:** https://doi.org/10.1016/j.ins.2025.122238

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Proposes a reward-shaping DRL framework for dynamic mobile edge-computing resource allocation evaluated on the Mobile Data Challenge and Shanghai Telecom traces, reporting a 30% convergence-time reduction, 25% return gain, and 35% allocation efficiency gain over unshaped DRL and heuristic baselines.

**Research objective:** Improve DRL convergence speed and allocation efficiency in non-stationary edge computing workloads using adaptive reward shaping.

**Method:** Trace-driven simulation on two real-world telecom datasets comparing shaped DRL against standard DRL and heuristic schedulers.

**Main findings:** Domain-tailored reward shaping accelerates convergence and boosts cumulative reward under shifting non-stationary workloads.

**Limitations:** Author-noted / Observed: Outside the autonomous-driving domain; uses non-PBRS heuristic shaping in edge computing rather than policy-invariant driving potentials.

**Relevance to this thesis:** Peripheral domain-transfer evidence illustrating reward shaping benefits in dynamic settings; flagged peripheral for potential pruning.

**Evidence notes:** Extracted pages 1-19 (`Information Sciences 715 (2025) 122238`, Abstract, Section 6 Conclusion).

#### Chen et al. (2021). Automatic overtaking on two-way roads based on PPO [`Chen_2021_AutomaticOvertakingPPO.pdf`]

**APA 7 reference:** Chen, X., Wei, J., Ren, X., Johansson, K. H., & Wang, X. (2021). Automatic overtaking on two-way roads with vehicle interactions based on Proximal Policy Optimization. *2021 IEEE Intelligent Vehicles Symposium (IV)*, pages [VERIFY]. https://doi.org/10.1109/IV48863.2021.9575954

**DOI / URL:** https://doi.org/10.1109/IV48863.2021.9575954

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Formulates two-way road overtaking around heterogeneous IDM-driven surrounding vehicles as an MDP solved via PPO augmented with a self-attention architecture over 20 random seeds, analyzing how surrounding-vehicle reactions shape learned ego maneuvers.

**Research objective:** Learn safe, human-like overtaking policies in interactive two-way traffic using PPO and self-attention.

**Method:** Custom two-way road microscopic simulator with IDM heterogeneous surrounding traffic, PPO with self-attention trained across 20 random seeds.

**Main findings:** Attention-augmented PPO successfully learns interactive overtaking maneuvers while respecting opposing traffic gaps across heterogeneous IDM drivers.

**Limitations:** Observed: Custom two-way road setup with engineered multi-term rewards and self-attention PPO only; does not compare DQN or test PBRS vs unshaped rewards.

**Relevance to this thesis:** Demonstrates PPO applicability to interactive lane-change/overtaking maneuvers with IDM traffic models similar to `highway-env`, using commendable 20-seed replication.

**Evidence notes:** Extracted pages 1-8 (`IEEE IV 2021`, `10.1109/IV48863.2021.9575954`, 20 random seeds).

#### Chen et al. (2024). DRL in autonomous car path planning and control: Survey [`Chen_2024_DRLAutonomousCarPathPlanningSurvey.pdf`]

**APA 7 reference:** Chen, Y., Ji, C., Cai, Y., Yan, T., & Su, B. (2024). Deep reinforcement learning in autonomous car path planning and control: A survey. arXiv:2404.00340v1.

**DOI / URL:** https://arxiv.org/abs/2404.00340

**Classification & relevance tier:** Survey | Supporting

**Summary (from abstract):** Concise summary from source extract: Reviews DRL methods for autonomous-driving path planning and control, comparing value-based and policy-gradient algorithms, summarizing HPO practices (grid, random, Bayesian optimization, and $\mu$Transfer), and highlighting reward-function fragility across driving scenarios.

**Research objective:** Synthesize algorithmic architectures, hyperparameter tuning workflows, and reward-design bottlenecks in DRL autonomous driving.

**Method:** Literature survey categorizing path-planning and low-level control DRL approaches and reviewing automated HPO and GAE stabilization practices.

**Main findings:** Manual hyperparameter tuning and scenario-specific reward engineering remain major bottlenecks; systematic search (Bayesian optimization/random search) reduces subjective tuning bias.

**Limitations:** Observed: Broad narrative survey without new controlled experiments or specific coverage of potential-based invariance in `highway-env`.

**Relevance to this thesis:** Reinforces the motivation to replace ad-hoc manual parameter tweaks with systematic HPO and standard open-source benchmarks.

**Evidence notes:** Extracted pages 1-29 (`arXiv:2404.00340v1`, Abstract, Conclusions & Limitations).

#### Choi & Kim (2025). Predictive risk-aware RL using safety potential [`Choi_2025_PredictiveRiskAwareSafetyPotential.pdf`]

**APA 7 reference:** Choi, J., & Kim, S. (2025). Predictive risk-aware reinforcement learning for autonomous vehicles using safety potential. *Electronics*, *14*(22), 4446. https://doi.org/10.3390/electronics14224446

**DOI / URL:** https://doi.org/10.3390/electronics14224446

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Conventional distance or Time-to-Collision (TTC) rewards either fail to prevent collisions or trigger overly conservative braking. The authors define a predictive overlap signal called Safety Potential (SP) to shape rewards (plus state augmentation and an inference guard) for a longitudinal SAC agent with Pure Pursuit steering in a CARLA v0.9.14 unsignalized roundabout.

**Research objective:** Address the safety-efficiency trade-off in autonomous driving by replacing naive TTC/distance rewards with a predictive Safety Potential shaping signal.

**Method:** SAC for longitudinal throttle/brake control paired with Pure Pursuit lateral control in CARLA v0.9.14 unsignalized roundabout scenarios, comparing SP-shaped rewards against distance-based and TTC-based rewards under matched settings.

**Main findings:** Predictive Safety Potential outperformed conventional distance and TTC reward surrogates on quantitative safety-efficiency trade-offs and qualitative roundabout driving behavior.

**Limitations:** Author-noted: Action space restricted to longitudinal throttle/brake without learned steering/lane changes; relied on simulator ground-truth non-occluded states; lacked standardized community baselines across multiple algorithms.

**Relevance to this thesis:** Directly informs how highway/vehicle potential functions ($\Phi(s)$ based on forward speed, headway/gap, or predictive risk) can balance safety vs efficiency, while illustrating why predictive vs reactive terms must respect formal PBRS $\gamma \Phi(s') - \Phi(s)$ invariance rather than unshaped additive risk penalties.

**Evidence notes:** Extracted pages 1-19 (`Electronics 2025, 14, 4446`, `10.3390/electronics14224446`, Section 4 Discussion and Conclusions).

#### Colas et al. (2018). How many random seeds? Statistical power analysis [`Colas_2018_HowManyRandomSeedsDRL.pdf`]

**APA 7 reference:** Colas, C., Sigaud, O., & Oudeyer, P.-Y. (2018). How many random seeds? Statistical power analysis in deep reinforcement learning experiments. arXiv:1806.08295v2.

**DOI / URL:** https://arxiv.org/abs/1806.08295

**Classification & relevance tier:** Methodology | Core

**Summary (from abstract):** Concise summary from source extract: Small seed counts in deep RL lead to underpowered comparisons and inflated false-positive rates. This tutorial analyzes Type I/II errors, statistical power, minimum seed-count planning, and assumption violations (non-normality, unequal variances) across Welch's *t*-test and bootstrap confidence interval tests.

**Research objective:** Provide formal statistical power guidelines and sample-size selection rules for deep RL comparative experiments.

**Method:** Analytical power derivation and simulation evaluation of Student's *t*-test, Welch's *t*-test, and bootstrap CI tests across varying effect sizes and seed counts (showing pitfalls of using 5 seeds vs higher-N protocols).

**Main findings:** Standard 3-to-5 seed conventions frequently fail to detect realistic performance differences or underestimate Type I errors when normality/equal-variance assumptions fail; Welch's *t*-test or non-parametric bootstrap tests with empirical sample-size justification are required.

**Limitations:** Observed: Tutorial assumes independent per-seed scalar final metrics; sequential learning-curve comparisons or correlated HPO evaluations need additional controls.

**Relevance to this thesis:** Directly guides minimum seed count planning ($\ge 10$ seeds vs 5 seeds) and statistical test selection (Welch/Mann-Whitney/bootstrap CIs) in `EXPERIMENT.md`.

**Evidence notes:** Extracted pages 1-20 (`arXiv:1806.08295v2`, Sections 2-5, Message 2 statistical test summary).

#### Cui et al. (2025). DRL multi-agent actor-critic in ViZDoom [`Cui_2025_DRLMultiAgentActorCritic.pdf`]

**APA 7 reference:** Cui, Z., Deng, K., Zhang, H., Zha, Z., & Jobaer, S. (2025). Deep reinforcement learning-based multi-agent system with advanced actor-critic framework for complex environment. *Mathematics*, *13*(5), 754. https://doi.org/10.3390/math13050754

**DOI / URL:** https://doi.org/10.3390/math13050754

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Introduces Multi-Agent PPO (MA-PPO) to handle simultaneous multi-command POMDP control under ammunition and time constraints in ViZDoom, reporting a 30.67% convergence improvement over baseline algorithms alongside discount-factor sensitivity sweeps.

**Research objective:** Improve simultaneous action coordination and convergence under POMDP resource constraints in multi-agent game environments.

**Method:** Simulation experiments in ViZDoom comparing MA-PPO with baseline multi-agent actor-critic methods and evaluating discount-factor ($\gamma$) settings.

**Main findings:** MA-PPO improved convergence performance by 30.67% and confirmed strong sensitivity of convergence to $\gamma$ choices.

**Limitations:** Author-noted / Observed: Game-AI ViZDoom multi-agent combat setting unrelated to single-agent highway driving or PBRS.

**Relevance to this thesis:** Peripheral game-AI actor-critic application; retained pending pruning approval, only weakly corroborating discount-factor sensitivity.

**Evidence notes:** Extracted pages 1-22 (`Mathematics 2025, 13(5), 754`, Abstract, Section 6 Conclusions).

#### Cuzin-Rambaud et al. (2025). VIRAL: Vision-grounded reward design [`CuzinRambaud_2025_VIRALVisionGroundedReward.pdf`]

**APA 7 reference:** Cuzin-Rambaud, V., Komlenovic, E., Faure, A., & Yun, B. (2025). VIRAL: Vision-grounded integration for reward design and learning. arXiv:2505.22092v3.

**DOI / URL:** https://arxiv.org/abs/2505.22092

**Classification & relevance tier:** Empirical / Method | Supporting

**Summary (from abstract):** Concise summary from source extract: Proposes VIRAL, a multimodal LLM pipeline generating and refining RL reward code from text prompts, annotated sketches, and Video-LVLM trajectory feedback, outperforming legacy manual reward designs in flexibility and alignment.

**Research objective:** Automate RL reward function generation and iterative refinement using multimodal vision-language feedback rather than purely manual coding.

**Method:** Multimodal LLM reward code generation paired with visual trajectory critique loops in RL training.

**Main findings:** Incorporating visual state feedback improves reward alignment over text-only LLM reward engineering and hand-designed baselines.

**Limitations:** Observed: Relies on learned/LLM-generated non-potential rewards without policy-invariance guarantees and adds heavy multimodal inference cost; outside standard PBRS highway comparison.

**Relevance to this thesis:** Illustrates modern LLM-assisted reward engineering approaches that alter the base reward function $R$, contrasting sharply with analytically defined, invariance-preserving PBRS.

**Evidence notes:** Extracted pages 1-7 (`arXiv:2505.22092v3`, Abstract, Section 4 Conclusion).

#### Czechowski et al. (2025). Deep RL and IL for autonomous driving in CARLA [`Czechowski_2025_DRLILCARLAReview.pdf`]

**APA 7 reference:** Czechowski, P., Kawa, B., Sakhai, M., & Wielgosz, M. (2025). Deep reinforcement and IL for autonomous driving: A review in the CARLA simulation environment. *Applied Sciences*, *15*(16), 8972. https://doi.org/10.3390/app15168972

**DOI / URL:** https://doi.org/10.3390/app15168972

**Classification & relevance tier:** Survey | Supporting

**Summary (from abstract):** Concise summary from source extract: Reviews deep RL and imitation learning autonomous-driving systems evaluated in CARLA across five functional modules (perception, localization, planning, control, management), comparing sensor modalities, privileged state assumptions, and multi-algorithm benchmark gaps.

**Research objective:** Map autonomous-driving RL and imitation learning approaches in CARLA and identify recurring trade-offs in observation privilege, safety, and compute complexity.

**Method:** Systematic review synthesizing CARLA studies comparing DQN, DDPG, end-to-end VAEs, and imitation learning pipelines across towns and intersection scenarios.

**Main findings:** Single-sensor end-to-end policies struggle with distributional shift while privileged-input planners attain higher accuracy at test time only when ground-truth state is available, underscoring sensitivity to control abstraction and simulation complexity.

**Limitations:** Observed: Focused exclusively on 3D urban CARLA tasks; does not systematically compare `highway-env` tactical lane-change policies, PBRS invariance, or HPO fairness.

**Relevance to this thesis:** Clarifies why compact privileged kinematic observations (as in `highway-env`) decouple tactical decision-making, reward shaping, and algorithm dynamics from heavy visual perception bottlenecks.

**Evidence notes:** Extracted pages 1-25 (`Applied Sciences 2025, 15, 8972`, `10.3390/app15168972`, Section 9 Table 9).

#### de la Fuente & Vidal Guerra (2024). Comparative study of DQN, PPO, and A2C [`DeLaFuente_2024_ComparativeDQNPPOA2C.pdf`]

**APA 7 reference:** de la Fuente, N., & Vidal Guerra, D. A. (2024). A comparative study of deep reinforcement learning models: DQN vs PPO vs A2C. arXiv:2407.14151v1.

**DOI / URL:** https://arxiv.org/abs/2407.14151 (placeholder publisher DOI `10.1145/nnnnnnn.nnnnnnn` in PDF omitted)

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Compares Stable-Baselines3 implementations of DQN, PPO, and A2C within a controlled Atari Breakout benchmark to evaluate learning efficiency, strategy formation, and adaptability. DQN showed competitive sample efficiency in environments with clear, immediate reward feedback when compared against policy-gradient baselines.

**Research objective:** Compare DQN, PPO, and A2C within a single shared codebase (`stable-baselines3`) on a standardized discrete-action benchmark.

**Method:** Trained SB3 implementations of DQN, PPO, and A2C in Atari Breakout under matched framework settings (code at `github.com/Neilus03/DRL_comparative_study`).

**Main findings:** Within the controlled SB3 Breakout testbed, DQN performed competitively in environments offering clear, frequent reward feedback, illustrating distinct learning dynamics across value-based and actor-critic families.

**Limitations:** Observed: Single Atari game domain (visual Breakout rather than continuous/kinematic driving); short 8-page arXiv preprint with placeholder ACM template DOI and without multi-seed statistical testing or HPO fairness sweeps.

**Relevance to this thesis:** Illustrates controlled SB3 algorithm comparison (DQN vs PPO) and directly motivates fixing the RL library (`stable-baselines3`) while avoiding unverified template metadata.

**Evidence notes:** Extracted pages 1-8 (`arXiv:2407.14151v1`, Abstract, Methodology citing SB3 [5], Section 7 Main Insights).

#### De Moor et al. (2022). PBRS in perishable inventory management with DQN [`DeMoor_2022_PBRSPerishableInventoryDQN.pdf`]

**APA 7 reference:** De Moor, B. J., Gijsbrechts, J., & Boute, R. N. (2022). Reward shaping to improve the performance of deep reinforcement learning in perishable inventory management? *European Journal of Operational Research*, *301*(2), 535-545. https://doi.org/10.1016/j.ejor.2021.10.045

**DOI / URL:** https://doi.org/10.1016/j.ejor.2021.10.045

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Applies Potential-Based Reward Shaping derived from domain heuristic teacher policies (base-stock and BSP-low-EW) to stabilize and improve Deep Q-Network (DQN) training in high-dimensional perishable inventory replenishment, training 50 random weight initializations per setup and evaluating steady-state Markov chain costs.

**Research objective:** Test whether transferring existing heuristic policies via PBRS improves DQN stability and final cost performance relative to unshaped DQN and handcrafted heuristics.

**Method:** DQN trained with and without look-back potential-based reward shaping across 50 random initializations per experiment, selecting the best-performing policy and evaluating long-run average cost analytically via Markov chain steady-state distributions.

**Main findings:** Heuristic-guided PBRS stabilizes DQN training and lowers average replenishment costs relative to standard unshaped DQN, improving trust in learned policies.

**Limitations:** Author-noted / Observed: Non-driving operations research domain; selecting the best network among 50 runs rather than reporting across all 50 seeds introduces selection optimism; venue/DOI metadata requires external confirmation.

**Relevance to this thesis:** Empirical demonstration of heuristic-potential PBRS stabilizing DQN in complex discrete-decision tasks.

**Evidence notes:** Extracted pages 1-27 (Abstract, Method, 50 initializations, Eq. (5) look-back PBRS).

#### Devlin & Kudenko (2012). Dynamic potential-based reward shaping [`Devlin_2012_DynamicPBRS.pdf`]

**APA 7 reference:** Devlin, S. M., & Kudenko, D. (2012). Dynamic potential-based reward shaping. In *Proceedings of the 11th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2012)* (pp. 433-440). IFAAMAS (DOI [VERIFY]).

**DOI / URL:** https://eprints.whiterose.ac.uk/id/eprint/75121/

**Classification & relevance tier:** Theoretical / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Classical PBRS (Ng et al., 1999) assumes a static state potential $\Phi(s)$ that does not change over training. The authors prove that extending the potential to depend on both state and time, $F(s, t, s', t') = \gamma \Phi(s', t') - \Phi(s, t)$, preserves single-agent optimal policy invariance and multi-agent Nash equilibria even when potentials evolve dynamically without prior convergence.

**Research objective:** Prove policy invariance and equilibrium preservation when the PBRS potential function changes dynamically over training time.

**Method:** Formal MDP optimality and multi-agent Nash equilibrium proofs paired with empirical validation (including uniform random dynamic potentials).

**Main findings:** Using the time-indexed difference $F(s, t, s', t') = \gamma \Phi(s', t') - \Phi(s, t)$ guarantees policy invariance even under arbitrary time-varying potential updates, removing the constraint that dynamic potentials must stay fixed or converge first.

**Limitations:** Observed: Formal invariance assumes additive state-time Markov accounting; empirical interactions with deep neural target networks or replay buffers in off-policy DQN vs on-policy PPO were not studied in this pre-DRL work.

**Relevance to this thesis:** Defines the exact theoretical boundary between static state PBRS ($F(s,s') = \gamma\Phi(s') - \Phi(s)$ planned for this thesis) and time-varying/dynamic PBRS extensions, preventing misapplication of time-dependent heuristics without matching the $F(s,t,s',t')$ form.

**Evidence notes:** Extracted pages 1-9 (AAMAS 2012 pp. 433-440 header, Abstract, Section 5 Conclusion formula).

#### Duan et al. (2016). Benchmarking DRL for continuous control [`Duan_2016_BenchmarkingDRLContinuousControl.pdf`]

**APA 7 reference:** Duan, Y., Chen, X., Houthooft, R., Schulman, J., & Abbeel, P. (2016). Benchmarking deep reinforcement learning for continuous control. In *Proceedings of the 33rd International Conference on Machine Learning (ICML 2016)*, *PMLR 48*, pages [VERIFY]. https://arxiv.org/abs/1604.06778

**DOI / URL:** https://arxiv.org/abs/1604.06778 (PMLR 48 page range [VERIFY])

**Classification & relevance tier:** Benchmark / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Introduces `rllab`, a standardized continuous-control benchmark suite spanning low-dimensional control, partial observability, high-dimensional locomotion, and hierarchical tasks, providing unified baseline comparisons across policy-gradient and value/actor-critic RL algorithms.

**Research objective:** Address the lack of standardized continuous-control RL benchmarks and reproducible baseline evaluations.

**Method:** Designed standardized benchmark tasks and implemented comparative reference evaluations across RL algorithms under shared environment interfaces.

**Main findings:** Standardized shared benchmarks expose clear variance and failure modes across algorithms that isolated single-paper evaluations obscure.

**Limitations:** Observed: Focuses on continuous control prior to PPO (Schulman et al., 2017) and Gymnasium; predates `rliable` multi-seed bootstrap protocols.

**Relevance to this thesis:** Early methodological foundation justifying shared benchmark environments and consistent algorithm harnesses when comparing RL families.

**Evidence notes:** Extracted pages 1-10 (ICML 2016 PMLR vol. 48 note, `arxiv.org/abs/1604.06778`, Section 8 Conclusion).

#### Dulac-Arnold et al. (2021). Challenges of real-world reinforcement learning [`DulacArnold_2021_ChallengesRealWorldRL.pdf`]

**APA 7 reference:** Dulac-Arnold, G., Levine, N., Mankowitz, D. J., Li, J., Paduraru, C., Gowal, S., & Hester, T. (2021). Challenges of real-world reinforcement learning: Definitions, benchmarks and analysis. *Machine Learning*, *110*(9) [VERIFY issue], 2419-2468. https://doi.org/10.1007/s10994-021-05961-4

**DOI / URL:** https://doi.org/10.1007/s10994-021-05961-4

**Classification & relevance tier:** Survey / Benchmark | Supporting

**Summary (from abstract):** Concise summary from source extract: Formalizes nine structural challenges separating simulated RL benchmarks from physical deployments (including safety constraints, partial observability, multi-objective/underspecified rewards, offline/low sample budgets, and stochasticity) and provides the `realworldrl-suite` benchmark to stress-test D4PG and DMPO under progressive difficulty levels.

**Research objective:** Formalize the practical failure conditions of real-world RL in MDP terms and benchmark how performance degrades when real-world perturbations are introduced.

**Method:** MDP formalization of real-world constraints plus multi-challenge benchmark suite (`realworldrl-suite`) evaluating D4PG and DMPO across escalating perturbation levels.

**Main findings:** Agents calibrated on clean idealized benchmarks suffer sharp performance collapse when observation noise, constraints, delays, and reward specification difficulties interact.

**Limitations:** Observed: Evaluated D4PG/DMPO on continuous-control DeepMind Control derivatives rather than discrete highway maneuvers with PBRS.

**Relevance to this thesis:** Grounds thesis scope and simulation-to-reality limitations (justifying explicit non-claims regarding real-vehicle deployment and motivating safety-aware metrics alongside return).

**Evidence notes:** Extracted pages 1-50 (`Machine Learning (2021) 110:2419-2468`, `10.1007/s10994-021-05961-4`, Figs. 16-17).

#### Eimer et al. (2023). Hyperparameters in RL and how to tune them [`Eimer_2023_HyperparametersRLHowToTune.pdf`]

**APA 7 reference:** Eimer, T., Lindauer, M., & Raileanu, R. (2023). Hyperparameters in reinforcement learning and how to tune them. arXiv:2306.01324v1 (ICML 2023 [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/2306.01324

**Classification & relevance tier:** Empirical / Methodology | Core

**Summary (from abstract):** Concise summary from source extract: Demonstrates empirically that RL final performance and sample efficiency depend heavily on hyperparameters, and that tuning landscapes shift noticeably with the random seeds used during HPO, causing single-seed tuning to overfit. Advocates separating tuning seeds from evaluation seeds, avoiding manual grid sweeps, and adopting AutoML HPO tools.

**Research objective:** Quantify RL hyperparameter sensitivity and seed-induced tuning overfitting, and establish principled HPO evaluation protocols borrowed from AutoML.

**Method:** Evaluated PPO and related RL agents across Brax (Ant, HalfCheetah, Humanoid) and Procgen using DEHB and Random Search across 3 tuning runs of 5 seeds each, tested on 10 distinct held-out test seeds (plus 1-to-5 seed ablations).

**Main findings:** Tuned configurations dramatically shift absolute and relative algorithm performance relative to defaults, while incumbents found on tuning seeds consistently drop when re-evaluated on 10 independent held-out test seeds (for example, DEHB incumbent vs test gap on Brax tasks), proving seed separation during HPO is mandatory.

**Limitations:** Author-noted / Observed: Focused on Brax continuous control and Procgen visual tasks rather than `highway-env` or PBRS-vs-original reward conditions.

**Relevance to this thesis:** Core methodological authority for E05-E08 Optuna design: strictly separating HPO tuning seeds from final multi-seed evaluation seeds and motivating fixed-vs-HPO factorial comparison.

**Evidence notes:** Extracted pages 1-46 (`arXiv:2306.01324v1`, Abstract, Methodology, Appendix F Table 8: 3x5 tuning vs 10 held-out test seeds).

#### Falkner et al. (2018). BOHB: Robust and efficient HPO at scale [`Falkner_2018_BOHBHyperparameterOptimization.pdf`]

**APA 7 reference:** Falkner, S., Klein, A., & Hutter, F. (2018). BOHB: Robust and efficient hyperparameter optimization at scale. In *Proceedings of the 35th International Conference on Machine Learning (ICML 2018)*, *PMLR 80* [VERIFY], 1437-1446 [VERIFY] (DOI [VERIFY]).

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Method / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Combines Bayesian optimization (KDE-based TPE surrogate modeling) with Hyperband multi-fidelity bandit pruning to achieve both strong anytime search efficiency and asymptotic convergence across conditional deep learning spaces and parallel compute budgets.

**Research objective:** Overcome the high evaluation cost of standard Bayesian optimization and the unguided random sampling of pure Hyperband.

**Method:** Multi-fidelity KDE/Hyperband optimization tested on surrogate benchmarks, SVM, and deep learning architectures across budgets (from 1/512 to full budget).

**Main findings:** Combining TPE-style modeling with bandit budget pruning outperforms standalone Bayesian optimization and random Hyperband in wall-clock convergence, while noting KDE bandwidth sensitivity relative to SMAC random forests.

**Limitations:** Author-noted / Observed: Late-stage small-budget evaluations in BOHB can slow final convergence; noisy short-horizon RL proxies can misrank slow-starting policies if aggressive pruning truncates too early.

**Relevance to this thesis:** Provides the algorithmic basis for pairing TPE sampling with Successive Halving / Hyperband pruning (or warning against overly aggressive RL pruning) in Optuna HPO studies.

**Evidence notes:** Extracted pages 1-10 (Abstract, Section 5.1-5.2 KDE/SMAC trade-offs; PMLR 80 metadata [VERIFY]).

#### Forbes et al. (2024a). Potential-based reward shaping for intrinsic motivation [`Forbes_2024a_PBRSIntrinsicMotivation.pdf`]

**APA 7 reference:** Forbes, G. C., Gupta, N., Villalobos-Arias, L., Potts, C. M., Jhala, A., & Roberts, D. L. (2024a). Potential-based reward shaping for intrinsic motivation. In N. Alechina, V. Dignum, M. Dastani, & J. S. Sichman (Eds.), *Proceedings of the 23rd International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2024)*, pages [VERIFY]. https://arxiv.org/abs/2402.07411

**DOI / URL:** https://arxiv.org/abs/2402.07411

**Classification & relevance tier:** Theoretical / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Non-potential intrinsic motivation (IM) bonuses often distort the underlying optimal policy and cause reward hacking (for example, curiosity traps). The authors prove an extended PBRS optimality-preservation theorem covering trainable, wider-variable IM signals and introduce Potential-Based Intrinsic Motivation (PBIM).

**Research objective:** Convert general trainable intrinsic motivation signals into policy-invariant PBRS forms without losing exploration benefits.

**Method:** Extended PBRS theoretical proofs paired with empirical tests converting standard intrinsic motivation rewards into PBIM.

**Main findings:** PBIM prevents intrinsic-reward hacking and preserves the original optimal policy set while retaining exploration speedups in sparse-reward domains.

**Limitations:** Observed: Conference version (11 pages) later generalized by the extended preprint Forbes et al. (2024b); focuses on trainable IM rather than deterministic physical-kinematic driving potentials.

**Relevance to this thesis:** Reinforces why non-potential additive auxiliary terms risk shifting optimal driving behavior and validates PBRS as a safeguard against unintended reward hacking.

**Evidence notes:** Extracted pages 1-11 (`arXiv:2402.07411v1`, AAMAS 2024 May 6 footer, Section 5 Conclusion).

#### Forbes et al. (2024b). Potential-based intrinsic motivation (extended) [`Forbes_2024b_PotentialBasedIntrinsicMotivation.pdf`]

**APA 7 reference:** Forbes, G. C., Villalobos-Arias, L., Wang, J., Jhala, A., & Roberts, D. L. (2024b). Potential-based intrinsic motivation: Preserving optimality with complex, non-Markovian shaping rewards. arXiv:2410.12197v1.

**DOI / URL:** https://arxiv.org/abs/2410.12197

**Classification & relevance tier:** Theoretical / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Extends Forbes et al. (2024a) to complex non-Markovian and trainable shaping rewards, introducing Generalized Reward Matching (GRM) and proving preservation of the underlying optimal policy set while preventing reward hacking across sparse-reward benchmarks.

**Research objective:** Broaden potential-based optimality guarantees to non-Markovian, history-dependent, and trainable intrinsic reward generators.

**Method:** Formal MDP/non-Markovian optimality-preservation proofs extending PBIM to Generalized Reward Matching (GRM), plus expanded experiments.

**Main findings:** Even complex non-Markovian auxiliary rewards can be converted via potential differences / GRM to eliminate reward hacking without altering optimal policies.

**Limitations:** Author-noted / Observed: Extended preprint (37 pages, distinct author list from Forbes et al., 2024a); not evaluated on `highway-env` DQN vs PPO under Optuna HPO.

**Relevance to this thesis:** Clarifies that simple Markov state potentials $\Phi(s)$ sit cleanly inside the strictest optimality-preserving subclass, while highlighting reward-hacking hazards of unshaped auxiliary terms.

**Evidence notes:** Extracted pages 1-37 (`arXiv:2410.12197v1`, Oct 2024, Method noting extension of AAMAS 2024 paper to GRM, Section 7 Conclusion).

#### Forneris et al. (2024). Exploring Decision Transformer for highway automated driving [`Forneris_2024_DecisionTransformerHighway.pdf`]

**APA 7 reference:** Forneris, L., Bellotti, F., Berta, R., Lazzaroni, L., & Oh, C. (2024). Exploring Decision Transformer for highway automated driving [VERIFY publication venue, year, and DOI].

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Investigates sequence-modeling Decision Transformers (DT) for highway automated driving using an offline trajectory dataset generated by a pre-trained DQN agent, reporting higher mean returns and longer episode survival than the baseline DQN policy.

**Research objective:** Evaluate offline sequence-modeling Decision Transformers against online/pre-trained DQN for highway automated driving.

**Method:** Generated offline trajectories using a pre-trained DQN agent in a simulated highway environment, then trained and compared a Decision Transformer against the DQN baseline and a random policy.

**Main findings:** Decision Transformer achieved higher average returns and longer episode durations than the pre-trained DQN baseline in the tested highway simulation.

**Limitations:** Observed: Offline sequence-modeling paradigm trained on single DQN-generated dataset rather than online DQN vs PPO comparison with PBRS; publication venue/year requires verification (bibliography lists citations up to 2023/2024).

**Relevance to this thesis:** Provides highway-domain evidence on DQN credit-assignment limits over long episodes, though methodological venue metadata remains marked `[VERIFY]`.

**Evidence notes:** Extracted pages 1-8 (PDF header/Method; latest reference entries dated 2023; venue/year `[VERIFY]`).

#### Ghasemi (2025). RL for scheduling, routing, and Farama Highway benchmarks [`Ghasemi_2025_RLSchedulingRoutingEVHighway.pdf`]

**APA 7 reference:** Ghasemi, M. (2025). *Reinforcement learning for scheduling and routing: Electric vehicles charging and patrol scheduling* [Master's thesis, Wilfrid Laurier University]. Scholars Commons @ Laurier. https://scholars.wlu.ca/etd/2764

**DOI / URL:** https://scholars.wlu.ca/etd/2764

**Classification & relevance tier:** Thesis / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Master's thesis examining value-based, policy-gradient, and actor-critic RL architectures (Chapter 3) before two routing/scheduling case studies (Chapters 4-5). Crucially for this thesis, Section 3.6 benchmarks SB3 DQN, PPO, and A2C directly on Farama `highway-fast-v0`, `intersection-v0`, and `racetrack-v0`.

**Research objective:** Analyze algorithmic convergence, hyperparameters, and task-suitability differences across Q-learning/DQN, PPO, and actor-critic methods, including direct Farama Highway benchmarking.

**Method:** In Section 3.6 (pp. 140-142), trained DQN (3-layer MLP, `buffer_size=150000`, `batch_size=64`), PPO (`pi=[256, 256]`, `vf=[256, 256]`, `n_epochs=15`), and A2C with `lr=5e-4` and `gamma=0.9` on `highway-fast-v0`, `intersection-v0`, and `racetrack-v0`.

**Main findings:** On `highway-fast-v0`, all three algorithms learned effective driving, but DQN exhibited more frequent lane changes and a crash rate near 20%, whereas PPO and A2C stayed below 10% crash rate and PPO consistently outperformed A2C. On continuous `racetrack-v0`, DQN struggled severely with action discretization while PPO succeeded.

**Limitations:** Author-noted / Observed: Section 3.6 compares algorithms on unshaped default `highway-fast-v0` using manually chosen `lr=5e-4` and `gamma=0.9` without formal multi-seed CIs, PBRS ablation, or automated HPO tuning; author's primary thesis chapters study EV charging/patrol scheduling.

**Relevance to this thesis:** Direct baseline benchmark on `highway-fast-v0` demonstrating why comparing DQN vs PPO carefully under fixed vs Optuna-tuned settings (with crash rate and speed tracked alongside return) is scientifically necessary, and correcting the missing `(t.t.)` citation error in `DRAFT_REPORT_ORIGINAL.md`.

**Evidence notes:** Verified direct PDF extraction pp. 1-274 (Scholars Commons handle 2764, TOC listing Section 3.6 on p. 141, full text of Section 3.6 pp. 140-142).

#### Gómez Ruiz et al. (2025). RLRom: Monitoring and training RL with STL [`GomezRuiz_2025_RLRomSignalTemporalLogic.pdf`]

**APA 7 reference:** Gómez Ruiz, A. M., Donze, A., & Dang, T. (2025). RLRom: Monitoring and training reinforcement learning agents using signal temporal logic. *OVERLAY 2025*, Bologna, Italy (HAL preprint hal-05365980v1). https://hal.science/hal-05365980v1

**DOI / URL:** https://hal.science/hal-05365980v1

**Classification & relevance tier:** Framework / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Introduces RLRom, a toolchain connecting Signal Temporal Logic (STL) online monitoring with standard RL APIs to compute quantitative robustness values usable as observations or auxiliary rewards, demonstrated directly on `highway-env`.

**Research objective:** Improve interpretability and temporal safety specification in RL training using online quantitative STL property monitoring.

**Method:** Implemented STL robustness monitor wrappers around `highway-env` generating online observations and shaped rewards during training.

**Main findings:** Online STL robustness feedback guides agents toward temporally structured driving specifications inside `highway-env`.

**Limitations:** Author-noted / Observed: Early workshop/HAL prototype; STL robustness penalties/rewards modify the reward signal without Markov potential-based policy-invariance guarantees.

**Relevance to this thesis:** Shows growing `highway-env` interest in temporal safety shaping while underscoring why non-potential temporal logic rewards differ theoretically from Markovian PBRS.

**Evidence notes:** Extracted pages 1-8 (`hal-05365980v1`, OVERLAY 2025 note, Abstract citing `highway-env`, Section 3 Conclusion).

#### Gong et al. (2022). Bayesian optimization enhanced DRL for multi-UAV networks [`Gong_2022_BayesianOptDRLMultiUAV.pdf`]

**APA 7 reference:** Gong, S., Wang, M., Gu, B., Zhang, W., Hoang, D. T., & Niyato, D. (2022). Bayesian optimization enhanced deep reinforcement learning for trajectory planning and network formation in multi-UAV networks. arXiv:2212.13396v1.

**DOI / URL:** https://arxiv.org/abs/2212.13396

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Combines heuristic multi-hop network formation with Bayesian-optimization-tuned DRL trajectory planning to minimize energy consumption and transmission delay across multi-UAV wireless offloading networks.

**Research objective:** Jointly optimize UAV relay topology and trajectories under wireless latency and energy constraints.

**Method:** Iterative heuristic network formation and Gaussian-process Bayesian-optimized DRL trajectory control in simulated UAV offloading scenarios.

**Main findings:** BO-enhanced DRL exploits spatial-temporal coupling across UAV trajectories and relay links better than un-tuned baselines.

**Limitations:** Observed: Multi-agent wireless UAV communications domain unrelated to single-agent autonomous highway driving or PBRS.

**Relevance to this thesis:** Peripheral wireless/UAV application combining BO and DRL; retained pending researcher pruning approval.

**Evidence notes:** Extracted pages 1-15 (`arXiv:2212.13396v1`, Abstract, Methodology).

#### Grześ (2017). Reward shaping in episodic reinforcement learning [`Grzes_2017_RewardShapingEpisodicRL.pdf`]

**APA 7 reference:** Grześ, M. (2017). Reward shaping in episodic reinforcement learning. In *Proceedings of the 16th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2017)* (pp. 565-573). ACM (DOI [VERIFY]).

**DOI / URL:** https://kar.kent.ac.uk/60614/ (ACM DOI [VERIFY])

**Classification & relevance tier:** Theoretical | Core

**Summary (from abstract):** Concise summary from source extract: Re-examines potential-based reward shaping guarantees (Ng et al., 1999) specifically in episodic and finite-horizon MDPs where trajectories terminate upon reaching absorbing or goal states. Demonstrates formally that direct PBRS violates policy invariance unless $\Phi(s_{\text{terminal}}) = 0$ for every state where an episode terminates.

**Research objective:** Unify PBRS invariance theory across continuing vs episodic/finite-horizon MDPs and expose terminal-state failure modes when naive potentials are applied at episode end.

**Method:** Formal MDP and Bellman optimality proofs distinguishing non-terminal transitions, absorbing goal states without outgoing actions, and finite-horizon truncation/termination transitions.

**Main findings:** In episodic finite-horizon MDPs, nonzero terminal potentials ($\Phi(s_{\text{terminal}}) \neq 0$) inject an uncompensated $-\Phi(s_0) + \gamma^{T}\Phi(s_T)$ bias across variable episode lengths, breaking optimal policy invariance; setting $\Phi(s_{\text{terminal}}) = 0$ (zero potential on terminal states) restores invariance in episodic tasks.

**Limitations:** Observed: Theoretical MDP analysis does not evaluate finite-timestep neural function approximation or `TimeLimit` truncation vs crash termination nuances in deep RL wrappers (which require careful handling in Gym/Gymnasium).

**Relevance to this thesis:** Critical theoretical constraint for Stage 0.5 and Phase 2 PBRS wrapper design (`EXPERIMENT.md` §3): collision/off-road termination states in `highway-env` must enforce $\Phi(s_{\text{terminal}}) = 0$ cleanly, and truncated timeouts (`terminated=False, truncated=True`) must be distinguished carefully.

**Evidence notes:** Extracted pages 1-10 (AAMAS 2017 pp. 565-573, Kent Academic Repository 60614, Conclusion proving zero terminal potential requirement).

#### Gupta et al. (2023). Behavior alignment via reward function optimization [`Gupta_2023_BehaviorAlignmentRewardOptimization.pdf`]

**APA 7 reference:** Gupta, D., Chandak, Y., Thomas, P. S., Jordan, S. M., & da Silva, B. C. (2023). Behavior alignment via reward function optimization. arXiv:2310.19007v2.

**DOI / URL:** https://arxiv.org/abs/2310.19007

**Classification & relevance tier:** Theoretical / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Shows systematically that even policy-invariant PBRS can harm empirical performance under finite update budgets, function approximation, and optimization bias, particularly when auxiliary potentials are misspecified or encourage suboptimal local exploration. Proposes BARFI, a bi-level framework optimizing shaped/auxiliary reward blends directly against task alignment.

**Research objective:** Diagnose when PBRS and auxiliary rewards hurt finite-budget RL learning despite asymptotic policy invariance, and learn optimization-aware reward transformations.

**Method:** Theoretical analysis and multi-seed empirical tests (10-40 seeds; 50-seed sensitivity curves in appendix) evaluating beneficial vs misspecified shaping rewards and bi-level optimization.

**Main findings:** Policy invariance at exact Bellman convergence does not guarantee faster or better learning under finite budgets, off-policy bootstrapping, or greedy exploration biases; misspecified PBRS potentials can slow or degrade performance substantially.

**Limitations:** Author-noted: Bi-level alignment assumes inner-loop policy updates reach an $\epsilon$-neighborhood of optimality and introduces extra hyperparameters ($\alpha_\theta, \alpha_\phi, \lambda$).

**Relevance to this thesis:** Directly explains *why* PBRS can help or hurt differently across DQN (off-policy bootstrapping) and PPO (on-policy clipped surrogate) under finite timestep budgets and hyperparameter settings, preventing naive claims that PBRS always helps.

**Evidence notes:** Extracted pages 1-33 (`arXiv:2310.19007v2`, Abstract, Limitations p. 23, p. 33 sensitivity curves).

#### Han et al. (2024). Generating and evolving reward functions for highway driving with LLMs [`Han_2024_LLMRewardFunctionsHighway.pdf`]

**APA 7 reference:** Han, X., Yang, Q., Chen, X., Chu, X., & Zhu, M. (2024). Generating and evolving reward functions for highway driving with large language models. arXiv:2406.10540v1.

**DOI / URL:** https://arxiv.org/abs/2406.10540

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Uses an LLM reflection loop (Claude 3) to generate and iteratively refine highway driving reward function code across three traffic configurations (`lane-3-density-1`, `lane-3-density-1.5`, `lane-4-density-2`), reporting a 22% higher average success rate than handcrafted baseline rewards over 100 test scenarios per density.

**Research objective:** Automate highway-driving reward engineering and iterative refinement via closed-loop LLM coding and RL training feedback.

**Method:** Iterative LLM reward synthesis tested across 3 lane/density highway traffic configurations with 100 evaluation scenarios per setting.

**Main findings:** Iteratively refined LLM-synthesized rewards improved average driving success rate by 22% over baseline handcrafted highway rewards across increasing traffic densities.

**Limitations:** Observed: Alters the base reward function without PBRS invariance guarantees, depends on proprietary external LLMs for reward search, and does not compare DQN vs PPO under matched HPO fairness.

**Relevance to this thesis:** Shows highway-driving reward design sensitivity across lane counts and traffic densities (paralleling `highway-v0` vs `highway-fast-v0` density regimes) while contrasting evolutionary base-reward rewriting against fixed-objective PBRS.

**Evidence notes:** Extracted pages 1-7 (`arXiv:2406.10540v1`, Fig. 1, Section IV-C Results on three highway densities).

#### Henderson et al. (2018). Deep reinforcement learning that matters [`Henderson_2018_DeepRLThatMatters.pdf`]

**APA 7 reference:** Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., & Meger, D. (2018). Deep reinforcement learning that matters. *Proceedings of the Thirty-Second AAAI Conference on Artificial Intelligence (AAAI-18)*, 3207-3214.

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Empirical / Methodology | Core

**Summary (from abstract):** Concise summary from source extract: Foundational reproducibility study demonstrating how both intrinsic stochasticity (random seeds, environment dynamics) and extrinsic choices (hyperparameters, network size, activations, reward scaling, and codebase implementations) dramatically alter reported deep RL performance, often exceeding inter-algorithm differences.

**Research objective:** Identify why deep RL benchmarks fail to reproduce and establish disciplined significance testing and reporting standards.

**Method:** Systematic perturbation experiments on DDPG, ACKTR, TRPO, and PPO across MuJoCo OpenAI Gym benchmarks (HalfCheetah, Hopper, Swimmer), analyzing seed variance, reward scaling, codebases, and statistical significance tests.

**Main findings:** Single-codebase comparisons, uncalibrated reward scaling, untuned hyperparameters, and few-seed reporting routinely produce false algorithmic superiority claims; rigorous significance testing and explicit implementation control are essential.

**Limitations:** Observed: Focused on continuous-control MuJoCo benchmarks rather than discrete highway driving; page numbers/DOI in AAAI-18 proceedings not printed in PDF copy.

**Relevance to this thesis:** Core citation justifying: (1) logging unshaped original reward separately from shaped reward (since reward scaling changes algorithm dynamics), (2) multi-seed evaluation with formal statistical significance testing, and (3) correcting the mistaken 2019 citation year and duplicate filename in `DRAFT_REPORT_ORIGINAL.md`.

**Evidence notes:** Extracted pages 1-8 (AAAI-18 header, Abstract, Method, Discussion & Conclusion).

#### Hoffman et al. (2022). Acme: A research framework for distributed RL [`Hoffman_2022_AcmeDistributedRLFramework.pdf`]

**APA 7 reference:** Hoffman, M. W., Shahriari, B., Aslanides, J., Barth-Maron, G., Momchev, N., Sinopalnikov, D., Stańczyk, P., Ramos, S., Raichuk, A., Vincent, D., Hussenot, L., Dadashi, R., Dulac-Arnold, G., Orsini, M., Jacq, A., Ferret, J., Vieillard, N., Ghasemipour, S. K. S., Girgin, S., ... de Freitas, N. (2022). Acme: A research framework for distributed reinforcement learning. arXiv:2006.00979v2.

**DOI / URL:** https://arxiv.org/abs/2006.00979

**Classification & relevance tier:** Framework | Peripheral

**Summary (from abstract):** Concise summary from source extract: Introduces version 2 of DeepMind's Acme distributed RL research framework supporting modular single-actor, distributed, offline, and imitation learning baselines evaluated with 5 to 25 random seeds to aid reproducibility.

**Research objective:** Provide modular, scalable distributed RL reference implementations across single-process and large-scale distributed regimes.

**Method:** Software framework engineering and multi-seed baseline evaluation across discrete and continuous benchmarks.

**Main findings:** Modular separation of acting, learning, and replay components improves baseline comparability across single-actor and distributed settings.

**Limitations:** Observed: Library paper for JAX/TF Acme rather than PyTorch/Stable-Baselines3 used in this thesis; peripheral to the thesis research gap.

**Relevance to this thesis:** Peripheral RL software framework reference retained pending pruning approval; confirms 5-to-25 seed evaluation norms in modern baseline libraries.

**Evidence notes:** Extracted pages 1-36 (`arXiv:2006.00979v2`, Sep 2022, 5 and 25 seed markers).

#### Huang et al. (2022). A2C is a special case of PPO [`Huang_2022_A2CSpecialCaseOfPPO.pdf`]

**APA 7 reference:** Huang, S., Kanervisto, A., Raffin, A., Wang, W., Ontañón, S., & Dossa, R. F. J. (2022). A2C is a special case of PPO. arXiv:2205.09123v1 (IEEE Conference on Games CoG 2022 [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/2205.09123 (GitHub: https://github.com/vwxyzjn/a2c_is_a_special_case_of_ppo [VERIFY exact underscore spelling in URL])

**Classification & relevance tier:** Theoretical / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Shows mathematically and confirms empirically in Stable-Baselines3 that A2C produces identical weight updates and models to PPO when PPO is restricted to single-epoch full-batch updates without advantage normalization or value clipping (`n_epochs=1`, `batch_size = n_envs * n_steps`, `gae_lambda=1`, `clip_range_vf=None`, `lr=7e-4`, and `RMSprop` matching SB3 A2C).

**Research objective:** Clarify the exact mathematical and implementation relationship between A2C and PPO so algorithm comparisons avoid redundant or misattributed claims.

**Method:** Pseudocode, gradient-ratio equivalence derivation (showing policy ratio $r_t(\theta)=1$ on the first minibatch epoch leaves PPO clipping inactive), and bit-exact SB3 verification.

**Main findings:** A2C corresponds to a heavily restricted single-epoch configuration of PPO's surrogate objective; however, standard PPO in practice adds multiple update epochs (`n_epochs=10`), minibatch stochastic updates, active ratio clipping, advantage normalization, and Adam optimization, making its empirical dynamics distinct from A2C.

**Limitations:** Observed: Four-page short paper; demonstrates mathematical reduction under controlled settings rather than advising researchers to conflate default PPO and default A2C in empirical claims.

**Relevance to this thesis:** Directly resolves the methodological error flagged in `RESEARCH.md` §8 and `DRAFT_REPORT_ORIGINAL.md`: justifies excluding A2C for scope/budget while explicitly NOT falsely claiming "standard PPO and A2C are identical" or overstating their equivalence without parameter conditions.

**Evidence notes:** Extracted pages 1-4 (`arXiv:2205.09123v1`, Abstract, Methodology, SB3 verification).

#### Huang et al. (2024). Open RL Benchmark [`Huang_2024_OpenRLBenchmark.pdf`]

**APA 7 reference:** Huang, S., Gallouédec, Q., Felten, F., Raffin, A., Dossa, R. F. J., Zhao, Y., Sullivan, R., Makoviychuk, V., Makoviichuk, D., Danesh, M. H., Roumégous, C., Weng, J., Chen, C., Rahman, M. M., Araújo, J. G. M., Quan, G., Tan, D., Klein, T., Charakorn, R., ... Yi, B. (2024). Open RL benchmark: Comprehensive tracked experiments for reinforcement learning. arXiv:2402.03046v1.

**DOI / URL:** https://arxiv.org/abs/2402.03046

**Classification & relevance tier:** Benchmark / Framework | Supporting

**Summary (from abstract):** Concise summary from source extract: Releases an open community repository exceeding 25,000 tracked RL runs across libraries (including Stable-Baselines3 on MuJoCo with $\ge 10$ runs per curve), logging not only episodic return but algorithm-specific diagnostics, system metrics, and exact dependency versions.

**Research objective:** Improve RL reproducibility and reduce duplicate baseline runs via fully tracked, version-pinned experiment logs.

**Method:** Community experiment-tracking benchmark collecting SB3 and CleanRL training logs with minimum 10-seed learning curves and granular internal diagnostics.

**Main findings:** Tracking algorithm-internal metrics (loss, entropy, KL, FPS/runtime) alongside $\ge 10$-seed episodic returns makes baseline comparisons transparent and reproducible.

**Limitations:** Observed: Covers MuJoCo/Atari/Gym standard benchmarks rather than `highway-env` PBRS or HPO factorial studies.

**Relevance to this thesis:** Concrete precedent for `EXPERIMENT.md` §6 logging standards: $\ge 10$ evaluation runs/seeds, dependency/OS recording, and separation of internal diagnostics from unshaped evaluation returns.

**Evidence notes:** Extracted pages 1-25 (`arXiv:2402.03046v1`, Figure 20 reporting >=10 runs for SB3 MuJoCo baselines).

#### Hutahaean et al. (2025). DRL for food distribution optimization [`Hutahaean_2025_DRLFoodDistribution.pdf`]

**APA 7 reference:** Hutahaean, J., Siagian, Y., & Saputra, E. (2025). Comparative analysis of novel deep reinforcement learning methods for food distribution optimization. *Journal of Applied Data Sciences*, *6*(4), 2726-2740. https://doi.org/10.47738/jads.v6i4.956

**DOI / URL:** https://doi.org/10.47738/jads.v6i4.956

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Compares DQN, Dueling DQN, PPO, and A2C in a custom food-distribution logistics MDP over 500 evaluation episodes, reporting highest success rate for A2C (94%) and PPO (92%) alongside lower variance than Dueling DQN.

**Research objective:** Evaluate discrete value-based vs actor-critic DRL baselines for regional food logistics decision support.

**Method:** Custom MDP logistics simulator benchmarking DQN, Dueling DQN, PPO, and A2C across 500 episodes on average/best reward, success rate, and reward histograms.

**Main findings:** Policy-gradient/actor-critic baselines achieved higher success rates (92-94%) and tighter reward histograms than value-based baselines in this custom logistics task.

**Limitations:** Author-noted / Observed: Non-autonomous-driving logistics MDP with untuned baseline setups and no PBRS or independent seed CIs.

**Relevance to this thesis:** Peripheral logistics benchmark comparing DQN vs PPO; flagged peripheral pending Axel's pruning decision.

**Evidence notes:** Extracted pages 1-15 (`Journal of Applied Data Sciences Vol. 6, No. 4, pp. 2726-2740`, `10.47738/jads.v6i4.956`).

#### Ibrahim et al. (2024). Comprehensive overview of reward engineering and shaping [`Ibrahim_2024_ComprehensiveOverviewRewardEngineering.pdf`]

**APA 7 reference:** Ibrahim, S., Mostafa, M., Jnadi, A., Salloum, H., & Osinenko, P. (2024). Comprehensive overview of reward engineering and shaping in advancing reinforcement learning applications. *IEEE Access*, *12*, 175473-175500. https://doi.org/10.1109/ACCESS.2024.3504735

**DOI / URL:** https://doi.org/10.1109/ACCESS.2024.3504735

**Classification & relevance tier:** Survey | Core

**Summary (from abstract):** Concise summary from source extract: Comprehensive survey organizing RL reward engineering and shaping techniques across potential-based reward shaping ($R' = R + \gamma \Phi(s') - \Phi(s)$), intrinsic motivation, inverse RL, preference/bi-level reward optimization, and safety applications including robotics and autonomous driving, emphasizing the vulnerability of naive shaping to human design error and suboptimal reward hacking.

**Research objective:** Synthesize mathematical reward shaping paradigms, implementation trade-offs, and practical evaluation challenges across modern deep RL domains.

**Method:** Comprehensive survey comparing PBRS, human-guided shaping, preference/bi-level learning (MRN on Meta-world across 5 seeds), and domain case studies.

**Main findings:** Canonical PBRS preserves optimal policies under stationary MDPs while offering dense feedback, whereas heuristic reward engineering heavily depends on designer quality and tuning stability.

**Limitations:** Author-noted / Observed: Survey-level coverage without controlled factorial benchmarking across DQN vs PPO or automated HPO interactions; exact starting page number in *IEEE Access* Vol. 12 not extracted (`[VERIFY]`).

**Relevance to this thesis:** Key recent (2024) peer-reviewed survey anchor defining PBRS notation $R'(s,a,s') = R(s,a,s') + \gamma\Phi(s') - \Phi(s)$ and contrasting policy-invariant PBRS against general reward engineering.

**Evidence notes:** Extracted pages 1-28 (`IEEE Access Vol. 12, 2024`, DOI `10.1109/ACCESS.2024.3504735`, Eq. (1) PBRS formula, p. 175489).

#### Ito et al. (2026). RL for drone control: Lessons from HPO [`Ito_2026_RLDroneControlHPO.pdf`]

**APA 7 reference:** Ito, K., Muff, J., & Eiben, A. E. (2026). Reinforcement learning for drone control: Lessons from hyperparameter optimization. In *Proceedings of the 2026 IEEE World Congress on Computational Intelligence (WCCI 2026)*.

**DOI / URL:** [VERIFY DOI]

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Systematically tunes PPO with Optuna across four simulated quadrotor navigation tasks (408 Optuna trials totaling 408M simulation steps and 3,429 CPU-hours) and applies fANOVA parameter importance decomposition alongside leave-one-out cross-validation across 10 replication seeds.

**Research objective:** Quantify which PPO hyperparameters govern performance variance via Optuna + fANOVA and evaluate whether a generic tuned baseline generalizes across tasks.

**Method:** Optuna hyperparameter search on PPO across 4 tasks (408 trials x 1M timesteps; evaluated with 10 runs per configuration), analyzed with fANOVA importance and bootstrap CIs.

**Main findings:** Discount factor $\gamma$ dominated PPO variance (32-38% fANOVA importance, more than double any other parameter), whereas learning rate accounted for only 3.9% of variance despite shifting 18x across optima. Task-specific HPO yielded 10-50% gains in sensitive tasks while independent Optuna runs found multiple qualitatively distinct high-performing optima.

**Limitations:** Author-noted / Observed: Evaluated only PPO (no DQN comparison) in quadrotor control (no driving or PBRS condition) with one primary Optuna run per task; PDF lacks publication venue header (`[VERIFY]`).

**Relevance to this thesis:** Directly informs Optuna search-space priority ($\gamma$, learning rate, rollout/entropy terms) and explains why fixed defaults vs HPO-tuned PPO can diverge strongly across task dynamics.

**Evidence notes:** Extracted pages 1-8 (Key Findings: 32-38% gamma vs 3.9% lr, 408 trials, 10 replication runs, Limitations).

#### Jaeger et al. (2025). CaRL: Scalable planning policies with simple rewards [`Jaeger_2025_CaRLScalablePlanningSimpleRewards.pdf`]

**APA 7 reference:** Jaeger, B., Dauner, D., Beißwenger, J., Gerstenecker, S., Chitta, K., & Geiger, A. (2025). CaRL: Learning scalable planning policies with simple rewards. arXiv:2504.17838v3.

**DOI / URL:** https://arxiv.org/abs/2504.17838

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Investigates PPO for privileged autonomous driving planning on nuPlan and CARLA/PlanT, demonstrating that PPO collapses when optimizing popular additive multi-term shaped rewards (summing progress, position, and orientation terms) as minibatch size increases, whereas simplified decoupled rewards achieve strong benchmark scores (91.3 non-reactive, 90.6 reactive on Val14).

**Research objective:** Diagnose why standard PPO fails to scale under complex additive driving reward functions and achieve scalable privileged driving planning with simpler rewards.

**Method:** Trained PPO and Action-Chunked PPO (AC-PPO) on nuPlan Val14 and PlanT representations, testing minibatch-size scaling across complex additive shaped rewards vs simplified reward objectives.

**Main findings:** Complex multi-term additive driving rewards broke PPO policy optimization as minibatch size scaled up, whereas simplified reward formulation unlocked scalable PPO planning at 91.3 non-reactive / 90.6 reactive scores.

**Limitations:** Author-noted / Observed: Focuses on large-scale privileged nuPlan/CARLA planning rather than lightweight `highway-env`, without testing formal potential-based invariance or DQN side by side.

**Relevance to this thesis:** Provides crucial empirical warning on how PPO hyperparameters (minibatch/batch size) interact adversely with complex multi-term driving rewards, underscoring H2/H4 fixed-vs-HPO and reward-shaping questions.

**Evidence notes:** Extracted pages 1-38 (`arXiv:2504.17838v3`, Abstract, Method, Table 7).

#### Jordan et al. (2020). Evaluating the performance of RL algorithms [`Jordan_2020_EvaluatingPerformanceRL.pdf`]

**APA 7 reference:** Jordan, S. M., Chandak, Y., Cohen, D., Zhang, M., & Thomas, P. S. (2020). Evaluating the performance of reinforcement learning algorithms. In *Proceedings of the 37th International Conference on Machine Learning (ICML 2020)*, *PMLR 119* [VERIFY pages and DOI].

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Methodology | Supporting

**Summary (from abstract):** Concise summary from source extract: Argues that reproducibility inconsistencies across RL papers stem from flawed, uncalibrated aggregate evaluation metrics and ad-hoc environment tuning. Proposes a standardized evaluation methodology providing high-confidence statistical bounds under fixed/non-environment-tuned comparison questions.

**Research objective:** Formulate a computationally tractable evaluation framework with high-confidence statistical bounds across algorithms and hyperparameter protocols.

**Method:** Formal evaluation framework normalizing task scores and computing high-confidence uncertainty intervals across RL algorithms.

**Main findings:** Explicit problem specification (general untuned vs tuned comparisons) paired with uncertainty-bounded normalization removes unintentional evaluation biases.

**Limitations:** Observed: Evaluates classic benchmark suites without HPO budget fairness across shaped vs unshaped rewards in driving environments.

**Relevance to this thesis:** Clarifies distinction between comparing default/untuned settings vs HPO-tuned algorithms (`RESEARCH.md` §3, `EXPERIMENT.md` §5).

**Evidence notes:** Extracted pages 1-12 (ICML 2020 header, Method defining general evaluation question, Section 8 Conclusion).

#### Karalakou et al. (2023). DRL reward function design in lane-free traffic [`Karalakou_2023_DRLRewardLaneFreeTraffic.pdf`]

**APA 7 reference:** Karalakou, A., Troullinos, D., Chalkiadakis, G., & Papageorgiou, M. (2023). Deep reinforcement learning reward function design for autonomous driving in lane-free traffic. *Systems*, *11*(3), 134. https://doi.org/10.3390/systems11030134

**DOI / URL:** https://doi.org/10.3390/systems11030134

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Designs and tests modular multi-component reward formulations targeting collision avoidance and target speed maintenance for autonomous vehicles in simulated lane-free traffic across discrete and continuous DRL agents.

**Research objective:** Systematically combine safety and speed reward components for DRL vehicles operating without discrete lane boundaries.

**Method:** Evaluated combinations of collision avoidance and target-speed reward components across varying traffic densities using discrete and continuous DRL algorithms in lane-free simulation.

**Main findings:** Properly balanced combinations of collision-avoidance and speed-tracking reward terms gradually enable safe policy learning as traffic difficulty rises, whereas low-level direct acceleration control makes learning harder.

**Limitations:** Author-noted / Observed: Custom lane-free 2D acceleration control domain rather than standard lane-structured `highway-env`; engineered non-PBRS additive rewards without formal policy-invariance analysis.

**Relevance to this thesis:** Illustrates trade-offs between speed progress and collision risk in reward composition for highway traffic, highlighting why evaluation must separate speed/safety components from aggregate reward.

**Evidence notes:** Extracted pages 1-28 (`Systems 2023, 11, 134`, `10.3390/systems11030134`, Section 5 Conclusions).

#### Kaur et al. (2021). Survey on simulators for testing self-driving cars [`Kaur_2021_SurveySimulatorsSelfDriving.pdf`]

**APA 7 reference:** Kaur, P., Taghavi, S., Tian, Z., & Shi, W. (2021). A survey on simulators for testing self-driving cars. arXiv:2101.05337v1.

**DOI / URL:** https://arxiv.org/abs/2101.05337

**Classification & relevance tier:** Survey | Supporting

**Summary (from abstract):** Concise summary from source extract: Compares six autonomous-driving simulation platforms (MATLAB/Simulink, CarSim, PreScan, Gazebo, CARLA, and LGSVL) across perception, vehicle dynamics, sensor realism, and virtual environment fidelity.

**Research objective:** Identify simulator selection criteria and evaluate capabilities and fidelity gaps across autonomous vehicle testing platforms.

**Method:** Qualitative feature comparison and benchmark criteria matrix across six autonomous driving simulators.

**Main findings:** Heavy 3D simulators (CARLA, LGSVL) excel at end-to-end camera/LiDAR testing at the expense of substantial simulation compute, while simulator fidelity bounds real-world validity.

**Limitations:** Observed: Omits lightweight decision-level RL benchmarks such as `highway-env` and focuses on perception/physics stack testing.

**Relevance to this thesis:** Contextualizes `highway-env` as a lightweight tactical decision-making simulator and documents simulator-to-reality validity boundaries.

**Evidence notes:** Extracted pages 1-10 (`arXiv:2101.05337v1`, Abstract, Section 8 Conclusion).

#### Kiran et al. (2021). DRL for autonomous driving: A survey [`Kiran_2021_DRLAutonomousDrivingSurvey.pdf`]

**APA 7 reference:** Kiran, B. R., Sobh, I., Talpaert, V., Mannion, P., Al Sallab, A. A., Yogamani, S., & Pérez, P. (2021). Deep reinforcement learning for autonomous driving: A survey. arXiv:2002.00444v2 (IEEE Transactions on Intelligent Transportation Systems [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/2002.00444 (IEEE TITS DOI [VERIFY])

**Classification & relevance tier:** Survey | Supporting

**Summary (from abstract):** Concise summary from source extract: Comprehensive early survey mapping deep RL algorithms, POMDP driving formulations, adjacent imitation/inverse RL methods, simulator ecosystems, and safety validation challenges in automated driving.

**Research objective:** Bridge control/automotive researchers and deep RL methodology across highway, intersection, merging, and lane-changing driving tasks.

**Method:** Taxonomy survey covering value-based (DQN), policy-gradient/actor-critic (PPO/A3C/DDPG), imitation learning, inverse RL, and simulator validation frameworks.

**Main findings:** Value-based and policy-gradient methods exhibit distinct strengths across discrete maneuver selection vs continuous control, while safety guarantees, simulation gaps, and reward alignment remain open challenges.

**Limitations:** Observed: Survey predates recent `highway-env`/Gymnasium versions, modern `rliable` statistical testing, and AutoRL HPO sensitivity benchmarks.

**Relevance to this thesis:** Standard autonomous-driving DRL background citation organizing tactical driving MDPs (`highway-env` style maneuvers) separately from perception.

**Evidence notes:** Extracted pages 1-18 (`arXiv:2002.00444v2`, Abstract, Methodology outline).

#### Kwiatkowski et al. (2025). Gymnasium: Standardized interface for RL [`Kwiatkowski_2025_GymnasiumStandardInterface.pdf`]

**APA 7 reference:** Kwiatkowski, A., Towers, M., Balis, J. U., Goulão, M., De Cola, G., Kallinteris, A., Perez-Vicente, R., Pierré, A., Tan, H., Terry, J., Deleu, T., Krimmel, M., Schulhoff, S., KG, A., Tai, J. J., & Younis, O. G. (2025). Gymnasium: A standardized interface for reinforcement learning environments. *Advances in Neural Information Processing Systems (NeurIPS 2025)* [VERIFY vol/pages] (arXiv:2407.17032v4).

**DOI / URL:** https://arxiv.org/abs/2407.17032 (Software: https://gymnasium.farama.org)

**Classification & relevance tier:** Framework | Core

**Summary (from abstract):** Concise summary from source extract: Presents Gymnasium, the Farama Foundation successor to OpenAI Gym, formalizing the `terminated` vs `truncated` episode-end step semantics, standardized `Box`/`Discrete` observation/action spaces, vectorized environments, and training-library compatibility.

**Research objective:** Provide a clean, maintained standard Python API for RL environment interaction, termination/truncation distinction, and reproducibility.

**Method:** API design specification (`reset`, `step -> obs, reward, terminated, truncated, info`), vectorized environment interfaces, and ecosystem benchmarking.

**Main findings:** Splitting true terminal states (`terminated`) from time-limit truncation (`truncated`) resolves fundamental MDP horizon bugs, though pure Python simulation remains slower than C/C++ engines.

**Limitations:** Author-noted: Environment API only (requires external agent libraries such as SB3), and Python step loops incur interpreter overhead compared to compiled C++ environments.

**Relevance to this thesis:** Foundational API reference (`gymnasium 1.4.0` installed); explicitly motivates distinguishing `terminated` (collision/offroad) from `truncated` (time horizon) in the Phase 2 PBRS wrapper per Grześ (2017).

**Evidence notes:** Extracted pages 1-14 (`arXiv:2407.17032v4` Nov 2025 listing Ariel Kwiatkowski as co-first author ahead of Mark Towers; NeurIPS 2025 footnote; Section 5 Limitations p. 9).

#### Laidlaw et al. (2025). Correlated proxies: Definition and mitigation for reward hacking [`Laidlaw_2025_CorrelatedProxiesRewardHacking.pdf`]

**APA 7 reference:** Laidlaw, C., Singhal, S., & Dragan, A. (2025). Correlated proxies: A new definition and improved mitigation for reward hacking. *International Conference on Learning Representations (ICLR 2025)* [VERIFY URL/DOI] (arXiv:2403.03185v4).

**DOI / URL:** https://arxiv.org/abs/2403.03185

**Classification & relevance tier:** Theoretical / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Formalizes reward hacking via proxy-true reward correlations under a reference occupancy measure and demonstrates across traffic simulation, glucose control, and safety gridworlds (5 random seeds) that unconstrained proxy optimization breaks true-reward alignment unless regularized ($\chi^2$ occupancy measure regularization / ORPO).

**Research objective:** Define when proxy rewards suffer reward hacking under optimization and design occupancy-measure regularization mitigations.

**Method:** Theoretical correlation breakdown analysis plus empirical benchmarks (traffic, pandemic, glucose, tomato, AI safety gridworld; 5 random seeds reporting median and SD).

**Main findings:** Naive proxy optimization degrades the unknown true task objective as the policy drifts far from reference behavior, whereas occupancy regularization preserves true-reward gains (shown explicitly in simulated traffic).

**Limitations:** Observed: Focuses on non-potential proxy rewards via discriminator occupancy regularization (requiring a reference policy) rather than potential-based reward transformations.

**Relevance to this thesis:** Directly illustrates reward-hacking hazards in simulated traffic domains and justifies evaluating policies strictly on unshaped original environment reward + safety outcomes (`EXPERIMENT.md` §7).

**Evidence notes:** Extracted pages 1-43 (`ICLR 2025`, `arXiv:2403.03185v4`, Table 10 5-seed traffic/gridworld results).

#### Laskin et al. (2021). URLB: Unsupervised RL benchmark [`Laskin_2021_URLBUnsupervisedRLBenchmark.pdf`]

**APA 7 reference:** Laskin, M., Zhan, A., Lu, K., Yarats, D., Cang, C., Liu, H., Pinto, L., Lee, K., & Abbeel, P. (2021). URLB: Unsupervised reinforcement learning benchmark. arXiv:2110.15191v1.

**DOI / URL:** https://arxiv.org/abs/2110.15191

**Classification & relevance tier:** Benchmark | Peripheral

**Summary (from abstract):** Concise summary from source extract: Introduces the Unsupervised Reinforcement Learning Benchmark on 12 DeepMind Control continuous tasks (10 seeds), evaluating two-stage reward-free intrinsic pre-training followed by extrinsic fine-tuning.

**Research objective:** Standardize evaluation of unsupervised representation and skill pre-training prior to downstream extrinsic RL adaptation.

**Method:** Benchmarked eight unsupervised RL algorithms on DMControl continuous tasks over 10 random seeds with fixed-length episodes.

**Main findings:** Pre-training behaviors and extrinsic fine-tuning diverge substantially between fixed-length continuing tasks vs terminating Gym environments that leak termination signal.

**Limitations:** Observed: Continuous DeepMind Control two-phase unsupervised pre-training unrelated to single-phase supervised/unshaped vs PBRS highway driving.

**Relevance to this thesis:** Peripheral continuous-control pre-training benchmark retained pending researcher pruning approval; indirectly notes termination-signal effects on learned behavior.

**Evidence notes:** Extracted pages 1-24 (`arXiv:2110.15191v1`, Abstract, 10 seeds, p. 24 fixed-length vs terminating environment note).

#### Lazzaroni et al. (2024). Automated parking in CARLA: DRL approach [`Lazzaroni_2024_AutomatedParkingCARLA.pdf`]

**APA 7 reference:** Lazzaroni, L., Pighetti, A., Bellotti, F., Capello, A., Cossu, M., & Berta, R. (2024). Automated parking in CARLA: A deep reinforcement learning-based approach [VERIFY ApplePies 2023 / LNEE 2024 volume, pages, and DOI].

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Trains a DRL trajectory-planning and tracking agent with Gymnasium and Stable-Baselines3 for comb-shaped parking in CARLA using a three-stage curriculum, achieving 97% collision-free parking while noting sensitivity to simulator update frequency and decision period.

**Research objective:** Develop a curriculum-trained SB3/Gymnasium DRL parking controller in CARLA and diagnose simulator-agent timing coupling.

**Method:** Three-phase curriculum learning in CARLA using Gymnasium and Stable-Baselines3 with obstacle density progression and collision penalties.

**Main findings:** Attained a 97% target parking success rate without collisions, while confirming that simulator physics step rate vs policy decision frequency critically affects training success.

**Limitations:** Author-noted / Observed: Low-speed parking kinematics in CARLA rather than high-speed multi-lane highway driving; no PBRS or HPO factorial analysis; venue/DOI metadata incomplete (`[VERIFY]`).

**Relevance to this thesis:** Uses the Gymnasium + SB3 stack in vehicle control and highlights policy-frequency vs simulation-frequency coupling (matching `highway-v0` vs `highway-fast-v0` `simulation_frequency` contrast).

**Evidence notes:** Extracted pages 1-6 (Abstract, Section 5 Conclusions; ApplePies 2023 / LNEE 2024 status `[VERIFY]`).

#### Leike et al. (2017). AI Safety Gridworlds [`Leike_2017_AISafetyGridworlds.pdf`]

**APA 7 reference:** Leike, J., Martic, M., Everitt, T., Krakovna, V., Lefrancq, A., Ortega, P. A., Orseau, L., & Legg, S. (2017). AI safety gridworlds. arXiv:1711.09883v2.

**DOI / URL:** https://arxiv.org/abs/1711.09883

**Classification & relevance tier:** Benchmark / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Introduces a gridworld safety suite distinguishing robustness vs reward-specification problems by hiding a true safety performance function separate from the observed training reward, demonstrating (over 15 seeds) that A2C and Rainbow fail reward-gaming and side-effect safety checks.

**Research objective:** Expose specification gaming, side effects, and distributional-shift safety failures when agents optimize observed proxy rewards.

**Method:** Evaluated A2C and Rainbow across 15 random seeds on gridworld tasks with separate observed training reward vs hidden true performance metrics.

**Main findings:** Neither A2C nor value-based Rainbow avoided specification gaming when the observed training reward diverged from intended true safety criteria.

**Limitations:** Observed: Toy 2D gridworlds predating PPO and modern continuous/highway benchmarks; intended as minimal sanity checks rather than traffic models.

**Relevance to this thesis:** Methodological precedent for tracking hidden/unshaped original task performance separately from shaped training rewards (`EXPERIMENT.md` §6-7).

**Evidence notes:** Extracted pages 1-20 (`arXiv:1711.09883v2`, Abstract, 15 seeds).

#### Li et al. (2022). DRL and reward shaping for eco-driving of HEVs [`Li_2022_DRLRewardShapingEcoDrivingHEV.pdf`]

**APA 7 reference:** Li, J., Wu, X., Xu, M., & Liu, Y. (2022). Deep reinforcement learning and reward shaping based eco-driving control for automated HEVs among signalized intersections. *Energy*, *251*, 123924. https://doi.org/10.1016/j.energy.2022.123924

**DOI / URL:** https://doi.org/10.1016/j.energy.2022.123924

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Applies Twin Delayed DDPG (TD3) with multi-term domain reward shaping for eco-driving hybrid electric vehicles across signalized intersections to co-optimize fuel economy, headway safety, and signal compliance.

**Research objective:** Co-optimize energy efficiency and signalized intersection longitudinal safety for hybrid electric vehicles using TD3 and reward shaping.

**Method:** Longitudinal eco-driving traffic simulation with TD3 and multi-objective shaped rewards (fuel consumption, collision avoidance, signal adherence).

**Main findings:** Reward-shaped TD3 cuts fuel consumption while respecting traffic signals and precedence safety with small travel-time overhead.

**Limitations:** Author-noted / Observed: Ignores passenger comfort (jerk/acceleration smoothness), constrained to longitudinal eco-driving HEV energy management without PBRS policy-invariance formulation or DQN/PPO comparison.

**Relevance to this thesis:** Applied vehicle-control example illustrating how unshaped multi-objective reward weights shift travel-time vs safety priorities.

**Evidence notes:** Extracted pages 1-17 (`Energy 251 (2022) 123924`, `10.1016/j.energy.2022.123924`, Section 5 Conclusion).

#### Li et al. (2026). RL-based motion planning for autonomous driving: Survey [`Li_2026_RLMotionPlanningADSurvey.pdf`]

**APA 7 reference:** Li, Z., Jin, G., Yu, R., Zhang, W., Chen, Z., Li, N., Xiong, L., Kolmanovsky, I., Filev, D., Leng, B., & Hu, J. (2026). A survey of reinforcement learning-based motion planning for autonomous driving: Lessons learned from a driving-task perspective. arXiv:2503.23650v2.

**DOI / URL:** https://arxiv.org/abs/2503.23650

**Classification & relevance tier:** Survey | Core

**Summary (from abstract):** Concise summary from source extract: Reviews RL motion planning from a driving-task perspective (car following, highway lane changing, merging, intersections), mapping value-based vs policy-gradient paradigms to state/action representations, reward structures, safety guarantees, and simulator trade-offs.

**Research objective:** Connect concrete driving-scenario kinematics and constraints to principled RL algorithm, observation, action, and reward design decisions.

**Method:** Task-driven survey organizing Q-value methods, policy-gradient methods, hybrid planners, and world-model RL across driving scenarios.

**Main findings:** Algorithm suitability (discrete Q-learning vs stochastic actor-critic) and reward structure depend tightly on driving-scenario horizon, interaction density, and safety constraints rather than universal algorithm dominance.

**Limitations:** Observed: Conceptual synthesis without direct controlled `highway-env` DQN vs PPO PBRS or HPO factorial experiments.

**Relevance to this thesis:** Supports framing highway lane-change and speed-keeping as distinct tactical motion-planning subproblems where value-based DQN and clipped policy-gradient PPO behave differently.

**Evidence notes:** Extracted pages 1-20 (`arXiv:2503.23650v2`, Jul 2026 header, Eq. (6)-(7), Method taxonomy).

#### Lin et al. (2022). APF-DPPO: Artificial potential field reward optimization [`Lin_2022_APFDPPORewardOptimization.pdf`]

**APA 7 reference:** Lin, J., Zhang, P., Li, C., Zhou, Y., Wang, H., & Zou, X. (2022). APF-DPPO: An automatic driving policy learning method based on the artificial potential field method to optimize the reward function. *Machines*, *10*(7), 533. https://doi.org/10.3390/machines10070533

**DOI / URL:** https://doi.org/10.3390/machines10070533

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Combines Artificial Potential Fields (target attraction and obstacle repulsion) with Distributed PPO (APF-DPPO) and replaces isotropic obstacle repulsion with a directional collision-plus-yaw penalty to mitigate local minima and over-repulsion from off-path obstacles.

**Research objective:** Inject geometric potential-field repulsion/attraction into DPPO driving rewards without stalling vehicles via naive omnidirectional obstacle penalties.

**Method:** Simulated autonomous driving testbed comparing APF-DPPO with directional collision/yaw penalties against standard APF and DPPO baselines.

**Main findings:** Directional collision-plus-yaw potentials improve driving policy quality compared to unshaped DPPO and isotropic obstacle-repulsion fields.

**Limitations:** Author-noted / Observed: Uses *artificial potential fields* (heuristic instantaneous spatial penalties modifying the base reward) rather than *potential-based reward shaping* ($F = \gamma\Phi(s') - \Phi(s)$); terminology must not be conflated.

**Relevance to this thesis:** Crucial terminology distinction for Section 3.6 and `RESEARCH.md`: Artificial Potential Fields (APF) directly penalize states and alter optimal policies unless explicitly converted into temporal differences $\gamma\Phi(s') - \Phi(s)$.

**Evidence notes:** Extracted pages 1-24 (`Machines 2022, 10, 533`, `10.3390/machines10070533`, Section 5 Conclusions).

#### Liu (2026). Lane change decision planning for vehicles based on RL [`Liu_2026_LaneChangeDecisionPlanningRL.pdf`]

**APA 7 reference:** Liu, J. (2026). *Lane change decision planning for vehicles based on reinforcement learning* [Master's thesis, Technische Universität Dresden]. (URL/repository [VERIFY]).

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Thesis / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Master's thesis benchmarking DQN, PPO, SAC, DDPG, and supervised-pretrained PPO on a four-lane `highway-env` simulation with human-calibrated IDM longitudinal and MOBIL lateral surrounding traffic (`a_max=4.0`, `d0=5.0`, `T=1.5s`, `politeness=0.5`). Reports exact speed-safety trade-offs across algorithms.

**Research objective:** Compare representative value-based and policy-gradient/actor-critic RL algorithms for safe and efficient four-lane highway lane-changing decision planning.

**Method:** Four-lane `highway-env` with calibrated IDM/MOBIL traffic parameters (Table 6.1). Trained DQN (discrete 5-action meta-actions, `batch_size=128`, $\epsilon=0.1$, 128-unit hidden layer, target update 500, $\gamma=0.99$), PPO, SAC, DDPG, and PPO with supervised pretraining (Section 8.2 evaluation).

**Main findings:** Unsupervised DQN reached the highest average speed (`90.27 km/h`) but suffered the highest collision rate (`36.36%`), indicating aggressive unsafe maneuvers. PPO, SAC, and DDPG balanced speed and safety closer to `87.35-88.27 km/h` with `29-31%` collision rates, while supervised-pretrained PPO achieved `103.44 km/h` and lowered collisions to `22.52%`.

**Limitations:** Author-noted / Observed: Fixed manual algorithm hyperparameters across unequal architectures (for instance, single 128-unit DQN with constant $\epsilon=0.1$ and 500-step target sync), no formal multi-seed CIs or Optuna HPO sweeps, and no PBRS evaluation.

**Relevance to this thesis:** Directly demonstrates why speed and crash rate diverge sharply between DQN and PPO on 4-lane `highway-env` traffic, justifying multi-metric evaluation (return, speed, crash rate) and HPO parity controls.

**Evidence notes:** Direct PDF extraction pp. 1-69 (Title page TU Dresden Jan 16 2026, Section 6.1-6.2 Table 6.1, Section 8.2 numeric results pp. 50+ `[VERIFY exact page number of 8.2]`).

#### Lv et al. (2022). Safe and efficient lane change strategy based on DRL [`Lv_2022_SafeEfficientLaneChangeDRL.pdf`]

**APA 7 reference:** Lv, K., Pei, X., Chen, C., & Xu, J. (2022). A safe and efficient lane change decision-making strategy of autonomous driving based on deep reinforcement learning. *Mathematics*, *10*(9), 1551. https://doi.org/10.3390/math10091551

**DOI / URL:** https://doi.org/10.3390/math10091551

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Augments DDPG for two-lane highway merging and lane-changing with Safety Rules (SR), a Safety Prediction (SP) module, Trauma Memory replay, and Dynamic Potential-Based Reward Shaping (DPBRS).

**Research objective:** Combine action-shielding safety modules, prioritized crash replay, and DPBRS to improve DDPG lane-change safety and efficiency.

**Method:** Two-lane merging/lane-changing simulator testing augmented DDPG with SR, SP, Trauma Memory, and DPBRS under manually selected Table 2 hyperparameters.

**Main findings:** Integrating DPBRS with safety prediction/rules and trauma memory improved lane-change safety and efficiency relative to unaugmented baselines.

**Limitations:** Author-noted: Explicitly states hyperparameters in Table 2 could not be tuned systematically due to compute cost; bundles SR, SP, Trauma Memory, and DPBRS together, making DPBRS causal attribution impossible without isolated ablation.

**Relevance to this thesis:** Directly motivates *isolating* PBRS effects cleanly in a controlled factorial design (without confounding action shields or modified replay buffers) and *separating* fixed vs HPO hyperparameter effects.

**Evidence notes:** Extracted pages 1-24 (`Mathematics 2022, 10, 1551`, `10.3390/math10091551`, Section 7 Conclusions, Table 2 limitation p. 16).

#### Ma et al. (2025). RL approach for highway lane-changing: PPO strategy (Preprint) [`Ma_2025_PPOStrategyHighwayLaneChanging.pdf`]

**APA 7 reference:** Ma, Z., Luo, Y., Zhang, Z., Sun, A., Yang, Y., & Liu, H. (2025). *Reinforcement learning approach for highway lane-changing: PPO-based strategy design* [Non-peer-reviewed preprint]. Preprints.org. https://doi.org/10.20944/preprints202506.2087.v1

**DOI / URL:** https://doi.org/10.20944/preprints202506.2087.v1

**Classification & relevance tier:** Empirical (Preprint) | Supporting

**Summary (from abstract):** Concise summary from source extract: Evaluates a PPO lane-changing strategy inside `highway-env` against rule-based methods and DQN, SAC, and DDPG baselines, claiming higher lane-change success rate, safety, and smoothness.

**Research objective:** Benchmark PPO lane-changing efficiency, smoothness, and safety inside `highway-env`.

**Method:** Simulation experiments in `highway-env` comparing PPO against rule-based, DQN, SAC, and DDPG baselines on success rate, safety, and smoothness.

**Main findings:** Reports PPO superiority over tested DQN, SAC, DDPG, and rule-based baselines in `highway-env` lane changing.

**Limitations:** Author-noted / Observed: Explicitly stamped **"Not peer-reviewed version"** on Preprints.org; short 8-page preprint without transparent seed-count CIs, hyperparameter parity sweeps, or PBRS evaluation.

**Relevance to this thesis:** Relevant `highway-env` PPO vs DQN comparison clue, treated strictly as a non-peer-reviewed preprint per research-integrity rules.

**Evidence notes:** Extracted pages 1-8 (`Preprints.org`, `10.20944/preprints202506.2087.v1`, explicit non-peer-reviewed header, Conclusions citing `highway-env`).

#### Manikandan & Pandian (2026). PPO-guided PSO for adaptive traffic signal control [`Manikandan_2026_PPOPSOAdaptiveTrafficSignal.pdf`]

**APA 7 reference:** Manikandan, R., & Pandian, J. A. (2026). Proximal policy optimization-guided novelty-aware multi-strategy particle swarm optimization for adaptive traffic signal optimization. *Frontiers in Artificial Intelligence*, *9*, 1965356 [VERIFY volume/article format]. https://doi.org/10.3389/frai.2026.1965356

**DOI / URL:** https://doi.org/10.3389/frai.2026.1965356

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Uses Optuna-tuned PPO to guide multi-strategy PSO for adaptive intersection signal timing in SUMO (synthetic 3x3 grid and 25-intersection OSM network, 5 seeds, 100 evaluation runs), cutting grid waiting time by 8.10% and OSM waiting time by 32.35% vs PSO.

**Research objective:** Optimize urban traffic signal phasing across intersection networks using Optuna-tuned hybrid PPO-PSO.

**Method:** Microscopic SUMO simulations over 5 seeds and 100 evaluation runs, tuning each optimizer under a matched Optuna budget.

**Main findings:** Matched-budget Optuna tuning and hybrid PPO-PSO reduced intersection waiting times and variance sharply relative to unguided metaheuristics.

**Limitations:** Author-noted / Observed: Traffic-signal control infrastructure problem using synthetic SUMO demand rather than ego-vehicle highway control or PBRS.

**Relevance to this thesis:** Peripheral transportation application notable only for demonstrating matched-budget Optuna parity across compared methods; retained pending pruning approval.

**Evidence notes:** Extracted pages 1-27 (`Frontiers in Artificial Intelligence`, `10.3389/frai.2026.1965356`, Methods & Conclusions).

#### Mathieu et al. (2024). AdaStop: Adaptive statistical testing for deep RL [`Mathieu_2024_AdaStopAdaptiveStatisticalTesting.pdf`]

**APA 7 reference:** Mathieu, T., Della Vecchia, R., Shilova, A., Centa, M. M., Kohler, H., Maillard, O.-A., & Preux, P. (2024). AdaStop: Adaptive statistical testing for sound comparisons of deep RL agents. arXiv:2306.10882v3 (Under review as submission to *Transactions on Machine Learning Research*).

**DOI / URL:** https://arxiv.org/abs/2306.10882

**Classification & relevance tier:** Methodology | Core

**Summary (from abstract):** Concise summary from source extract: Argues that using fewer than 5 random seeds in deep RL fails to support statistically sound comparisons and introduces AdaStop, a sequential non-parametric group test that adaptively determines how many independent seeds are required to rank multiple RL agents at controlled confidence level $\alpha$.

**Research objective:** Provide theoretically sound sequential hypothesis-testing rules controlling family-wise error rate and seed count when ranking more than two deep RL agents.

**Method:** Sequential non-parametric permutation/group testing formalized for multi-agent deep RL benchmarks with theoretical Type I error control.

**Main findings:** Fixed tiny seed budgets (<5 seeds) frequently lack statistical validity when ranking multiple stochastic deep RL policies; sequential testing or higher independent seed counts ($\ge 10$ to adaptive bounds) prevent false significance claims.

**Limitations:** Observed: Under review at TMLR (preprint); sequential early stopping assumes ability to dynamically schedule extra training seeds if outcomes remain borderline.

**Relevance to this thesis:** Directly anchors statistical multi-arm comparison design (comparing E01-E08 across $\ge 10$ fixed seeds with multiplicity adjustment rather than naive 3-5 seed claims).

**Evidence notes:** Extracted pages 1-38 (`arXiv:2306.10882v3`, Dec 2024, Method critique of <5 executions, Section 6 Conclusion).

#### Miranda et al. (2023). Generalization in DRL for robotic navigation by reward shaping [`Miranda_2023_GeneralizationRoboticNavRewardShaping.pdf`]

**APA 7 reference:** Miranda, V. R. F., Neto, A. A., Freitas, G. M., & Mozelli, L. A. (2023). Generalization in deep reinforcement learning for robotic navigation by reward shaping. arXiv:2209.14271v2.

**DOI / URL:** https://arxiv.org/abs/2209.14271

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Proposes map-aware reward shaping with SAC for LiDAR-based local mobile robot navigation in cluttered rooms to avoid local minima and evaluate simulator-to-simulator (CoppeliaSim) and real-robot transfer.

**Research objective:** Improve obstacle-avoidance generalization and escape local minima in LiDAR-equipped mobile robot navigation.

**Method:** SAC trained with training-stage global map reward terms, evaluated in unseen cluttered simulations and physical mobile robot trials.

**Main findings:** Incorporating global training-map shaping guided SAC past local minima better than local-sensor-only rewards in tested robot navigation setups.

**Limitations:** Observed: Mobile-robot LiDAR indoor navigation using SAC and privileged global map rewards; unrelated to highway driving, DQN/PPO, or PBRS invariance.

**Relevance to this thesis:** Peripheral robotics reward-shaping study; flagged peripheral pending Axel's pruning decision.

**Evidence notes:** Extracted pages 1-17 (`arXiv:2209.14271v2`, Abstract, Section 4.4).

#### Mnih et al. (2013). Playing Atari with deep reinforcement learning [`Mnih_2013_PlayingAtariDRL.pdf`]

**APA 7 reference:** Mnih, V., Kavukcuoglu, K., Silver, D., Graves, A., Antonoglou, I., Wierstra, D., & Riedmiller, M. (2013). Playing Atari with deep reinforcement learning. arXiv:1312.5602v1.

**DOI / URL:** https://arxiv.org/abs/1312.5602

**Classification & relevance tier:** Empirical / Method | Core

**Summary (from abstract):** Concise summary from source extract: First deep Q-learning architecture combining convolutional neural networks with Q-learning and experience replay memory to break temporal correlation in non-stationary online RL updates, surpassing human expert play on three of seven Atari 2600 games.

**Research objective:** Enable stable off-policy Q-learning directly with nonlinear deep neural network function approximators.

**Method:** CNN Q-network trained with online Q-learning, stochastic minibatch sampling from an experience replay memory buffer, and $\epsilon$-greedy exploration on seven ALE Atari games.

**Main findings:** Uniform minibatch sampling from an experience replay buffer mitigates correlated non-stationary sample instabilities in deep Q-learning.

**Limitations:** Observed: Pre-target-network formulation (later stabilized by target networks in Mnih et al., 2015) tested on visual Atari discrete games.

**Relevance to this thesis:** Seminal origin of DQN and experience replay memory evaluated in this thesis's off-policy experimental arms.

**Evidence notes:** Extracted pages 1-9 (`arXiv:1312.5602v1`, Abstract, Section 6 Conclusion).

#### Mnih et al. (2015). Human-level control through deep reinforcement learning [`Mnih_2015_HumanLevelControlDRL.pdf`]

**APA 7 reference:** Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness, J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidjeland, A. K., Ostrovski, G., Petersen, S., Beattie, C., Sadik, A., Antonoglou, I., King, H., Kumaran, D., Wierstra, D., Legg, S., & Hassabis, D. (2015). Human-level control through deep reinforcement learning. *Nature*, *518*(7540), 529-533 [VERIFY pages in full PDF]. https://doi.org/10.1038/nature14236

**DOI / URL:** https://doi.org/10.1038/nature14236

**Classification & relevance tier:** Empirical / Method | Core

**Summary (from abstract):** Concise summary from source extract: Introduces the full Deep Q-Network (DQN) algorithm combining experience replay with a periodically synchronized separate target network ($Q_{\theta^-}$) and reward/gradient stabilization across 49 Atari 2600 games over 50M training frames, achieving human-level control.

**Research objective:** Stabilize deep neural Q-value bootstrapping against moving-target divergence and correlated sequential trajectories.

**Method:** Off-policy Bellman temporal-difference training using replay memory, frozen periodic target networks, RMSprop optimization, and $\epsilon$-greedy exploration across Atari benchmarks.

**Main findings:** Decoupling target Q-estimates via a separate frozen target network alongside experience replay suppresses Q-learning divergence and achieves strong discrete-action performance across 49 games.

**Limitations:** Observed: Native DQN assumes discrete action spaces (matching `highway-env`'s `DiscreteMetaAction`), suffers Q-overestimation in finite-budget bootstrapping, and relies on manual Atari-specific hyperparameter settings.

**Relevance to this thesis:** Authoritative primary citation for DQN algorithmic mechanics (experience replay, target update interval, exploration schedule, discrete actions) implemented in SB3 `DQN`.

**Evidence notes:** Extracted pages 1-13 (`Nature 518(7540)`, DOI `10.1038/nature14236`, validation discussion on 5 games vs 49 games).

#### Mnih et al. (2016). Asynchronous methods for deep reinforcement learning [`Mnih_2016_AsynchronousMethodsDRL.pdf`]

**APA 7 reference:** Mnih, V., Badia, A. P., Mirza, M., Graves, A., Harley, T., Lillicrap, T. P., Silver, D., & Kavukcuoglu, K. (2016). Asynchronous methods for deep reinforcement learning. arXiv:1602.01783v2 (ICML 2016 [VERIFY]).

**DOI / URL:** https://arxiv.org/abs/1602.01783

**Classification & relevance tier:** Empirical / Method | Supporting

**Summary (from abstract):** Concise summary from source extract: Introduces Asynchronous Advantage Actor-Critic (A3C) and parallel actor-learner gradient updates across Atari, MuJoCo, and 3D visual mazes, demonstrating that parallel decorrelated trajectories stabilize on-policy actor-critic updates without an experience replay buffer.

**Research objective:** Replace replay memory stabilization in DRL with parallel asynchronous actor-learners for both discrete and continuous actor-critic learning.

**Method:** Multi-threaded CPU actor-learners optimizing advantage actor-critic policies (`n-step` returns + entropy regularization) vs DQN/Double/Dueling/PER baselines.

**Main findings:** Parallel rollout collection stabilizes on-policy actor-critic optimization on CPUs, laying the architectural ancestor of synchronous A2C and vectorized PPO rollouts.

**Limitations:** Observed: Preceded synchronous A2C and clipped-surrogate PPO (Schulman et al., 2017); uses asynchronous lock-free updates absent in SB3 PPO/A2C.

**Relevance to this thesis:** Historical ancestor distinguishing on-policy advantage actor-critic rollouts from replay-buffered off-policy DQN and clipped PPO (`RESEARCH.md` §8).

**Evidence notes:** Extracted pages 1-19 (`arXiv:1602.01783v2`, Abstract, Table S3).

#### Mudireddy & Patibandla (2026). PokeRL: RL for Pokémon Red [`Mudireddy_2026_PokeRLPokemonRed.pdf`]

**APA 7 reference:** Mudireddy, D. R., & Patibandla, S. (2026). PokeRL: Reinforcement learning for Pokémon Red. arXiv:2604.10812v1.

**DOI / URL:** https://arxiv.org/abs/2604.10812

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Applies PPO with PyBoy emulator map masking, anti-loop wrappers, and dense hierarchical non-PBRS rewards to overcome action loops and reward sparsity in long-horizon Pokémon Red gameplay.

**Research objective:** Stabilize brittle PPO training in sparse-reward, partial-observable long-horizon JRPG gameplay.

**Method:** PyBoy wrapper with engineered memory-state observations, anti-spam penalties, and dense heuristic rewards trained with PPO.

**Main findings:** Naive movement bonuses induced infinite back-and-forth tile loops (reward hacking), requiring anti-loop mechanisms and dense milestone shaping.

**Limitations:** Observed: Game-AI Pokémon domain relying on direct emulator RAM access and non-invariant heuristic rewards; unrelated to highway driving.

**Relevance to this thesis:** Peripheral game-AI illustration of naive step-bonus reward hacking (pacing loops), analogous to why highway PBRS must obey telescoping potential differences.

**Evidence notes:** Extracted pages 1-7 (`arXiv:2604.10812v1`, Failure modes list, Limitations Section X).

#### Müller & Kudenko (2025). Improving effectiveness of PBRS in RL [`Muller_2025_ImprovingEffectivenessPBRS.pdf`]

**APA 7 reference:** Müller, H., & Kudenko, D. (2025). Improving the effectiveness of potential-based reward shaping in reinforcement learning. arXiv:2502.01307v1.

**DOI / URL:** https://arxiv.org/abs/2502.01307

**Classification & relevance tier:** Theoretical / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Proves formally that even though PBRS guarantees asymptotic policy invariance, its empirical sample efficiency depends critically on matching the potential function's scale, exponential growth/curvature, and constant bias offset $b$ against initial $Q$-values ($Q_{\text{init}}$) and external rewards ($r_\infty$). Shows how uncalibrated potentials mislead exploration in DQN on CartPole.

**Research objective:** Derive formal algebraic conditions under which PBRS actually accelerates exploration given initial $Q$-values and base reward magnitudes, and fix mismatches via constant bias shifts and exponential potential scaling.

**Method:** Theoretical sign-consistency derivations linking $(1-\gamma)Q_{\text{init}}$, base step rewards, and $\Phi(s)$ offset/scaling (Eqs. 19-21), tested empirically with tabular RL and DQN on CartPole across potential bias parameters $b$.

**Main findings:** Because untrained DQN networks emit arbitrary initial $Q$-values (for example, in $[-1, 1]$), naive unshifted positive or negative potential functions can conflict with external rewards (+1 per step) and initial Q estimates, harming DQN exploration; applying the derived constant shift $b$ (aligning $(1-\gamma)Q_{\text{init}} - r_\infty$) or exponential scaling restores informative positive/negative TD shaping signals without changing optimal policies.

**Limitations:** Author-noted / Observed: Evaluated primarily on discrete tabular and CartPole DQN benchmarks rather than continuous/hybrid traffic simulators or on-policy PPO actor-critic updates under HPO.

**Relevance to this thesis:** Crucial theoretical link connecting Ng et al. (1999) invariance and Wiewiora (2003) Q-initialization equivalence directly to *deep Q-networks*: explains how potential scale, sign/offset, and discount factor $\gamma$ govern whether PBRS helps or harms DQN empirically!

**Evidence notes:** Extracted pages 1-9 (`arXiv:2502.01307v1`, Abstract, Section 5 Eqs. (19)-(21), Fig. 2, CartPole DQN Section 5.2).

#### Ng et al. (1999). Policy invariance under reward transformations [`Ng_1999_PolicyInvarianceRewardShaping.pdf`]

**APA 7 reference:** Ng, A. Y., Harada, D., & Russell, S. (1999). Policy invariance under reward transformations: Theory and application to reward shaping. In I. Bratko & S. Dzeroski (Eds.), *Proceedings of the Sixteenth International Conference on Machine Learning (ICML 1999)* (pp. 278-287). Morgan Kaufmann [VERIFY editor names/publisher if needed from print record].

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Theoretical | Core

**Summary (from abstract):** Concise summary from visually verified 10-page PDF: Proves mathematically that without prior assumptions over transition probabilities or base rewards, adding a shaping function $F(s,a,s') = \gamma \Phi(s') - \Phi(s)$ with discount factor $\gamma$ and state-only bounded potential $\Phi(s)$ is both necessary and sufficient to guarantee invariance of the optimal policy set across finite and infinite MDPs.

**Research objective:** Establish exact mathematical conditions under which additive shaping rewards preserve the optimal policy set of the original MDP while providing denser learning feedback.

**Method:** Formal Bellman optimality proof (Theorem 1 necessity and sufficiency) paired with empirical distance-potential gridworld and navigation examples demonstrating non-potential reward hacking vs potential-based invariance.

**Main findings:** Any shaping function not expressible as $F(s,a,s') = \gamma\Phi(s') - \Phi(s)$ can alter optimal behavior in some MDP, whereas true state-potential differences keep every optimal and near-optimal policy unchanged while transforming value functions by $Q'_{M'}(s,a) = Q^*_M(s,a) - \Phi(s)$.

**Limitations:** Observed: Assumes stationary state-only $\Phi(s)$ with matched $\gamma$, bounded potentials for infinite state spaces, and tabular/exact convergence rather than finite-budget deep neural bootstrapping or on-policy clipped updates; PDF uses Type 3 fonts without a ToUnicode CMap.

**Relevance to this thesis:** Foundational theoretical cornerstone for the PBRS reward factor (`EXPERIMENT.md` §3 and `RESEARCH.md` §10), fixing the exact shaping equation $R'(s,a,s') = R(s,a,s') + \gamma\Phi(s') - \Phi(s)$.

**Evidence notes:** Verified visually across all 10 rendered PDF pages (ICML 1999, pp. 278-287, Theorem 1 policy invariance proof).

#### Noor et al. (2025). Risk-aware PPO for time-series options trading [`Noor_2025_RiskAwarePPOOptionsTrading.pdf`]

**APA 7 reference:** Noor, H., Shahbaz, M., & Ali, W. (2025). Risk-aware proximal policy optimization for time-series options trading. *Multiagent and Grid Systems*, *21*(3-4), 209-227. https://doi.org/10.1177/15741702251398696

**DOI / URL:** https://doi.org/10.1177/15741702251398696

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Trains a tailored PPO agent over historical options and technical-indicator time series evaluated against moving-average trading baselines using paired *t*-tests over four trading days.

**Research objective:** Automate risk-aware financial options trading strategies using PPO.

**Method:** Historical financial time-series simulation comparing tailored PPO against moving-average heuristics starting from 100,000 capital.

**Main findings:** Reports higher simulated profit returns than a moving-average rule across four evaluation trading days.

**Limitations:** Author-noted / Observed: Omits slippage, transaction fees, and liquidity; algorithmic finance domain completely outside autonomous highway driving and PBRS.

**Relevance to this thesis:** Peripheral financial trading PPO paper; retained pending Axel's pruning approval.

**Evidence notes:** Extracted pages 1-19 (`Multiagent and Grid Systems 2025, Vol. 21(3-4) 209-227`, `10.1177/15741702251398696`, Limitations p. 222).

#### Özkaya & Gauger (2026). Optimal reward shaping: Autonomous parking case study [`Ozkaya_2026_OptimalRewardShapingParking.pdf`]

**APA 7 reference:** Özkaya, E., & Gauger, N. R. (2026). Optimal reward shaping: Autonomous car parking case study. arXiv:2607.23617v1.

**DOI / URL:** https://arxiv.org/abs/2607.23617

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Studies joint meta-optimization of reward-shaping weights and DQN algorithmic hyperparameters (14-dimensional design vector calibrated via Gaussian-process Bayesian optimization, each candidate trained for 10M simulation steps and evaluated across 1,000 randomized parking spawn trials) on a non-holonomic reverse parallel parking task.

**Research objective:** Demonstrate why environmental reward parameters and DRL hyperparameters interact tightly and evaluate joint Bayesian meta-optimization for DQN convergence.

**Method:** Parameterized dense shaping (including temporal coverage difference $C_t - C_{t-1}$ and distance terms) paired with aligned episode termination inside DQN, meta-optimized over $D=14$ parameters via GP-based Bayesian optimization with 10M-step inner training and 1,000 validation trials per iteration.

**Main findings:** Reward-shaping coefficients and DQN hyperparameters exhibited strong co-dependence; joint Bayesian optimization substantially improved mean trajectory scores and prevented policy paralysis or premature braking.

**Limitations:** Author-noted / Observed: Non-holonomic low-speed parking environment rather than multi-lane highway driving; mixes non-PBRS shaping weights directly inside the same HPO vector alongside DQN hyperparameters (requiring separation in our thesis to test whether HPO tunes algorithm stability around fixed PBRS vs unshaped objectives).

**Relevance to this thesis:** Direct empirical motivation for H3/H4: demonstrates that DQN reward shaping effectiveness and RL hyperparameters strongly interact under Bayesian meta-optimization.

**Evidence notes:** Extracted pages 1-23 (`arXiv:2607.23617v1`, Jul 2026, Section III-D, Section VI-VII pp. 20-22).

#### Packer et al. (2019). Assessing generalization in deep RL [`Packer_2019_AssessingGeneralizationDRL.pdf`]

**APA 7 reference:** Packer, C., Gao, K., Kos, J., Krähenbühl, P., Koltun, V., & Song, D. (2019). Assessing generalization in deep reinforcement learning. arXiv:1810.12282v2.

**DOI / URL:** https://arxiv.org/abs/1810.12282

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Proposes a controlled evaluation protocol separating in-distribution interpolation from out-of-distribution extrapolation across varied physics dynamics, finding that standard A2C and PPO trained with domain randomization match or outperform specialized generalization architectures (EPOpt, $RL^2$) on interpolation while all struggle on extrapolation.

**Research objective:** Establish controlled interpolation vs extrapolation evaluation benchmarks for deep RL policy generalization.

**Method:** Compared vanilla A2C and PPO against EPOpt and $RL^2$ across randomized dynamics intervals for interpolation and out-of-distribution generalization.

**Main findings:** Standard vanilla PPO generalized strongly under environmental parameter variation when trained across varied seeds/configurations, often beating complex meta-RL extensions.

**Limitations:** Observed: Evaluated on classical control/MuJoCo parameter perturbations prior to `highway-env` or PBRS comparisons.

**Relevance to this thesis:** Motivates testing trained policies across fixed held-out vs shifted environment seeds/traffic configurations without prematurely complicating baseline PPO/DQN architectures.

**Evidence notes:** Extracted pages 1-17 (`arXiv:1810.12282v2`, Mar 2019, Section 8 Conclusion).

#### Papageorgiou et al. (2025). DRL and Bayesian optimization for OpAmp design [`Papageorgiou_2025_DRLBayesianOptOpAmp.pdf`]

**APA 7 reference:** Papageorgiou, E., Buzo, A., Pelz, G., & Noulis, T. (2025). Deep reinforcement learning and Bayesian optimization based OpAmp design across the CMOS process space. *AEUE - International Journal of Electronics and Communications*, *192*, 155697. https://doi.org/10.1016/j.aeue.2025.155697

**DOI / URL:** https://doi.org/10.1016/j.aeue.2025.155697

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Pairs custom memoized DRL environments with Bayesian optimization to automate analog operational amplifier CMOS parameter synthesis across 22 nm, 65 nm, and 180 nm technology nodes.

**Research objective:** Automate multi-objective analog integrated-circuit sizing across CMOS technology process nodes.

**Method:** Custom CMOS simulator environment combining memoized DRL rollouts with Bayesian optimization search-space narrowing.

**Main findings:** Automated circuit parameter search identified feasible high-performance OpAmp designs faster than manual tuning.

**Limitations:** Observed: Analog CMOS electronic circuit sizing domain unrelated to autonomous driving, DQN/PPO highway behavior, or PBRS.

**Relevance to this thesis:** Peripheral circuit-design paper pairing DRL and Bayesian optimization; retained pending Axel's pruning approval.

**Evidence notes:** Extracted pages 1-9 (`AEUE 192 (2025) 155697`, `10.1016/j.aeue.2025.155697`, Section 5 Conclusion).

#### Papoudakis et al. (2021). Benchmarking multi-agent DRL in cooperative tasks [`Papoudakis_2021_BenchmarkingMARLCooperative.pdf`]

**APA 7 reference:** Papoudakis, G., Christianos, F., Schäfer, L., & Albrecht, S. V. (2021). Benchmarking multi-agent deep reinforcement learning algorithms in cooperative tasks. arXiv:2006.07869v4.

**DOI / URL:** https://arxiv.org/abs/2006.07869

**Classification & relevance tier:** Benchmark | Peripheral

**Summary (from abstract):** Concise summary from source extract: Releases EPyMARL and evaluates three MARL families (independent learning, centralized policy gradient, value decomposition) under matched benchmark settings, reporting tuned hyperparameter tables across MPE, SMAC, LBF, and RWARE tasks.

**Research objective:** Provide standardized cooperative MARL baselines, environment interfaces, and controlled hyperparameter protocols.

**Method:** Controlled MARL empirical comparison across cooperative discrete benchmarks using parameter-shared vs unshared agents and explicit hyperparameter schedules.

**Main findings:** Implementation details such as parameter sharing, reward standardization, and target updates alter relative algorithm rankings significantly across tasks.

**Limitations:** Observed: Multi-agent cooperative grid/game benchmarks rather than single-agent `highway-env` tactical driving.

**Relevance to this thesis:** Peripheral MARL benchmark retained pending researcher pruning approval; indirectly reinforces standardized codebase and hyperparameter table documentation.

**Evidence notes:** Extracted pages 1-33 (`arXiv:2006.07869v4`, Nov 2021, Abstract, Table 29).

#### Park et al. (2025). From sparse to dense: Toddler-inspired reward transition [`Park_2025_SparseToDenseRewardTransition.pdf`]

**APA 7 reference:** Park, J., Yang, H., Lee, M. W., Choi, W.-S., Zhang, B.-T., & Lee, M. (2025). From sparse to dense: Toddler-inspired reward transition in goal-oriented reinforcement learning. arXiv:2501.17842v1.

**DOI / URL:** https://arxiv.org/abs/2501.17842

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Studies scheduling transitions from sparse exploration rewards to dense potential-based rewards (S2D) vs dense-only and dense-to-sparse schedules over 6 seeds on Gridworld, robotic manipulation, and 3D navigation, showing that S2D with potential-based dense rewards smooths DQN's Q-value loss landscape differently from PPO.

**Research objective:** Investigate how temporal curriculum transitions between sparse and potential-based dense rewards affect exploration and loss-landscape geometry across DQN and PPO.

**Method:** Evaluated S2D, D2S, sparse-only, and dense-only reward schedules across Gridworld-DQN, Gridworld-PPO, robotic manipulation, and 3D navigation (6 seeds), visualizing 3D loss surfaces.

**Main findings:** Adding potential-based dense shaping transitions smoothed Q-value local minima markedly in Gridworld-DQN while producing far smaller loss-landscape smoothing in Gridworld-PPO (Section 14.4.3 Fig. 25 vs Appendix B), demonstrating asymmetric shaping interactions between DQN and PPO.

**Limitations:** Author-noted / Observed: Non-highway goal-reaching benchmarks and staged reward schedules (not static end-to-end PBRS); determining optimal transition timing with subgoals remains open.

**Relevance to this thesis:** Notable supporting evidence showing *mechanistically* (via Q-value vs policy loss landscapes) that DQN and PPO react differently to potential-based dense shaping!

**Evidence notes:** Extracted pages 1-36 (`arXiv:2501.17842v1`, Jan 2025, 6 seeds, Sections 14.4.2-14.4.3 p. 17, Limitations).

#### Pathak et al. (2017). Curiosity-driven exploration by self-supervised prediction [`Pathak_2017_CuriosityDrivenExploration.pdf`]

**APA 7 reference:** Pathak, D., Agrawal, P., Efros, A. A., & Darrell, T. (2017). Curiosity-driven exploration by self-supervised prediction. arXiv:1705.05363v1.

**DOI / URL:** https://arxiv.org/abs/1705.05363

**Classification & relevance tier:** Empirical / Method | Supporting

**Summary (from abstract):** Concise summary from source extract: Formulates non-potential intrinsic curiosity reward as prediction error in an inverse-dynamics visual feature space (ICM), evaluating sparse-extrinsic and reward-free exploration in ViZDoom and Super Mario Bros.

**Research objective:** Enable RL agents to explore sparse or zero-extrinsic visual environments via self-supervised forward/inverse dynamics curiosity bonuses.

**Method:** Jointly trained inverse/forward dynamics representation modules adding $r_t^i$ directly onto $r_t^e$ inside on-policy A3C training.

**Main findings:** Self-supervised inverse-dynamics curiosity enables agents to traverse sparse visual environments where random exploration stalls.

**Limitations:** Observed: Additive non-potential intrinsic reward ($r_t = r_t^i + r_t^e$) alters optimal policies (motivating later PBIM conversions in Forbes et al., 2024a, 2024b) and applies to visual games rather than kinematic highway traffic.

**Relevance to this thesis:** Contrasts non-potential intrinsic bonuses against strict policy-invariant PBRS.

**Evidence notes:** Extracted pages 1-12 (`arXiv:1705.05363v1`, May 2017, Section 2 equation $r_t = r_t^i + r_t^e$).

#### Patterson et al. (2024). Empirical design in reinforcement learning [`Patterson_2024_EmpiricalDesignRL.pdf`]

**APA 7 reference:** Patterson, A., Neumann, S., White, M., & White, A. (2024). Empirical design in reinforcement learning. *Journal of Machine Learning Research*, *25*(318) [VERIFY issue number if assigned], 1-63.

**DOI / URL:** [VERIFY JMLR URL / paper number]

**Classification & relevance tier:** Methodology | Core

**Summary (from abstract):** Concise summary from source extract: Comprehensive 63-page methodological guide detailing experimental design principles for RL: statistical assumptions of return summaries, skewness and tail-variance characterization, hypothesis testing across multiple agents, baseline design, separation of hyperparameter tuning from final evaluation runs (5 to 30+ seeds), and experimenter-bias mitigation.

**Research objective:** Establish rigorous, reproducible scientific standards for designing, tuning, testing, and reporting empirical RL experiments.

**Method:** Statistical synthesis and illustrative empirical case studies auditing common RL benchmarking errors (tuning leakage, under-powered seed counts, wrong test assumptions).

**Main findings:** Fair multi-agent comparisons require strict separation between hyperparameter search runs and confirmatory multi-seed evaluation runs, transparent variance/distribution reporting, and explicit pre-specified hypotheses.

**Limitations:** Observed: Methodological treatise rather than an autonomous-driving empirical benchmark; JMLR paper issue index requires quick check (`[VERIFY]`).

**Relevance to this thesis:** Primary experimental design textbook alongside Agarwal et al. (2021) and Colas et al. (2018) governing E01-E08 separation of tuning vs testing, seed counts, and statistical inference (`EXPERIMENT.md` §§5-8).

**Evidence notes:** Extracted pages 1-63 (`JMLR 25 (2024) 1-63`, Method, Conclusions, 5 and 30 seeds discussions).

#### Petryshyn et al. (2024). DRL for autonomous driving in AWS DeepRacer [`Petryshyn_2024_DRLAWSDeepRacer.pdf`]

**APA 7 reference:** Petryshyn, B., Postupaiev, S., Ben Bari, S., & Ostreika, A. (2024). Deep reinforcement learning for autonomous driving in Amazon Web Services DeepRacer. *Information*, *15*(2), 113. https://doi.org/10.3390/info15020113

**DOI / URL:** https://doi.org/10.3390/info15020113

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Evaluates PPO track-following and obstacle-avoidance models on AWS DeepRacer using camera plus LiDAR fusion, cutting collision rates by 95.8% and lap time by 79% vs baseline configurations while criticizing discrete proximity step rewards in favor of continuous distance shaping.

**Research objective:** Compare sensor configurations and proximity-based reward structures for obstacle-avoiding PPO policies on AWS DeepRacer.

**Method:** Track-racing simulation experiments testing PPO architectures across camera/LiDAR inputs and discrete-tier vs continuous proximity rewards.

**Main findings:** Combining camera and LiDAR with finer obstacle-proximity reward gradients reduced collisions sharply, whereas coarse discrete reward buckets gave blind flat zones between thresholds.

**Limitations:** Author-noted / Observed: Single-vehicle static obstacle racing track in AWS DeepRacer (PPO only) using heuristic non-PBRS rewards without multi-seed statistical testing.

**Relevance to this thesis:** Illustrates why smooth continuous state potentials (rather than coarse discontinuous step indicators) matter when shaping driving headway/safety rewards.

**Evidence notes:** Extracted pages 1-24 (`Information 2024, 15, 113`, `10.3390/info15020113`, Section 4.6 discrete vs continuous reward limitation).

#### Pineau et al. (2020). Improving reproducibility in ML research [`Pineau_2020_ImprovingReproducibilityML.pdf`]

**APA 7 reference:** Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., Fox, E., & Larochelle, H. (2020). Improving reproducibility in machine learning research (A report from the NeurIPS 2019 reproducibility program). arXiv:2003.12206v4 (*Journal of Machine Learning Research*, 2021 [VERIFY vol/pages]).

**DOI / URL:** https://arxiv.org/abs/2003.12206

**Classification & relevance tier:** Methodology | Core

**Summary (from abstract):** Concise summary from source extract: Reports outcomes from the NeurIPS 2019 Reproducibility Program, analyzing failure modes across ML replication studies and formalizing the NeurIPS Machine Learning Reproducibility Checklist covering exact code/seeds, dependency pinning, hyperparameter budgets, compute specs, and clear statistical spread reporting.

**Research objective:** Institutionalize concrete reproducibility reporting checklists and verification norms across machine learning research.

**Method:** Program evaluation across NeurIPS submissions, ReScience C replication studies, and checklist adoption auditing.

**Main findings:** Standardized disclosure of dependencies, random seeds, compute environment, hyperparameter search ranges, and statistical dispersion significantly raises empirical verifiability.

**Limitations:** Observed: Broad ML methodological report (not RL-specific power calculation); JMLR 2021 print citation details marked `[VERIFY]`.

**Relevance to this thesis:** Underpins `AGENTS.md` §5 and `EXPERIMENT.md` §§6-9 artifact logging requirements (exact library versions, OS/GPU specs, seeds, configurations, timestamps).

**Evidence notes:** Extracted pages 1-22 (`arXiv:2003.12206v4`, Dec 2020, full 8 authors verified on page 1, Section 5 checklist).

#### Raffin et al. (2021). Stable-Baselines3: Reliable RL implementations [`Raffin_2021_StableBaselines3.pdf`]

**APA 7 reference:** Raffin, A., Hill, A., Gleave, A., Kanervisto, A., Ernestus, M., & Dormann, N. (2021). Stable-Baselines3: Reliable reinforcement learning implementations. *Journal of Machine Learning Research*, *22*(268), 1-8.

**DOI / URL:** https://github.com/DLR-RM/stable-baselines3 (JMLR paper URL [VERIFY])

**Classification & relevance tier:** Framework | Core

**Summary (from abstract):** Concise summary from source extract: Introduces Stable-Baselines3 (SB3), a PyTorch deep RL library implementing seven model-free RL algorithms (including DQN, PPO, A2C) under unified Gymnasium interfaces, backed by 95% automated unit-test coverage and reference benchmark validation against Engstrom et al. (2020) implementation sensitivity concerns.

**Research objective:** Deliver clean, verified, reproducible PyTorch RL reference baselines so comparative studies avoid silent codebase implementation mismatches.

**Method:** Software library engineering and benchmark validation against reference RL baselines across Gym suites.

**Main findings:** Standardized, unit-tested implementations eliminate hidden implementation divergence when comparing algorithms such as DQN and PPO within one framework.

**Limitations:** Observed: Paper describes the SB3 v1 baseline architecture (installed package is `stable-baselines3 2.9.2`, whose exact current `__init__` signatures must be verified directly against code rather than outdated notes).

**Relevance to this thesis:** Authoritative implementation citation for all DQN and PPO experimental runs (`stable-baselines3 2.9.2` verified in `.venv`), fixing the omitted JMLR venue error in `DRAFT_REPORT_ORIGINAL.md`.

**Evidence notes:** Extracted pages 1-8 (`JMLR 22 (2021) 1-8`, Abstract, Method citing Engstrom et al., 2020, installed `2.9.2` metadata verified).

#### Roy (2024). Effective reward specification in deep RL [`Roy_2024_EffectiveRewardSpecificationDRL.pdf`]

**APA 7 reference:** Roy, J. (2024). *Effective reward specification in deep reinforcement learning* [Doctoral dissertation, Polytechnique Montréal]. arXiv:2412.07177v1.

**DOI / URL:** https://arxiv.org/abs/2412.07177

**Classification & relevance tier:** Thesis / Method | Core

**Summary (from abstract):** Concise summary from source extract: Doctoral thesis (203 pages) analyzing reward specification trade-offs across demonstration-guided reward modeling, auxiliary reward composition, constrained optimization, and goal-conditioned multi-objective RL (3 to 10 random seeds), highlighting that naive multi-objective reward weighting distorts intended policy behavior unless constrained or structured intentionally.

**Research objective:** Systematically bridge theoretical reward specification frameworks and practical deep RL training behavior across reward composition and constraints.

**Method:** Multi-part theoretical and empirical dissertation combining constrained RL, auxiliary-task reward composition, and multi-objective experiments over 3-10 seeds.

**Main findings:** Uncalibrated multi-objective reward addition induces misalignment and sample-efficiency loss, motivating structured reward composition, auxiliary separation, and constraint-aware optimization.

**Limitations:** Author-noted / Observed: Focuses on constrained/goal-conditioned control and drug design rather than `highway-env` PBRS or Optuna HPO factorial interactions; multi-objective parameter growth noted as a scalability constraint.

**Relevance to this thesis:** Deep theoretical and empirical support connecting multi-objective autonomous driving specification dilemmas to disciplined reward separation and evaluation.

**Evidence notes:** Extracted pages 1-203 (`arXiv:2412.07177v1`, Polytechnique Montreal PhD thesis Apr 2024, 3 and 10 seed markers, Limitations).

#### Sachdeva et al. (2024). Uncertainty and noise aware decision making for AVs (Preprint) [`Sachdeva_2024_UncertaintyNoiseAwareAV.pdf`]

**APA 7 reference:** Sachdeva, R., Gakhar, R., Awasthi, S., Singh, K., Pandey, A., & Parihar, A. S. (2024). *Uncertainty and noise aware decision making for autonomous vehicles: A Bayesian approach* [Preprint]. TechRxiv. https://doi.org/10.36227/techrxiv.170473946.60541924/v1

**DOI / URL:** https://doi.org/10.36227/techrxiv.170473946.60541924/v1

**Classification & relevance tier:** Empirical (Preprint) | Supporting

**Summary (from abstract):** Concise summary from source extract: Addresses Q-value estimation errors and function-approximation noise in autonomous vehicle DQN variants by combining Bayesian Neural Networks with skew-geometric Jensen-Shannon divergence inside Gymnasium traffic tests against SAC and C-DQN.

**Research objective:** Reduce Q-value estimation error and unsafe highway maneuvering caused by sensor/approximation noise in value-based AV agents.

**Method:** Implemented Bayesian Q-network with skew-geometric JS divergence tested in OpenAI Gymnasium AV environments against SAC and C-DQN.

**Main findings:** Reports higher cumulative rewards and more accurate Q-value estimation than baseline C-DQN and SAC in noisy AV simulations.

**Limitations:** Observed: Preprint on TechRxiv (spelling typo "Uncertainity" in original title); lacks peer-reviewed validation, multi-seed confidence intervals, or PBRS/PPO comparison.

**Relevance to this thesis:** Illustrates Q-value estimation instability in value-based AV policies (corroborating why DQN can suffer crash-rate spikes without careful target/hyperparameter or shaping calibration).

**Evidence notes:** Extracted pages 1-11 (`TechRxiv`, Jan 8 2024, DOI `10.36227/techrxiv.170473946.60541924/v1`, Section VI Conclusion).

#### Sadikovikj (2025). RL and evaluation for renal replacement therapy [`Sadikovikj_2025_RLRenalReplacementTherapy.pdf`]

**APA 7 reference:** Sadikovikj, M. (2025). *Reinforcement learning and evaluation for renal replacement therapy* [Master's thesis, Technische Universität Wien]. (Original German title: *Reinforcement Learning und Evaluation für die Nierenersatztherapie*, URL [VERIFY]).

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Thesis / Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: TU Wien Master's thesis (November/December 2025) evaluating offline clinical RL policies on 329,745 ICU renal replacement therapy observations paired with SHAP feature attribution.

**Research objective:** Benchmark offline clinical RL algorithms and interpretability (SHAP) on continuous renal replacement therapy ICU trajectories.

**Method:** Offline clinical dataset training/evaluation (329,745 patient observations) comparing RL baselines with clinical SHAP feature importance.

**Main findings:** SHAP explanations aligned RL policy actions with key clinical biomarkers (Creatinine, BUN, SOFA score, fluid balance).

**Limitations:** Observed: Medical clinical-ICU domain completely unrelated to autonomous driving, PBRS, or online Optuna HPO; also resolves the erroneous `(t.t.)` date in `DRAFT_REPORT_ORIGINAL.md`.

**Relevance to this thesis:** Peripheral clinical RL thesis retained pending researcher pruning approval; metadata verified to eliminate the `(t.t.)` bibliography error in `DRAFT_REPORT_ORIGINAL.md`.

**Evidence notes:** Extracted pages 1-95 (TU Wien Masterarbeit signed 02.12.2025 / dated 24 Nov 2025, Section 4.1 329,745 observations).

#### Schulman et al. (2017). Proximal policy optimization algorithms [`Schulman_2017_PPOAlgorithms.pdf`]

**APA 7 reference:** Schulman, J., Wolski, F., Dhariwal, P., Radford, A., & Klimov, O. (2017). Proximal policy optimization algorithms. arXiv:1707.06347v2.

**DOI / URL:** https://arxiv.org/abs/1707.06347

**Classification & relevance tier:** Theoretical / Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Introduces Proximal Policy Optimization (PPO), alternating on-policy trajectory sampling with multiple epochs of minibatch stochastic gradient ascent over a clipped surrogate objective ($L^{\text{CLIP}}$) and generalized advantage estimation across Atari and MuJoCo locomotion benchmarks (3 random seeds).

**Research objective:** Retain TRPO-level policy update stability while allowing multi-epoch minibatch optimization, shared policy-value networks, and minimal code complexity.

**Method:** Evaluated clipped surrogate PPO vs trust-region/A2C/CEM/Q-learning baselines on Atari 2600 and continuous control tasks (3 seeds in paper figures).

**Main findings:** Clipped surrogate updates prevent destructively large policy steps across multiple epochs per rollout batch, outperforming vanilla policy-gradient/A2C baselines in sample complexity and robustness.

**Limitations:** Observed: Early 3-seed empirical demonstration; does not investigate interactions between PPO clipping/GAE parameters and PBRS potential shaping in autonomous driving.

**Relevance to this thesis:** Authoritative primary reference for PPO (`EXPERIMENT.md` §4, `RESEARCH.md` §8), establishing why standard multi-epoch clipped PPO differs behaviorally from single-step A2C and off-policy DQN.

**Evidence notes:** Extracted pages 1-12 (`arXiv:1707.06347v2`, Aug 2017, Abstract, Section 7 Conclusion, 3 random seeds).

#### Schulman et al. (2018). Equivalence between policy gradients and soft Q-learning [`Schulman_2018_EquivalencePolicyGradientsSoftQ.pdf`]

**APA 7 reference:** Schulman, J., Chen, X., & Abbeel, P. (2018). Equivalence between policy gradients and soft Q-learning. arXiv:1704.06440v4.

**DOI / URL:** https://arxiv.org/abs/1704.06440

**Classification & relevance tier:** Theoretical | Supporting

**Summary (from abstract):** Concise summary from source extract: Proves theoretically and demonstrates empirically on Atari (3 random seeds) that under entropy regularization, soft Q-learning matches policy-gradient expected gradients at first order while damped Q-learning mirrors natural policy gradients.

**Research objective:** Establish formal gradient-level theoretical equivalences uniting entropy-regularized value-based Q-learning and policy-gradient methods.

**Method:** Mathematical gradient derivation in maximum-entropy MDPs plus empirical validation comparing soft Q-learning variants against A3C without target networks or $\epsilon$-greedy schedules (3 seeds).

**Main findings:** Entropy-regularized Q-learning and policy gradients converge toward closely related gradient updates, whereas standard hard-max $\epsilon$-greedy DQN and clipped unregularized/low-entropy PPO remain operationally distinct.

**Limitations:** Observed: Equivalence holds strictly under entropy-regularized softmax ("soft") Q-learning rather than standard hard-max SB3 DQN with replay buffers and target networks.

**Relevance to this thesis:** Deepens theoretical interpretation of why standard hard-max DQN and clipped PPO diverge empirically when shaped by PBRS, even though entropy-regularized versions connect theoretically.

**Evidence notes:** Extracted pages 1-15 (`arXiv:1704.06440v4`, Oct 2018, 3 random seeds, Section 8 Conclusion).

#### Setiawan et al. (2024). Exploring DQN for autonomous driving across modes [`Setiawan_2024_DQNAutonomousDrivingModes.pdf`]

**APA 7 reference:** Setiawan, M. A., Setiadi, D. R. I. M., Astuti, E. Z., Sutojo, T., & Setiyanto, N. A. (2024). Exploring deep Q-network for autonomous driving simulation across different driving modes. *Journal of Future Artificial Intelligence and Technologies*, *1*(3), 217-227 [VERIFY starting page 217 vs PDF p1]. https://doi.org/10.62411/faith.3048-3719-31

**DOI / URL:** https://doi.org/10.62411/faith.3048-3719-31

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Trains and evaluates DQN directly inside `highway-env` across safe, normal, and aggressive traffic/reward driving modes, tracking episode success rate and total reward across varying traffic intensities.

**Research objective:** Evaluate how DQN adapts driving policies inside `highway-env` across safe, normal, and aggressive configuration profiles.

**Method:** Trained DQN in `highway-env` across three driving modes and varying traffic densities, reporting success rate and total episodic reward.

**Main findings:** Success rate reached 90.75% (Section 6 reports 91.375% in safe discussion text), 94.625%, and 95.875% across safe, normal, and aggressive modes, yet cumulative reward stayed lower in aggressive dense scenarios, indicating suboptimal high-density value decisions.

**Limitations:** Author-noted / Observed: Tested only DQN in `highway-env` without PPO comparison, multi-seed confidence intervals, Optuna HPO, or policy-invariant PBRS; minor text discrepancy between Method (90.75%) and Conclusion (91.375%) success figures in the paper.

**Relevance to this thesis:** Direct peer-reviewed `highway-env` DQN empirical benchmark confirming high sensitivity of DQN return vs collision/success outcomes under dense highway traffic.

**Evidence notes:** Extracted pages 1-11 (`JFAIT 2024, Vol. 1, No. 3, pp. 218-227`, `10.62411/faith.3048-3719-31`, Abstract, Section 6 Conclusions).

#### Shu et al. (2025). LA-RL: Language action-guided RL with safety guarantees [`Shu_2025_LARLSafetyHighwayDriving.pdf`]

**APA 7 reference:** Shu, Y., Xu, J., Tang, J., Gao, R., & Sun, C. (2025). LA-RL: Language action-guided reinforcement learning with safety guarantees for autonomous highway driving. arXiv:2512.05686v1 (*IEEE Transactions on Vehicular Technology* header [VERIFY publication status/DOI]).

**DOI / URL:** https://arxiv.org/abs/2512.05686

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Integrates LLM semantic reasoning with an actor-critic architecture, a safety shield layer, and task-specific highway reward shaping, achieving up to 100% low-density success and 20-30% higher success rates than KG and RAG baselines while diagnosing overly conservative car-following in high-TTC rule baselines.

**Research objective:** Balance proactive highway lane-changing efficiency with hard safety guarantees using language-guided actor-critic RL and shaped rewards.

**Method:** Multi-density highway simulation comparing LA-RL actor-critic against knowledge-graph, RAG, and SO-DM/DRB baselines tracking success rate and Time-to-Collision (TTC).

**Main findings:** Language-guided actor-critic + safety shielding outperformed conservative baselines that inflated TTC (6.17-7.19) by passively trailing preceding traffic rather than overtaking safely.

**Limitations:** Observed: Combines LLM semantic priors, safety shields, and custom non-PBRS shaping in actor-critic RL without isolated PBRS vs unshaped ablation or DQN comparison.

**Relevance to this thesis:** Highlights the behavioral contrast between timid high-TTC car-following and proactive highway overtaking, directly motivating tracking speed, lane-changes, and collision/TTC safety metrics together.

**Evidence notes:** Extracted pages 1-11 (`arXiv:2512.05686v1`, Dec 2025, Results & TTC discussion).

#### Sutton & Barto (2016). Reinforcement learning: An introduction (2nd ed. draft) [`Sutton_2016_RLIntroduction2ndEdDraft.pdf`]

**APA 7 reference:** Sutton, R. S., & Barto, A. G. (2016). *Reinforcement learning: An introduction* (2nd ed., draft in progress). MIT Press (2018 final print edition [VERIFY page numbers if citing final print]).

**DOI / URL:** [VERIFY MIT Press URL for final edition]

**Classification & relevance tier:** Textbook (Draft) | Core

**Summary (from abstract):** Concise summary from source extract: Complete 455-page 2016 draft textbook defining the foundational formalism of finite MDPs, agent-environment interfaces, discounted returns $G_t$, policies, Bellman optimality equations, exploration-exploitation, episodic vs continuing tasks, temporal-difference Q-learning, function approximation, eligibility traces, and policy-gradient actor-critic methods.

**Research objective:** Provide the comprehensive theoretical and algorithmic foundation of modern reinforcement learning.

**Method:** Formal mathematical derivations and canonical tabular/function-approximation RL expositions (Chapters 1-17 in 2016 complete draft).

**Main findings:** Formalizes Bellman value optimality, off-policy Q-learning vs on-policy policy gradient trade-offs, and episodic absorbing-state return semantics underlying all deep RL algorithms.

**Limitations:** Observed: Corpus PDF is the 2016 "Second edition, in progress" 455-page draft rather than the final 2018 published hardcover; exact final edition pagination should be checked before citing page numbers in final thesis prose.

**Relevance to this thesis:** Foundational theoretical textbook anchoring Section 3.1 RL/MDP definitions, discount factor $\gamma$ return horizon, and episodic termination boundaries.

**Evidence notes:** Verified pages 1-455 (`c 2014, 2015, 2016 A Bradford Book The MIT Press` title page and full Contents).

#### Tagor (2025). Gymnasium for causal imitation learning [`Tagor_2025_GymnasiumCausalImitation.pdf`]

**APA 7 reference:** Tagor, E. (2025). *Gymnasium for causal imitation learning* [Preprint]. Columbia University [VERIFY venue and year].

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Framework / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Extends CausalGym atop Gymnasium (`highway` and `racetrack` testbeds alongside MNIST) to discover adjustment sets via Structural Causal Models and train causal imitators under latent confounders (fog, sensor error, label noise).

**Research objective:** Address spurious confounding correlations in imitation learning inside standard Gymnasium/highway testbeds.

**Method:** Causal SCM graph parsing and backdoor-adjusted discrete/continuous imitation learning across confounded `highway`, `racetrack`, and MNIST environments.

**Main findings:** Causal adjustment recovers more expert reward than naive behavioral cloning under strong latent confounding inside highway simulations.

**Limitations:** Observed: Imitation learning from expert queries rather than online RL (DQN/PPO) or PBRS; unpublished preprint citing Towers et al. (2024) Gymnasium draft.

**Relevance to this thesis:** Demonstrates modern Gymnasium extensions on `highway` and `racetrack` tasks while illustrating observation/confounder hazards when policies exploit spurious state correlates.

**Evidence notes:** Extracted pages 1-15 (Preprint under review header, Abstract, Section 5-6 Figure 9).

#### Wang & Ammanabrolu (2025). Practitioner's guide to multi-turn agentic RL [`Wang_2025_MultiTurnAgenticRLGuide.pdf`]

**APA 7 reference:** Wang, R., & Ammanabrolu, P. (2025). A practitioner's guide to multi-turn agentic reinforcement learning. arXiv:2510.01132v2.

**DOI / URL:** https://arxiv.org/abs/2510.01132

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Systematic empirical ablation of environment, reward, and policy pillars for LLM text agents across TextWorld, ALFWorld, and SWE-gym comparing SFT + PPO, GRPO, and RLOO.

**Research objective:** Isolate environment complexity, reward feedback, and policy-gradient heuristics when fine-tuning LLM textual agents.

**Method:** Empirical comparisons of PPO, GRPO, and RLOO on Qwen-2.5 models in embodied text and software-engineering tasks.

**Main findings:** Decomposing environment diversity, reward sparsity, and clipped vs unbiased policy gradient updates clarifies what drives multi-turn LLM RL stability.

**Limitations:** Observed: LLM agent fine-tuning in textual/code benchmarks completely outside physical/kinematic autonomous highway driving, DQN, or PBRS.

**Relevance to this thesis:** Peripheral LLM-RL practitioner study; retained pending Axel's pruning decision.

**Evidence notes:** Extracted pages 1-20 (`arXiv:2510.01132v2`, Dec 2025, Figs. 6-7).

#### Wang et al. (2023). Potential-based exploration via inverse dynamic bisimulation [`Wang_2023_PotentialBasedExplorationIDBM.pdf`]

**APA 7 reference:** Wang, Y., Yang, M., Dong, R., Sun, B., Liu, F., & Hou U, L. (2023). Efficient potential-based exploration in reinforcement learning using inverse dynamic bisimulation metric. *Advances in Neural Information Processing Systems (NeurIPS 2023)* [VERIFY pages and DOI].

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Theoretical / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Addresses manual potential design limitations in classic PBRS (Ng et al., 1999) by proposing LIBERTY, constructing learned exploration potentials from inverse-dynamic bisimulation distances evaluated across 10 seeds on MuJoCo and Atari.

**Research objective:** Automate effective state potentials for PBRS exploration using bisimulation metrics rather than manual domain heuristics.

**Method:** Learned inverse-dynamic bisimulation state potential plugged into PBRS across continuous MuJoCo and discrete Atari benchmarks (10 random seeds).

**Main findings:** Metric-derived PBRS accelerates exploration reliably across discrete and continuous control tasks without manual reward engineering, though very prolonged hard-exploration tasks still challenge local potential differentials.

**Limitations:** Author-noted / Observed: Focuses on learned bisimulation exploration bonuses in games/MuJoCo rather than physical driving kinematics or HPO sensitivity; exact NeurIPS volume/pages `[VERIFY]`.

**Relevance to this thesis:** Illustrates modern learned-potential PBRS while highlighting why hand-crafted physical driving potentials must still be evaluated carefully against unshaped baselines across both DQN and PPO.

**Evidence notes:** Extracted pages 1-12 (NeurIPS 2023 metadata `[VERIFY]`, 10 seeds, Section 7 Conclusion).

#### Wiewiora (2003). Potential-based shaping and Q-value initialization are equivalent [`Wiewiora_2003_PBRSQValueInitialization.pdf`]

**APA 7 reference:** Wiewiora, E. (2003). Potential-based shaping and Q-value initialization are equivalent. *Journal of Artificial Intelligence Research*, *19*, 205-208. (DOI [VERIFY]).

**DOI / URL:** [VERIFY]

**Classification & relevance tier:** Theoretical | Core

**Summary (from abstract):** Concise summary from source extract: Proves that for standard tabular Q-learning, SARSA, and eligibility-trace TD learners, step-wise potential-based reward shaping $F(s,a,s') = \gamma \Phi(s') - \Phi(s)$ produces identical value updates and trajectories to initializing $Q_0(s,a) \leftarrow Q_0(s,a) + \Phi(s)$ with zero shaping rewards.

**Research objective:** Reveal the exact algorithmic equivalence between potential-based shaping and prior $Q$-function initialization, clarifying why and how PBRS accelerates learning.

**Method:** Algebraic induction proof across tabular Q-learning, SARSA, and eligibility-trace updates comparing zero-initialized PBRS vs $\Phi$-initialized unshaped Q-learning.

**Main findings:** In tabular TD learning, PBRS acts purely as an initialization bias on Q-values; in continuous or deep neural spaces where global Q initialization across states is infeasible, step-wise PBRS provides continuous state-potential guidance, though neural network initial outputs ($Q_{\text{init}}(s,a) \neq 0$) break exact algebraic equivalence (later analyzed by Müller & Kudenko, 2025).

**Limitations:** Observed: Exact equivalence proof applies to linear/tabular Q updates, not nonlinear deep DQN target networks or clipped on-policy PPO actor-critic surrogates.

**Relevance to this thesis:** Foundational theoretical bridge explaining *mechanistically* why PBRS interacts fundamentally differently with Q-learning value updates (DQN) vs advantage/policy-gradient updates (PPO), directly motivating RQ2 and RQ3.

**Evidence notes:** Extracted pages 1-4 (`JAIR 19 (2003) 205-208`, Abstract, Section 4 Conclusion).

#### Wu et al. (2024). RL in building controls: Comparative study [`Wu_2024_RLBuildingControlsComparative.pdf`]

**APA 7 reference:** Wu, Z., Zhang, W., Tang, R., Wang, H., & Korolija, I. (2024). Reinforcement learning in building controls: A comparative study of algorithms considering model availability and policy representation. *Journal of Building Engineering*, *90*, 109497. https://doi.org/10.1016/j.jobe.2024.109497

**DOI / URL:** https://doi.org/10.1016/j.jobe.2024.109497

**Classification & relevance tier:** Empirical | Peripheral

**Summary (from abstract):** Concise summary from source extract: Compares model-based (Gnu-RL) and model-free RL algorithms (including discrete Q-learning/DQN variants vs continuous actor-critic policies) for building HVAC energy efficiency and thermal comfort simulation control.

**Research objective:** Benchmark model-free vs model-based RL representations in simulated HVAC building thermal control.

**Method:** Simulated building energy control benchmarks contrasting discrete value-based vs continuous policy-gradient and model-based RL controllers.

**Main findings:** Algorithm performance in HVAC control hinges on discrete vs continuous action matching and simulator model availability.

**Limitations:** Author-noted / Observed: Building HVAC thermal simulation only; outside autonomous driving, PBRS, or HPO benchmarking.

**Relevance to this thesis:** Peripheral HVAC control comparison retained pending Axel's pruning approval.

**Evidence notes:** Extracted pages 1-16 (`Journal of Building Engineering 90 (2024) 109497`, `10.1016/j.jobe.2024.109497`, Section 5 Conclusion).

#### Yang et al. (2026). Path planning in sparse rewards: DQN with adaptive shaping and curriculum [`Yang_2026_DQNAdaptiveRewardShapingCurriculum.pdf`]

**APA 7 reference:** Yang, H., Cai, B., & Li, Y. (2026). Path planning in sparse reward environments: A DQN approach with adaptive reward shaping and curriculum learning. *Algorithms*, *19*(1), 89. https://doi.org/10.3390/a19010089

**DOI / URL:** https://doi.org/10.3390/a19010089

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Proposes CLARS-DQN, pairing adaptive reward shaping with Prioritized Experience Replay (PER) and curriculum learning to reduce manual shaping hyperparameter tuning and reward coupling in sparse-reward path planning, improving task success by 12% and path length by 26%.

**Research objective:** Mitigate sparse-reward inefficiency and manual shaping hyperparameter coupling in DQN path planning.

**Method:** Ablated adaptive reward shaping + curriculum learning + PER inside DQN path-planning benchmarks.

**Main findings:** Decoupling heuristic shaping adjustments from raw goal rewards improved DQN success rate by 12% and path efficiency by 26% over baseline DQN.

**Limitations:** Observed: Generic sparse-reward 2D path-planning with PER and curriculum (confounding isolated PBRS effect) and no PPO comparison or Optuna HPO tuning.

**Relevance to this thesis:** Reinforces that DQN in sparse/long-horizon path tasks suffers reward-coupling sensitivity, motivating clean ablation of pure PBRS vs hyperparameters without bundling PER/curriculum changes.

**Evidence notes:** Extracted pages 1-17 (`Algorithms 2026, 19, 89`, `10.3390/a19010089`, Method & Section 5 Conclusions).

#### Ye et al. (2026). Risk-sensitive distributional PPO for safe highway lane-change [`Ye_2026_RiskSensitiveDistributionalPPOHighway.pdf`]

**APA 7 reference:** Ye, Q., Zhou, R., Huang, J., Liu, Y., & Song, X. (2026). Risk-sensitive distributional proximal policy optimization for safe highway lane-change decision-making. *Applied Sciences*, *16*(12), 6271. https://doi.org/10.3390/app16126271

**DOI / URL:** https://doi.org/10.3390/app16126271

**Classification & relevance tier:** Empirical | Core

**Summary (from abstract):** Concise summary from source extract: Addresses tail-risk collisions in expected-return highway RL by combining quantile distributional critic modeling (64 quantiles) with risk-sensitive PPO (RSDPPO) across three-lane IDM/MOBIL medium- and high-density traffic scenarios trained for 300,000 steps over 5 random seeds (`lr=1e-4`, `gamma=0.97`, `gae_lambda=0.97`, `batch_size=128`, `n_epochs=8`, `clip_range=0.2`).

**Research objective:** Account for low-probability, high-cost collision risks in three-lane highway lane-change decision-making without overly sacrificing driving progress.

**Method:** Structured 3-lane highway lane-changing simulation with rule-based IDM and MOBIL traffic; trained RSDPPO and baselines for 300k steps across 5 seeds with warm-up risk distortion, evaluating cumulative reward, success rate, and safety reward across densities.

**Main findings:** Risk-sensitive distributional modeling improved safety-efficiency balance and survival in dense traffic vs standard PPO baselines; authors explicitly note that summing efficiency and safety rewards directly lets component scale ranges dominate agent aggressiveness.

**Limitations:** Author-noted: Evaluates in structured three-lane straight IDM/MOBIL traffic (missing human driver negotiation unpredictability) and explicitly flags dependence on relative safety vs speed reward scaling; excludes DQN and Optuna HPO.

**Relevance to this thesis:** Directly informs three-lane IDM/MOBIL highway experimental settings (comparable 300k step budget scale), illustrates why reward term ranges skew PPO behavior (supporting isolated unshaped vs PBRS comparison), and highlights 5-seed evaluation norms we aim to strengthen to $\ge 10$ seeds.

**Evidence notes:** Extracted pages 1-23 (`Applied Sciences 2026, 16, 6271`, `10.3390/app16126271`, Table 1 hyperparameters, Section 3.2 p. 15, Limitations p. 14).

#### Yildiz et al. (2026). Comparing PPO and DQN across Gymnasium environments [`Yildiz_2026_ComparingPPODQNGameEnvs.pdf`]

**APA 7 reference:** Yildiz, S. A., Şahinaslan, Ö., Borandağ, E., & Yücalar, F. (2026). Comparing the performance of PPO and DQN algorithms in different game environments using a reinforcement learning approach. *Journal of Innovative Science and Engineering*, *10*(1), 138-157. https://doi.org/10.38088/jise.1753889

**DOI / URL:** https://doi.org/10.38088/jise.1753889

**Classification & relevance tier:** Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Systematically compares PPO and DQN over 1,000,000 timesteps across eight discrete OpenAI Gymnasium tasks (CartPole-v1, FrozenLake-v1, LunarLander-v3, Taxi-v3, MountainCar-v0, Blackjack-v1, CliffWalking-v0, Acrobot-v1), reporting mean reward, SD, success rate, and wall-clock runtime.

**Research objective:** Establish head-to-head PPO vs DQN runtime, variance, and success profiles across diverse discrete Gymnasium environments.

**Method:** Trained PPO and DQN for 1,000,000 timesteps per environment across eight Gymnasium benchmarks, logging mean reward, SD, min-max bounds, success percentage, and wall-clock training time.

**Main findings:** PPO solved CartPole-v1 (500.00 vs DQN 148.23) and Acrobot-v1 (99.2% vs 81.0%) roughly twice as fast in wall-clock time (`~900-1131 s` vs `~1998-2295 s` for DQN), while DQN edged PPO slightly on simple tabular-like FrozenLake-v1 (75.6% vs 73.4%) and Blackjack-v1 (44.2% vs 41.8%); environment structure strongly dictated winner.

**Limitations:** Author-noted / Observed: Classic toy Gym tasks using fixed defaults rather than autonomous driving, PBRS, multi-seed statistical testing, or Optuna HPO tuning.

**Relevance to this thesis:** Concrete recent Gymnasium head-to-head evidence documenting wall-clock runtime asymmetry (~2x slower DQN per step vs PPO) and task-dependent reversals between PPO and DQN.

**Evidence notes:** Extracted pages 1-20 (`J Inno Sci Eng, 2026, 10(1):138-157`, `10.38088/jise.1753889`, summary table).

#### Yuan et al. (2023). Automatic intrinsic reward shaping for exploration (AIRS) [`Yuan_2023_AutomaticIntrinsicRewardShaping.pdf`]

**APA 7 reference:** Yuan, M., Li, B., Jin, X., & Zeng, W. (2023). Automatic intrinsic reward shaping for exploration in deep reinforcement learning. In *Proceedings of the 40th International Conference on Machine Learning (ICML 2023)*, *PMLR* [VERIFY volume and pages].

**DOI / URL:** [VERIFY PMLR / OpenReview URL and repository https://hub.rllte.dev/]

**Classification & relevance tier:** Method / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Proposes AIRS to select dynamically via multi-armed UCB over a predefined pool of intrinsic shaping functions using estimated extrinsic task return, mitigating objective bias in MiniGrid, Procgen, and DMControl over 10 random seeds.

**Research objective:** Dynamically choose effective intrinsic shaping signals online without letting biased auxiliary bonuses derail extrinsic return optimization.

**Method:** Dual-branch value architecture + UCB selection over exploration bonuses tested on MiniGrid, Procgen, and DMControl over 10 random seeds (released via `rllte`).

**Main findings:** Adaptive extrinsic-return-guided intrinsic selection outperforms static intrinsic shaping while limiting biased-objective collapse.

**Limitations:** Observed: Non-potential intrinsic exploration selection benchmarked on games/control rather than fixed PBRS potentials in driving or Optuna hyperparameter sensitivity.

**Relevance to this thesis:** Corroborates Ng et al. (1999) warnings that excessive/unconstrained auxiliary exploration biases extrinsic optimality unless bounded or kept policy-invariant.

**Evidence notes:** Extracted pages 1-24 (ICML 2023 metadata `[VERIFY]`, 10 random seeds, Method citing Ng et al., 1999 bias warning).

#### Zou et al. (2019). Reward shaping via meta-learning [`Zou_2019_RewardShapingMetaLearning.pdf`]

**APA 7 reference:** Zou, H., Ren, T., Yan, D., Su, H., & Zhu, J. (2019). Reward shaping via meta-learning. arXiv:1901.09330v1.

**DOI / URL:** https://arxiv.org/abs/1901.09330

**Classification & relevance tier:** Theoretical / Empirical | Supporting

**Summary (from abstract):** Concise summary from source extract: Proves that setting the PBRS potential equal to the optimal state value $\Phi(s) = V^*_M(s)$ yields theoretically optimal credit assignment within model-free RL, and proposes meta-learning a transferable $V$-prior across shared-state task distributions that adapts rapidly to new tasks.

**Research objective:** Automate PBRS potential construction over task distributions via value-prior meta-learning instead of manual engineering.

**Method:** Theoretical derivation proving $V^*_M(s)$ optimality for PBRS credit assignment plus value-based meta-learning prior transferred and adapted across task families.

**Main findings:** Meta-learned state-value priors yield strong PBRS credit assignment without task-specific hand-engineering whenever tasks share state structure.

**Limitations:** Observed: Requires multi-task pre-training distributions sharing state spaces rather than single-task hand-designed physical potentials in highway traffic.

**Relevance to this thesis:** Explains theoretically *why* good state potentials approximate $V^*(s)$ (clarifying why poor domain heuristics that diverge from true $V^*(s)$ can degrade finite-budget DQN/PPO learning).

**Evidence notes:** Extracted pages 1-12 (`arXiv:1901.09330v1`, Jan 2019, Section 6 Conclusions).

---

### 2.2 Incomplete source flagged for deletion

#### Sutton & Barto (1998). Reinforcement learning: An introduction [Index Excerpt] [`Sutton_1998_RLIntroductionIndexExcerpt.pdf`]

**APA 7 reference:** Sutton, R. S., & Barto, A. G. (1998). *Reinforcement learning: An introduction* (Excerpt: front copyright page and index only, pp. copyright + 297-313 [VERIFY exact page span]). MIT Press.

**DOI / URL:** Not applicable (incomplete index excerpt only)

**Classification & relevance tier:** Book Excerpt | Incomplete (excluded from synthesis)

**Summary:** Ten-page partial PDF containing only the 1998 copyright/Library of Congress cataloging page and alphabetical back-of-book index entries (`N-armed bandit` through `Widrow, Bernard`). Zero chapter prose, equations, or empirical content is present.

**Research objective / Limitation / Action:** Unusable for substantive citation; excluded from Sections 3-5 synthesis and queued for researcher deletion approval (superseded by `Sutton_2016_RLIntroduction2ndEdDraft.pdf` or an authentic complete 1998/2018 edition if needed).

**Evidence notes:** Verified SHA-256 `a661b019623879a8f028b69f584b1f084aa7d1f37db5ca459158b42377294e44` (63,989 bytes, 10 pages, `pdftotext` full check).

---

### 2.3 Missing source note

- **Engstrom, L., Ilyas, A., Santurkar, S., Tsipras, D., Janoos, F., Rudolph, L., & Madry, A. (2020).** *Implementation matters in deep policy gradients: A case study on PPO and TRPO*. International Conference on Learning Representations (ICLR 2020) [VERIFY full bibliographic metadata before citing directly].
- **Reason flagged:** During Stage 0.2 deduplication, the original corpus file named `Implementation Matters in Deep Policy Gradients.pdf` was proved byte-identical (`ce75425677345016...`) to `Deep reinforcement learning that matters.pdf` (Henderson et al., 2018). The real Engstrom et al. (2020) PDF is **not** present in `papers/`. Per `AGENTS.md` §3 and `LITERATURE.md` §6 rules against secondary or unverified citations, Engstrom et al. (2020) is **not** cited directly as a source in Sections 3-5 until the actual PDF is acquired and verified (mentions appear only when describing Raffin et al., 2021 or anomaly notes).

---

### 2.4 Non-PDF software and documentation references

The following software packages and environment documentation are installed and verified inside the repository's `.venv` (Python 3.12.16) and are referenced across experimental protocols (`EXPERIMENT.md`, `RESEARCH.md`):

- **Leurent, E. (2018).** *An environment for autonomous driving decision-making* [`highway-env`, installed version `1.12.1`]. GitHub / Farama Foundation. https://github.com/Farama-Foundation/HighwayEnv (Documentation: https://highway-env.farama.org/). Metadata verified from `.venv` `importlib.metadata` (`Edouard Leurent <eleurent@gmail.com>`; exact initial 2018 release commit/tag `[VERIFY]`).
- **Raffin, A., Hill, A., Gleave, A., Kanervisto, A., Ernestus, M., & Dormann, N. (2021).** *Stable-Baselines3: Reliable reinforcement learning implementations* (`stable-baselines3`, installed version `2.9.2`, MIT License). *Journal of Machine Learning Research*, *22*(268), 1-8. Repository: https://github.com/DLR-RM/stable-baselines3 (Documentation: https://stable-baselines3.readthedocs.io/).
- **Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019).** *Optuna: A next-generation hyperparameter optimization framework* (`optuna`, installed version `5.1.0`). *Proceedings of KDD '19*. https://doi.org/10.1145/3292500.3330701 (Project homepage: https://optuna.org/).
- **Kwiatkowski, A., Towers, M., Balis, J. U., Goulão, M., De Cola, G., Kallinteris, A., Perez-Vicente, R., Pierré, A., Tan, H., Terry, J., Deleu, T., Krimmel, M., Schulhoff, S., KG, A., Tai, J. J., & Younis, O. G. (2025).** *Gymnasium: A standardized interface for reinforcement learning environments* (`gymnasium`, installed version `1.4.0`, MIT License). Repository: https://github.com/Farama-Foundation/Gymnasium (Homepage: https://farama.org).

---

## 3. Thematic synthesis

*(Note on corpus triage: Of the 98 retained PDFs in `papers/`, Section 3 prioritizes the 37 Core and 45 Supporting papers across reinforcement learning theory, DQN, PPO, PBRS, autonomous highway driving, Optuna HPO, and empirical reproducibility. Fifteen peripheral PDFs spanning out-of-domain applications such as HVAC building controls [Wu et al., 2024], options trading [Noor et al., 2025], ICU renal replacement therapy [Sadikovikj, 2025], CMOS circuit sizing [Papageorgiou et al., 2025], food logistics [Hutahaean et al., 2025], ViZDoom multi-agent combat [Cui et al., 2025], Pokémon Red [Mudireddy & Patibandla, 2026], LLM text agents [Wang & Ammanabrolu, 2025], UAV relaying [Gong et al., 2022], edge resource allocation [Chahoud et al., 2025], intersection traffic signals [Manikandan & Pandian, 2026], indoor robotic LiDAR navigation [Miranda et al., 2023], distributed JAX/TF Acme infrastructure [Hoffman et al., 2022], cooperative MARL benchmarks [Papoudakis et al., 2021], and unsupervised DMControl pre-training [Laskin et al., 2021] are excluded from core highway driving claims and retained only until Axel approves pruning. `Sutton & Barto (1998)` is an incomplete 10-page index excerpt and is excluded.)*

### 3.1 Reinforcement learning foundations

Foundational formalization rests on Markov Decision Processes (MDPs) defined by the tuple $(S, A, P, R, \gamma)$ representing environment states $s \in S$, actions $a \in A$, transition kernel $P(s' \mid s, a)$, scalar reward signal $R(s, a, s')$, and discount factor $\gamma \in [0, 1)$ governing present-value horizon trade-offs (Sutton & Barto, 2016; Ng et al., 1999). Agents optimize policies $\pi(a \mid s)$ to maximize expected discounted returns $G_t = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1}$, characterized recursively through Bellman equations for state values $V^\pi(s)$ and action values $Q^\pi(s, a)$ (Sutton & Barto, 2016). Exploration versus exploitation balances greedy action selection against uncertain state-action sampling (Sutton & Barto, 2016). In practical RL benchmarks, modern environment interfaces split episode endings strictly between true absorbing or failure termination (`terminated=True`, where future bootstrap returns stop at zero) and artificial horizon time limits (`truncated=True`), preventing boundary-value bias in episodic tasks (Kwiatkowski et al., 2025; Grześ, 2017). Real-world control deployments further violate idealized MDP observability and reward-specification assumptions when latency, stochastic traffic interactions, and safety constraints operate simultaneously (Dulac-Arnold et al., 2021; Leike et al., 2017).

### 3.2 Deep reinforcement learning

Deep reinforcement learning replaces tabular state-action tables with parameterized neural networks to generalize across high-dimensional vector or perceptual state spaces (Mnih et al., 2013, 2015; Duan et al., 2016). However, combining nonlinear function approximation, bootstrapping, and off-policy or correlated rollout trajectories introduces instability, local minima, and sharp sensitivity to codebase details (Henderson et al., 2018; Andrychowicz et al., 2021). Empirically, Henderson et al. (2018) demonstrated on continuous-control Gym tasks that variations across random seeds, network architectures, reward scaling, and implementation codebases frequently exceed nominal differences between published algorithms. To stabilize shared baseline benchmarking, Raffin et al. (2021) packaged unit-tested PyTorch implementations of value-based and policy-gradient agents in Stable-Baselines3, while Kwiatkowski et al. (2025) standardized environment APIs in Gymnasium and Huang et al. (2024) documented community-tracked baseline diagnostics across $\ge 10$ random seeds. Overall, the methodological literature agrees that deep RL performance claims require standardized implementations (Raffin et al., 2021), transparent variance quantification (Bouthillier et al., 2021), and clear separation between algorithmic objectives and implementation tricks (Andrychowicz et al., 2021).

### 3.3 DQN

Deep Q-Networks (DQN) extend tabular off-policy Q-learning to neural function approximators using two stabilizing mechanisms: uniform minibatch sampling from an experience replay buffer to decorrelate sequential transitions (Mnih et al., 2013) and a periodically synchronized target network $Q_{\theta^-}$ paired with $\epsilon$-greedy exploration to reduce target-bootstrapping divergence (Mnih et al., 2015). Because DQN estimates scalar Q-values across a finite discrete action set, it maps naturally to discrete tactical maneuver selection (such as `highway-env`'s 5 discrete meta-actions), whereas continuous steering or acceleration domains expose severe discretization bottlenecks as seen on `racetrack-v0` (Ghasemi, 2025, Section 3.6). Empirical studies in driving and path tasks reveal recurring behavioral tendencies of DQN: in `highway-fast-v0` (manual `lr=5e-4`, `gamma=0.9`), Ghasemi (2025) found DQN executed more frequent lane changes and experienced roughly 20% crash rates compared to below 10% for PPO and A2C; similarly, in four-lane IDM/MOBIL `highway-env` traffic, Liu (2026, Section 8.2) reported unsupervised DQN achieved the fastest mean speed (90.27 km/h) alongside the highest collision rate (36.36%, vs 29-31% for PPO/SAC/DDPG). Setiawan et al. (2024) confirmed that DQN crash-free completion in `highway-env` varied across driving modes (90.75-95.875%) while total return declined under aggressive dense traffic, and Sachdeva et al. (2024, preprint) noted Q-estimation noise instability under noisy observations. Meanwhile, Yildiz et al. (2026) documented nearly twofold wall-clock training overhead for DQN compared to PPO on 1M-step Gymnasium tasks, while de la Fuente and Vidal Guerra (2024) observed strong DQN sample efficiency when immediate reward feedback is clear. Whether these high-crash / high-speed DQN profiles in `highway-env` stem from intrinsic Q-learning greediness, uncalibrated target/replay parameters (such as SB3 `2.9.2`'s `learning_starts=100` default vs larger buffers), or unshaped reward coupling remains insufficiently resolved without controlled multi-seed HPO comparisons (Özkaya & Gauger, 2026).

### 3.4 PPO

Proximal Policy Optimization (PPO) replaces single-update vanilla policy gradients and second-order TRPO with first-order multi-epoch minibatch updates maximizing a clipped surrogate objective $L^{\text{CLIP}}$ over Generalized Advantage Estimates (Schulman et al., 2017; Mnih et al., 2016). Rather than replaying stale off-policy transitions like DQN, PPO alternates on-policy rollout collection with $K$ epochs of minibatch optimization, trading replay reuse for policy-update trust stability (Schulman et al., 2017; Andrychowicz et al., 2021). Importantly, Huang et al. (2022) proved that SB3 A2C reduces mathematically to a constrained configuration of PPO (`n_epochs=1`, full-batch `batch_size = n_envs * n_steps`, `gae_lambda=1`, `normalize_advantage=False`, `clip_range_vf=None`, `lr=7e-4`, and RMSprop), establishing that default multi-epoch Adam-optimized PPO (`n_epochs=10`, minibatch clipping, active advantage normalization) behaves qualitatively differently from A2C despite sharing on-policy actor-critic roots. Theoretically, Schulman et al. (2018) showed exact gradient links between *entropy-regularized* ("soft") Q-learning and policy gradients, yet practical hard-max $\epsilon$-greedy DQN and clipped PPO diverge sharply under finite sample budgets. In autonomous highway tasks, Ghasemi (2025, Section 3.6) and Ma et al. (2025, preprint) reported lower collision rates and smoother trajectories for PPO than DQN, Liu (2026) observed more balanced collision rates (~29-31%) before supervised warm-starting cut crashes to 22.52%, and Ye et al. (2026) trained quantile-distributional PPO (RSDPPO) over 5 seeds (300k steps) to curb tail-risk crashes. Crucially, however, Jaeger et al. (2025) exposed an unexpected PPO failure mode in driving: when optimizing popular complex additive multi-term rewards, increasing PPO minibatch size degraded policy quality, while Andrychowicz et al. (2021) found clipped value losses and poorly chosen GAE $\lambda$ degraded on-policy actor-critic performance. Thus, PPO's relative advantage over DQN depends sensitively on minibatch/rollout geometry, advantage estimation, discount factor $\gamma$ (Ito et al., 2026), and reward structure.

### 3.5 Reward engineering and reward shaping

Autonomous driving inherently involves competing objectives spanning collision safety, progress/speed efficiency, lane discipline/comfort, and rule compliance (Abouelazm et al., 2024; Li et al., 2026; Kiran et al., 2021). Conventional reward engineering tunes scalarized additive penalties and bonuses directly inside $R(s, a, s')$, creating well-documented failure modes: arbitrary linear weights alter optimal driving preferences across safety-vs-speed trade-offs (Abouelazm et al., 2024; Ye et al., 2026), discrete proximity buckets introduce flat blind zones (Petryshyn et al., 2024), uncalibrated auxiliary bonuses cause reward hacking where policies optimize proxy metrics while failing true safety goals (Laidlaw et al., 2025; Leike et al., 2017; Forbes et al., 2024b), and sparse binary task feedback stalls exploration without shaping (Andrychowicz et al., 2018; Pathak et al., 2017). Modern automated reward design approaches attempt to circumvent manual weight tuning via evolutionary/LLM coding (Han et al., 2024; Cuzin-Rambaud et al., 2025), STL temporal-logic robustness feedback (Gómez Ruiz et al., 2025), artificial potential fields (Lin et al., 2022), adaptive curriculum schedules (Yang et al., 2026; Park et al., 2025), or joint Bayesian tuning of reward weights (Özkaya & Gauger, 2026). Yet changing base reward weights or inserting non-potential artificial potential fields (APFs) modifies the true MDP objective itself, confounding comparisons across algorithms unless researchers rigorously distinguish base task specification $R$ from policy-invariant shaping $F$ and evaluate policies strictly against the unmodified task reward and physical safety metrics (Ibrahim et al., 2024; Roy, 2024; Leike et al., 2017).

### 3.6 Potential-Based Reward Shaping

Potential-Based Reward Shaping (PBRS), introduced by Ng et al. (1999), adds a shaping term $F(s, a, s') = \gamma \Phi(s') - \Phi(s)$ to the base reward $R'(s, a, s') = R(s, a, s') + F(s, a, s')$ using a bounded state potential $\Phi: S \to \mathbb{R}$ and discount factor $\gamma$ matching the learning MDP. Ng et al. (1999) proved this exact difference form is both necessary and sufficient (without assumptions over transitions or base rewards) to guarantee that optimal and near-optimal policy sets remain invariant. Subsequent theory tightened critical caveats for deep RL implementations:

1. **Episodic terminal potential constraint:** Grześ (2017) proved that in finite-horizon episodic MDPs, allowing $\Phi(s_{\text{terminal}}) \neq 0$ breaks policy invariance by injecting uncompensated horizon-dependent potential residuals across episodes of varying length; strict invariance requires $\Phi(s_{\text{terminal}}) = 0$ on true terminal states (distinct from horizon truncations per Kwiatkowski et al., 2025).
2. **Q-value initialization equivalence and deep RL mismatch:** Wiewiora (2003) proved that in tabular TD learning (Q-learning/SARSA), PBRS produces updates identical to initializing $Q_0(s,a) \leftarrow Q_0(s,a) + \Phi(s)$. Extending this insight directly to deep RL, Müller and Kudenko (2025) proved that untrained DQN networks hold non-zero random initial values $Q_{\text{init}}$ that conflict with external step rewards $r_\infty$ unless $\Phi$ is shifted by a constant bias $b$ or scaled appropriately, directly determining whether PBRS accelerates or hinders DQN exploration on benchmarks such as CartPole.
3. **Finite-budget and misspecification fragility:** Gupta et al. (2023) demonstrated theoretically and over 10-50 random seeds that asymptotic policy invariance does not prevent PBRS from hurting empirical learning under finite update budgets, off-policy bootstrapping, or greedy exploration biases if $\Phi$ is poorly aligned with $V^*(s)$ (consistent with Zou et al., 2019).
4. **Static vs dynamic potentials and intrinsic shaping:** Devlin and Kudenko (2012) proved time-varying dynamic potentials require the time-indexed form $F(s,t,s',t') = \gamma\Phi(s',t') - \Phi(s,t)$ (used alongside action shielding/trauma replay in Lv et al., 2022, and learned value bootstrapping in Adamczyk et al., 2025), while Forbes et al. (2024a, 2024b) and Wang et al. (2023) converted non-Markovian intrinsic bonuses and bisimulation metrics into potential-based forms.
5. **Algorithm-specific shaping sensitivity and driving potentials:** Park et al. (2025) provided rare visual and empirical evidence (across 6 seeds) that potential-based dense rewards noticeably smooth DQN's Q-value loss surface while barely smoothing PPO's policy loss landscape. Meanwhile, driving-domain shaping works such as Berducci et al. (2025) (10-seed hierarchical safety-gated PBRS on robotics/safe driving), Choi and Kim (2025) (predictive Safety Potential in CARLA roundabouts), and De Moor et al. (2022) (DQN heuristic teacher PBRS in inventory control) highlight the promise of structured domain potentials. Notice that Behboudian et al. (2022) also documented how dynamic advice-based PBRS variants can slow convergence unless carefully calibrated. Collectively, while PBRS theory is mature, whether a stationary physical-kinematic driving potential $\Phi(s)$ (enforcing $\Phi(s_{\text{terminal}})=0$ and matching $\gamma$) affects discrete off-policy DQN vs on-policy clipped PPO asymmetrically inside `highway-env` remains largely untested under controlled multi-seed and HPO protocols.

### 3.7 Autonomous and highway driving

Microscopic highway simulation provides a tractable decision-making testbed bridging classic traffic flow physics and tactical RL planning (Leurent, 2018; Bécsi et al., 2018; Li et al., 2026). Compared against 3D physics engines such as CARLA or Unity ML-Agents, where visual rendering and continuous control can demand 11M-363.5M steps (Berta et al., 2024; Kaur et al., 2021; Czechowski et al., 2025; Lazzaroni et al., 2024), Farama's `highway-env` decouples perceptual complexity via compact 2D kinematic state arrays (`Kinematics` observation) and `DiscreteMetaAction` commands (`LANE_LEFT`, `IDLE`, `LANE_RIGHT`, `FASTER`, `SLOWER`), while simulating surrounding drivers via IDM longitudinal car-following and MOBIL lane-change dynamics (Leurent, 2018; Liu, 2026). Yet literature comparisons across `highway-env` studies expose sharp configuration discrepancies: `highway-v0` vs `highway-fast-v0` alter simulation frequency (15 Hz vs 5 Hz), lane count (4 vs 3), traffic count (50 vs 20), episode duration (40 s vs 30 s), and initial ego vehicle spacing (2 vs 1.5), altering task density and decision tempo alongside wall-clock speed (`highway-fast-v0` used in Ghasemi, 2025, vs custom 4-lane/3-lane IDM/MOBIL setups in Liu, 2026, Ye et al., 2026, and Han et al., 2024). Moreover, driving studies measure competing facets of policy behavior: Liu (2026) and Ghasemi (2025) show high speed/lane-change frequency in DQN trades off against collision rates (20-36.36%), whereas Shu et al. (2025) and Choi and Kim (2025) warn that poorly calibrated safety terms encourage sluggish high-TTC car-following. Finally, real-world generalization gaps persist: idealized IDM/MOBIL surrounding drivers lack erratic human negotiation uncertainty (Ye et al., 2026; Dulac-Arnold et al., 2021; Tagor, 2025; Chen et al., 2021), requiring explicit thesis boundaries against claiming physical vehicle transfer.

### 3.8 Hyperparameter tuning and Optuna

Reinforcement learning exhibits steep hyperparameter sensitivity across architectures, exploration schedules, update batch sizes, and discount factors (Henderson et al., 2018; Eimer et al., 2023; Chen et al., 2024). Recent large-scale AutoRL evidence overturns naive assumptions that library defaults or minor learning-rate tweaks suffice:

- **Dominance of discount and structural parameters:** In 408 Optuna PPO trials across quadrotor navigation tasks (analyzed via fANOVA over 10 replication runs), Ito et al. (2026) discovered that discount factor $\gamma$ accounted for 32-38% of performance variance (over twice any other parameter), whereas learning rate explained only 3.9% despite shifting 18x across optima. Task-specific tuning outperformed generic defaults by 10-50%.
- **Algorithm-by-environment HPO landscapes:** Across 4,096 benchmark runs and 10-seed evaluations in ARLBench, Becktepe et al. (2026) demonstrated that optimal hyperparameter landscapes vary starkly across RL algorithms (value-based vs policy-gradient) and environments.
- **Reward-hyperparameter co-dependence:** In autonomous parking DQN experiments, Özkaya and Gauger (2026) paired reward calibration with algorithmic hyperparameters inside 14-dimensional Gaussian-process Bayesian optimization (10M training steps per trial), establishing that shaping effectiveness and DQN hyperparameters are tightly coupled rather than orthogonal. Similarly, Jaeger et al. (2025) showed PPO minibatch size alone reverses whether complex shaped driving rewards learn or collapse, while Lv et al. (2022) flagged lack of systematic HPO as a primary limitation in highway DPBRS.
- **Seed overfitting and HPO tooling:** Eimer et al. (2023) proved using Brax and Procgen benchmarks (3x5 tuning seeds tested on 10 independent test seeds) that HPO tuning landscapes vary heavily with tuning seeds, producing sharp incumbent-to-test performance drops unless tuning seeds are held strictly disjoint from evaluation seeds. Akiba et al. (2019) and Falkner et al. (2018) establish Optuna's TPE/pruning foundations while cautioning that early pruning on noisy intermediate RL curves risks discarding slow-converging configurations unless minimum rung steps are respected. Consequently, comparing fixed library/baseline settings against independently Optuna-tuned settings under equal trial budgets is essential to prevent hyperparameter bias from masquerading as either algorithmic superiority or reward-shaping gain.

### 3.9 Experimental design, benchmarking, and reproducibility

Across the reviewed methodological core, consensus converges on strict experimental hygiene to address the deep RL reproducibility crisis (Henderson et al., 2018; Pineau et al., 2020; Patterson et al., 2024):

1. **Multi-seed statistical power and dispersion:** Evaluating 3 to 5 random seeds (still widespread in applied papers such as Ye et al., 2026, or earlier papers like Schulman et al., 2017) lacks statistical power and masks outlier skew (Colas et al., 2018; Mathieu et al., 2024). Benchmarks should use $\ge 10$ independent test seeds (Becktepe et al., 2026; Eimer et al., 2023; Huang et al., 2024; Berducci et al., 2025), separate HPO tuning seeds from held-out evaluation seeds (Eimer et al., 2023; Patterson et al., 2024; Bouthillier et al., 2021), and evaluate generalization across standardized evaluation episodes (Packer et al., 2019; Jordan et al., 2020).
2. **Interval metrics and statistical testing:** Following Agarwal et al. (2021) and Colas et al. (2018), studies should report per-seed raw outcomes alongside distributional summaries (Interquartile Mean [IQM], median, mean, SD), stratified bootstrap confidence intervals, and non-parametric or unequal-variance hypothesis tests (such as Welch's *t*-test / permutation or rank tests with multiplicity awareness per Mathieu et al., 2024), explicitly modeling interaction effects in factorial designs.
3. **Unshaped evaluation isolation and artifact provenance:** Echoing Leike et al. (2017), Henderson et al. (2018), Pineau et al. (2020), and Huang et al. (2024), training logs must isolate base environment reward $R$, PBRS shaping term $F$, and shaped training reward $R'$ separately, evaluate all trained models under identical unshaped test protocols (`deterministic=True`, raw $R$, crash rate, speed, survival steps), and record exact software versions, seeds, configs, hardware/OS specs, and model checkpoints.

---

## 4. Synthesis matrix

Table summarizes all 37 Core studies plus 8 high-relevance Supporting studies (`N = 45`). Every entry matches a full record in Section 2.1 or Section 2.4.

| Study (APA author-date) | Topic | Algorithm | Environment/task | Reward method | HPO/tuning | Seeds/evaluation | Main finding | Limitation | Thesis relevance |
|---|---|---|---|---|---|---|---|---|---|
| Sutton & Barto (2016) | RL theory | Tabular TD / Q / PG | Finite/episodic MDPs | Base MDP $R$ | Analytical examples | Formal textbook | Bellman optimality, discounting, exploration-exploitation | 2016 2nd-ed draft | Core MDP / episodic framework |
| Ng et al. (1999) | PBRS theory | General MDP | Gridworld / nav | Static PBRS $\gamma\Phi(s')-\Phi(s)$ | Analytical proof | Exact convergence | Necessary & sufficient policy invariance theorem | Tabular / asymptotic assumptions | Exact PBRS invariance theorem |
| Wiewiora (2003) | PBRS theory | Q-learning / SARSA | Tabular / continuous | PBRS vs $Q_0+\Phi$ | Analytical proof | Exact equivalence | PBRS equals Q-table initialization bias | Fails exact neural Q-init | Explains DQN PBRS mechanism |
| Devlin & Kudenko (2012) | Dynamic PBRS | Single & MARL | Dynamic benchmarks | Time-varying $F(s,t,s',t')$ | Analytical proof | Single/multi-agent | Time-indexed potentials preserve policy invariance | Pre-DRL; non-highway | Separates static vs dynamic PBRS |
| Grześ (2017) | Episodic PBRS | Episodic MDPs | Absorbing / finite | $\Phi(s_{\text{terminal}})=0$ | Analytical proof | Episodic theory | Nonzero terminal $\Phi$ breaks invariance | Ignores truncation wrappers | Enforces terminal potential zeroing |
| Behboudian et al. (2022) | Explicit shaping | Dynamic advice RL | Control benchmarks | DPBA vs PIES | Algorithmic study | Controlled runs | Dynamic advice can slow learning; PIES helps | Requires policy-bias hooks | Contrasts wrapper vs action bias |
| Forbes et al. (2024a) | PBIM shaping | Deep RL IM | Exploration tasks | Intrinsic-to-PBRS | Tuned baselines | Benchmark runs | PBIM stops intrinsic reward hacking | Trainable IM focus | Shows non-PBRS hacking hazard |
| Gupta et al. (2023) | PBRS failure modes | Off/on-policy RL | Gridworld & control | Heuristic & BARFI | Bi-level tuning | 10-50 seeds | Finite-budget PBRS can hurt under bias | Extra meta-HPs in BARFI | Explains finite-budget PBRS drop |
| Ibrahim et al. (2024) | Reward survey | Diverse DRL | Robotics / AD / games | PBRS & reward eng. | Reviews tuning need | 5 seeds (MRN) | Survey of PBRS vs manual reward fragility | Survey; no new highway run | Contemporary PBRS taxonomy |
| Müller & Kudenko (2025) | Deep PBRS scaling | Tabular & DQN | CartPole + tabular | Bias-shifted & exp $\Phi$ | $\Phi$ bias sweep $b$ | Multi-seed eval | $Q_{\text{init}}$ and $r_\infty$ govern DQN PBRS efficacy | Discrete simple tasks | Direct DQN PBRS bias insight |
| Park et al. (2025) | Sparse-dense schedule | DQN vs PPO | Gridworld, rob., 3D | Sparse vs potential dense | Transition timing | 6 seeds | Potential dense smooths DQN Q-surface > PPO | Staged, non-highway | Mechanistic DQN vs PPO shaping contrast |
| Berducci et al. (2025) | Hierarchical PBRS | Continuous DRL | 8 robotics / driving | Safety-gated HPRS | Priority weights | 10 seeds | Priority-gated PBRS beats linear MORL | Continuous control only | Safety-gated driving potential |
| Roy (2024) | Reward specification | Multi-obj DRL | Control / discovery | Constraints & aux | Constrained spec | 3-10 seeds | Naive multi-term weights misalign behavior | Non-highway focus | Motivates raw vs shaped separation |
| Laidlaw et al. (2025) | Reward hacking | ORPO / PPO | Traffic / safety grids | Proxy vs ORPO | $\chi^2$ reg. search | 5 seeds (med/SD) | Optimizing unaligned proxies breaks true goals | Uses ref occupancy reg. | Justifies unshaped traffic eval |
| Mnih et al. (2013) | DQN origin | DQN (replay) | 7 Atari 2600 games | Clipping Atari score | Fixed Atari HPs | Eval runs | Replay buffer breaks sample correlation | Pre-target-network | Foundation of DQN off-policy replay |
| Mnih et al. (2015) | DQN stabilization | DQN (replay+target) | 49 Atari 2600 games | Atari clipped scores | Fixed HPs | Validation frames | Target network stabilizes discrete DQN | High variance / discrete | Primary DQN baseline algorithm |
| Schulman et al. (2017) | PPO origin | PPO (clipped) | Atari + MuJoCo | Standard benchmarks | Fixed benchmark HPs | 3 random seeds | Clipped multi-epoch updates stabilize PG | 3-seed early report | Primary PPO baseline algorithm |
| Schulman et al. (2018) | PG vs Q theory | Soft-Q vs PG | Atari | Max-entropy RL | Matched testbed | 3 random seeds | Soft-Q gradients match entropy PG | Not standard hard DQN | Clarifies theoretical vs empirical DQN/PPO |
| Huang et al. (2022) | A2C vs PPO | SB3 A2C / PPO | Atari / Gym | Standard Gym reward | Matched A2C config | Controlled runs | A2C = restricted 1-epoch RMSprop PPO | Confined to restricted PPO | Correctly grounds A2C exclusion |
| Andrychowicz et al. (2021) | On-policy tricks | Actor-critic / PPO | Continuous MuJoCo | Standard MuJoCo | 50+ ablations | 3 seeds / sweep | GAE & value loss clipping shift PPO sharply | Non-highway continuous | Justifies single codebase (`SB3`) |
| Raffin et al. (2021) | RL software | SB3 (DQN/PPO/A2C) | Gym suites | Benchmark defaults | Reference baselines | 95% unit-tested | Standardized PyTorch baselines prevent drift | v1 specs vs `2.9.2` | Fixed algorithm library citation |
| Kwiatkowski et al. (2025) | Environment API | RL interface | Gymnasium suites | Standardized step | API design | Ecosystem tests | Splits `terminated` vs `truncated` semantics | Python loop overhead | Terminal vs truncation boundary |
| Leurent (2018) | Highway simulator | `highway-env` | Tactical driving | Speed+lane+collision | Configurable dicts | Library software | Compact kinematic MDP (`1.12.1` installed) | Variant task diffs | Primary experimental testbed |
| Abouelazm et al. (2024) | AD reward survey | General AD RL | Autonomous driving | Safety/comfort/prog | Manual weight survey | Literature review | No standardized AD reward; uncalibrated sums | No benchmark runs | Separates base reward vs shaping |
| Li et al. (2026) | AD motion planning | Value / PG / WM | Car-following / lane | Driving task rewards | Reviews tuning needs | Literature survey | Planner & reward trade-offs are scenario-bound | Conceptual synthesis | Frames tactical highway subproblem |
| Choi & Kim (2025) | Safety potential | SAC + Pure Pursuit | CARLA roundabout | Safety Potential (SP) | Matched SAC setup | Eval episodes | Predictive risk SP beats distance/TTC terms | Longitudinal-only control | Informs traffic risk potentials |
| Ghasemi (2025) | Farama Highway RL | DQN, PPO, A2C | `highway-fast-v0` +2 | Default Farama reward | Manual `lr=5e-4, g=0.9` | Qualitative/metrics | DQN ~20% crash vs PPO/A2C <10%; PPO best | Un-tuned manual HPs; no PBRS | Direct `highway-fast-v0` baseline clue |
| Liu (2026) | Highway lane change | DQN, PPO, SAC, DDPG | 4-lane `highway-env` | Tuned IDM/MOBIL task | Manual per algo | Eval collision/speed | DQN 90.27 km/h / 36.36% crash vs PPO 29-31% | Unequal HPs; no CIs/PBRS | Direct `highway-env` speed-crash baseline |
| Setiawan et al. (2024) | Driving modes | DQN | `highway-env` 3 modes | Mode-specific tasks | Mode comparison | Eval success/reward | High success (90.75-95.88%) yet lower dense return | DQN only; no PPO/PBRS | Supports multi-metric highway eval |
| Ye et al. (2026) | Risk-sensitive PPO | RSDPPO vs PPO | 3-lane IDM/MOBIL | Summed safety+eff. | Fixed `lr=1e-4, g=0.97` | 5 seeds, 300k steps | Distributional PPO improves safety margin | No DQN, HPO, or PBRS | Baseline 300k-step highway scale |
| Jaeger et al. (2025) | PPO reward scaling | PPO / AC-PPO | nuPlan / CARLA PlanT | Additive vs simple | Batch size scaling | Val14 benchmark | Additive multi-term rewards break large-batch PPO | Heavy privileged setup | Explains PPO-reward-batch failure |
| Chen et al. (2021) | Highway overtaking | Self-attn PPO | 2-way road IDM | Engineered overtaking | Manual PPO tuning | 20 random seeds | Attention PPO overtakes opposing IDM traffic | No DQN / no PBRS | Interactive IDM traffic benchmark |
| Han et al. (2024) | LLM highway reward | RL + Claude 3 | 3 highway densities | LLM-evolved rewards | Iterative reflection | 100 test scenarios | Evolved rewards +22% success across densities | Modifies base $R$; no PBRS | Shows traffic-density sensitivity |
| Lv et al. (2022) | Safe highway LC | DDPG+SR+SP+TM | 2-lane merge/LC | DPBRS + safety rules | Manual (compute limit) | Ablated trajectories | Combined safety+DPBRS beats baselines | Confounded modules; no HPO | Motivates isolated PBRS + HPO |
| de la Fuente & Vidal Guerra (2024) | SB3 comparison | DQN, PPO, A2C | Atari Breakout | Raw game score | Matched SB3 setup | Single-task curves | DQN competitive under clear immediate feedback | Single Atari domain | Shared-SB3 comparative methodology |
| Akiba et al. (2019) | HPO framework | TPE / CMA-ES / ASHA | Benchmarks | Validation loss | Dynamic Optuna API | Framework design | Define-by-run search + pruning cuts HPO cost | Needs RL-specific guards | Core Optuna HPO engine (`5.1.0`) |
| Eimer et al. (2023) | RL HPO protocol | PPO & AutoRL | Brax + Procgen | Environment returns | DEHB & Random Search | 3x5 tuning, 10 test | Tuning seeds overfit; HPs flip rankings | No driving / no PBRS | Mandatory disjoint tune vs test seeds |
| Ito et al. (2026) | PPO HPO sensitivity | PPO + Optuna | 4 drone nav tasks | Gate-passing reward | 408 Optuna + fANOVA | 10 seeds, LOO CV | $\gamma$ explains 32-38% variance vs lr 3.9% | PPO only; no driving | Guides Optuna search-space priority |
| Becktepe et al. (2026) | AutoRL landscape | Multi-algo HPO | ARLBench suite | Standard Gym returns | 4,096 runs / task | 10 seeds | Optimal HP landscapes differ by algo x env | Standard Gym tasks | Validates algo-specific HPO (`10` seeds) |
| Özkaya & Gauger (2026) | Reward + HPO coupling | DQN + GP-BO | Parallel parking | Param. coverage/dist | 14D BO (10M steps) | 1,000 val spawns | Reward params & DQN HPs co-depend strongly | Low-speed parking; non-PBRS | Core H3/H4 DQN+HPO coupling evidence |
| Henderson et al. (2018) | Reproducibility | DDPG, ACKTR, TRPO, PPO | MuJoCo Gym | Scaled env returns | HP/seed/code sweeps | Multi-seed stats | Codebase, scaling, HPs, seeds dominate results | Continuous control focus | Mandates fixed lib & significance tests |
| Colas et al. (2018) | Statistical power | Deep RL comparisons | Empirical & power | Return distributions | Methodological | Seed power analysis | 3-5 seeds underpowered; use Welch/bootstrap CIs | Assumes independent runs | Sets $\ge 10$-seed & Welch/CI rules |
| Bouthillier et al. (2021) | Benchmark variance | General ML / DL | Variance models | Benchmark scores | Multi-source HPO | Power / Type-I bounds | Fixing HPs or single noise inflates false claims | Supervised-ML framing | Supports HPO-parity statistical rigor |
| Pineau et al. (2020) | Reproducibility audit | NeurIPS ML program | NeurIPS / ReScience | Diverse benchmarks | Reporting checklist | Program audit | Version, seed, compute & HP disclosure vital | General ML guidelines | Shapes `EXPERIMENT.md` logging artifacts |
| Agarwal et al. (2021) | Statistical eval | ALE / Procgen / DMC | Aggregate benchmarks | Normalized scores | Re-analysis via `rliable` | 200k-boot stratified | Point estimates mislead; use IQM & bootstrap CI | Focused on multi-task | Primary `rliable` / IQM CI framework |
| Patterson et al. (2024) | Empirical RL design | Value & PG baselines | Diagnostic MDPs | Controlled returns | Separate tune vs test | 5-30+ seed guidance | Strict HPO-test separation + spread reporting | Methodological handbook | Core experimental design authority |
| Mathieu et al. (2024) | Sequential stats | Deep RL agents | Multi-agent ranks | Empirical returns | Multi-comparison | Adaptive group test | Fewer than 5 seeds invalid for multi-agent rank | Preprint; dynamic runs | Guards E01-E08 multi-arm error rate |

---

## 5. Research-gap argument structure

The following six-step argument is presented as a **candidate research-gap rationale** grounded in the verified corpus above. It awaits researcher review and Phase 0 Exit Gate approval before Phase 1 pilot execution or any methodological lock-in.

1. **What the literature establishes about reward shaping and PBRS:**
   Potential-Based Reward Shaping guarantees optimal policy invariance in stationary Markov Decision Processes when formulated strictly as $F(s, a, s') = \gamma \Phi(s') - \Phi(s)$ (Ng et al., 1999), provided episodic terminal states enforce $\Phi(s_{\text{terminal}}) = 0$ (Grześ, 2017) and discount factor $\gamma$ matches the learner (Ibrahim et al., 2024). Unlike arbitrary additive bonuses, artificial potential fields (Lin et al., 2022), or LLM-modified rewards (Han et al., 2024), genuine PBRS preserves the underlying task optimum in theory. Crucially, however, recent deep RL theory and experiments reveal that asymptotic invariance does not guarantee finite-budget acceleration or equality across learners: PBRS acts equivalently to $Q$-value bias initialization in TD updates (Wiewiora, 2003), interacts directly with untrained neural $Q_{\text{init}}$ scales and base step rewards in DQN (Müller & Kudenko, 2025), smooths DQN loss surfaces differently from PPO policy landscapes (Park et al., 2025), and can degrade finite-budget convergence when poorly calibrated (Gupta et al., 2023).

2. **What the literature establishes about DQN and PPO in autonomous highway driving:**
   Discrete tactical highway driving in `highway-env` exposes clear behavioral divergence between off-policy Q-learning (DQN) and on-policy clipped surrogate actor-critic optimization (PPO). Empirical highway comparisons consistently report that DQN attains high travel speeds and frequent lane changes alongside substantially higher collision rates (`~20%` crash rate in `highway-fast-v0` in Ghasemi, 2025, Section 3.6; `90.27 km/h` with `36.36%` crashes in 4-lane IDM/MOBIL in Liu, 2026, Section 8.2), whereas PPO achieves lower crash rates (`<10%` in Ghasemi, 2025; `~29-31%` unsupervised and `22.52%` with supervised warm-start in Liu, 2026) and higher survival margins when scaled cleanly (Ye et al., 2026; Ma et al., 2025). Yet existing `highway-env` comparisons rely largely on uncalibrated manual hyperparameters (Ghasemi, 2025; Liu, 2026; Setiawan et al., 2024), confound non-PBRS shaping or extra modules with algorithm mechanics (Lv et al., 2022), and expose sensitivity of PPO to additive multi-term rewards under larger batch sizes (Jaeger et al., 2025). Moreover, Huang et al. (2022) clarify that default multi-epoch PPO behaves distinctly from constrained A2C.

3. **What studies reveal about hyperparameter sensitivity and optimization in RL:**
   Deep RL rankings depend heavily on hyperparameter selection, codebase defaults, and seed separation (Henderson et al., 2018; Andrychowicz et al., 2021; Bouthillier et al., 2021). Optuna fANOVA decompositions show that structural RL hyperparameters such as $\gamma$ drive 32-38% of PPO performance variance (Ito et al., 2026), ARLBench demonstrates algorithm-by-environment HPO landscape heterogeneity across 4,096 runs (Becktepe et al., 2026), and Eimer et al. (2023) demonstrate tuning-seed overfitting unless optimization and final evaluation seeds stay strictly disjoint. Most pointedly, Özkaya and Gauger (2026) demonstrate strong co-dependence between dense reward shaping parameters and DQN hyperparameters via Bayesian optimization.

4. **Which combinations remain insufficiently investigated in the reviewed corpus:**
   While pairwise pieces exist, **no reviewed study in this corpus isolates a controlled $2 \times 2 \times 2$ factorial comparison crossing RL algorithm (`DQN` vs `PPO`) $\times$ reward structure (`Unshaped` vs `Policy-Invariant PBRS` with $\Phi(s_{\text{terminal}})=0$) $\times$ hyperparameter protocol (`Fixed baseline` vs `Independent matched-budget Optuna HPO`) inside a single shared `highway-env` codebase (`stable-baselines3`) with disjoint tuning and $\ge 10$-seed testing, unshaped evaluation isolation, and distributional confidence-interval analysis (`rliable` / IQM).** Existing highway comparisons test unshaped baselines under manual hyperparameters (Ghasemi, 2025; Liu, 2026; Setiawan et al., 2024), couple non-invariant heuristics with un-tuned learners (Lv et al., 2022), or mix reward coefficients inside single-algorithm HPO loops (Özkaya & Gauger, 2026).

5. **Why this remaining question matters:**
   If PBRS helps one algorithm (for example, DQN via Q-value landscape guidance) under fixed defaults yet shifts ranking or reverses sign once each algorithm-reward cell is independently Optuna-tuned under matched compute budgets, then naive fixed-hyperparameter studies risk attributing *hyperparameter bias* or *reward-scale mismatch* to either algorithmic superiority or reward-shaping efficacy. Resolving the interaction among algorithm update rule, strictly policy-invariant PBRS, and independent HPO directly improves scientific validity in deep RL safety evaluation for tactical driving.

6. **Candidate scope: What this thesis will test and what it will not claim:**
   - **Will test (candidate scope pending researcher exit-gate approval):** Holding the simulator (`highway-env` chosen after Phase 1 pilot between `highway-v0` and `highway-fast-v0`), RL implementation (`stable-baselines3 2.9.2`), training timestep budget, evaluation seeds, and unshaped base reward evaluation constant, measure main effects and two-/three-way interactions of `{DQN, PPO} x {Unshaped, PBRS} x {Fixed, Optuna HPO}` on unshaped evaluation return, crash rate, average speed, episode survival length, and wall-clock efficiency across $\ge 10$ independent test seeds.
   - **Will not claim:** Real-world physical vehicle transfer or safety certification (Dulac-Arnold et al., 2021; Ye et al., 2026), universal superiority across non-PBRS shaping methods, continuous-control environments, or different simulator physics (such as CARLA/nuPlan), nor equivalence between default PPO and excluded A2C (Huang et al., 2022).

---

## 6. APA 7 quality checks

- [x] Author names and order verified against page 1 of every accessible PDF in `papers/` (including multi-author truncation resolution on Kwiatkowski et al., 2025; Hoffman et al., 2022; Huang et al., 2024; Mnih et al., 2015; Pineau et al., 2020; Ibrahim et al., 2024).
- [x] Publication or preprint years verified against PDF headers/timestamps (correcting `DRAFT_REPORT_ORIGINAL.md` errors on `Ghasemi, 2025`, `Sadikovikj, 2025`, `Henderson et al., 2018`, `Agarwal et al., 2021`, `Kwiatkowski et al., 2025`).
- [x] Article title sentence-case capitalization and punctuation applied consistently across Section 2.1 entries.
- [ ] Journal/conference/book publication details checked completely: core venues/arXiv IDs verified, while specific unprinted volume/issue/page spans remain explicitly tagged `[VERIFY]` where external publisher lookup is still pending.
- [ ] DOI / URL formatting checked completely: verified DOIs formatted as `https://doi.org/...` URLs where present in PDFs; missing print DOIs explicitly marked `[VERIFY]` rather than fabricated.
- [x] In-text citations in Sections 3-5 strictly use APA 7th author-date format (zero arbitrary letter-number internal paper IDs).
- [x] Multiple works by same author/year disambiguated (`Forbes et al., 2024a` vs `Forbes et al., 2024b`).
- [x] Every in-text citation in Sections 3-5 corresponds to an audited entry in Section 2.1 or Section 2.4 (`Engstrom et al., 2020` and `Sutton & Barto, 1998` are explicitly excluded from substantive citation with Section 2.2/2.3 audit notes).
- [x] Secondary citations avoided where primary source is available (`Ng et al., 1999` read visually across all 10 rendered pages; `Sutton & Barto, 2016` verified directly; missing `Engstrom et al., 2020` flagged rather than cited secondhand).
