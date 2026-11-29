# Literature Corpus, Bibliography, and Synthesis

**Purpose:** Single consolidated source for the paper inventory, APA 7th edition bibliography, paper records, and thematic literature synthesis.

**Status:** Structure established; bibliographic extraction and verification pending. No paper metadata should be invented.

## 1. Corpus processing rules

1. Inventory all PDFs in `papers/`.
2. Calculate SHA-256 hashes to detect exact duplicates.
3. Check bibliographic identity before removing near-duplicates.
4. Verify title, author order, publication year, venue, volume/issue/pages, and DOI from the PDF or reliable publication metadata.
5. Rename retained PDFs as `Author_Year_ShortTitle.pdf`.
6. Maintain an old-filename → canonical-filename mapping during cleanup.
7. Do not assume every paper is relevant.
8. Use APA 7th edition author-date citations in synthesis text.
9. Do not use arbitrary internal IDs such as P01 as citations.
10. If metadata is uncertain, mark it `[VERIFY]`; never guess.

## 2. Bibliography and compact paper records

Add one record per retained paper using this template:

### [Short descriptive heading]

**APA 7 reference:** [Complete reference; verify against source.]

**DOI / URL:** [If verified.]

**Abstract:** [Abstract text if appropriate, or clearly labeled concise summary.]

**Research objective:** [What question/problem does the study address?]

**Method:** [Algorithm, environment, dataset, experimental setup, evaluation.]

**Main findings:** [What does the paper actually report?]

**Limitations:** [Limitations stated by authors or evident from the study; distinguish the two.]

**Relevance to this thesis:** [Specific connection to DQN/PPO, PBRS, highway driving, HPO, evaluation, or reproducibility.]

**Evidence notes:** [Page/section/table/figure supporting important extracted claims.]

---

## 3. Thematic synthesis

### 3.1 Reinforcement Learning foundations
Extract:
- MDP formulation.
- State, action, transition, reward, policy, return, discount factor.
- Value functions and Bellman relationships.
- Exploration/exploitation.
- Episodic tasks and termination.
- Sources suitable for foundational theory.

### 3.2 Deep Reinforcement Learning
Extract:
- Function approximation.
- Neural-network-based policy/value learning.
- Stability and reproducibility challenges.
- Sources explaining the role of deep learning in RL.

### 3.3 DQN
Extract:
- Q-learning basis.
- Deep Q-network.
- Experience replay.
- Target network.
- Exploration strategy.
- Discrete action-space implications.
- Relevant autonomous-driving applications and limitations.

### 3.4 PPO
Extract:
- Policy-gradient basis.
- Actor-critic structure.
- Advantage estimation.
- Clipped surrogate objective.
- On-policy data collection and update behavior.
- Relevant autonomous-driving applications and limitations.

### 3.5 Reward engineering and reward shaping
Extract:
- Reward specification challenges.
- Sparse/dense reward issues.
- Reward hacking and unintended incentives.
- Distinction between changing the task objective and adding policy-invariant shaping.
- Autonomous-driving reward components and safety implications.

### 3.6 Potential-Based Reward Shaping
Extract:
- Canonical PBRS formulation.
- Policy-invariance result and assumptions.
- State potential requirements.
- Discount factor consistency.
- Episodic/terminal-state treatment.
- Applied PBRS studies.
- Potential-function design choices and limitations.
- Evidence about interactions with different RL algorithms.

### 3.7 Autonomous and highway driving
Extract:
- Highway task structure.
- Lane changing, speed control, headway, collision, and traffic interaction.
- Simulator characteristics.
- Observation/action representations.
- Reward components and termination criteria.
- Limits of simulation-to-real-world generalization.

### 3.8 Hyperparameter tuning and Optuna
Extract:
- RL sensitivity to hyperparameters.
- Manual tuning limitations.
- HPO methods and trial budgets.
- Search-space design.
- Objective noise and seed variance.
- Pruning and computational cost.
- Fair comparisons between fixed settings and HPO.

### 3.9 Experimental design, benchmarking, and reproducibility
Extract:
- Independent random seeds.
- Training versus evaluation.
- Sample size and variance.
- Learning curves and confidence intervals.
- Benchmarking practices.
- Statistical comparisons and interaction effects.
- Logging, checkpoints, versioning, and reproducibility.

## 4. Synthesis matrix

Use a compact table during review:

| Study (APA author-date) | Topic | Algorithm | Environment/task | Reward method | HPO/tuning | Seeds/evaluation | Main finding | Limitation | Thesis relevance |
|---|---|---|---|---|---|---|---|---|---|
| [Complete after verification] | | | | | | | | | |

## 5. Research-gap argument structure

Build the gap in this order:

1. What the literature has established about reward shaping/PBRS.
2. What the literature has established about DQN and PPO in relevant driving tasks.
3. What studies have investigated about hyperparameter sensitivity and optimization in RL.
4. Which combinations or comparisons remain insufficiently investigated in the reviewed corpus.
5. Why the remaining question matters.
6. What this thesis will test, and what it will not claim.

A candidate gap to investigate is whether PBRS effects differ between DQN and PPO and whether those effects change under fixed versus independently HPO-selected configurations. This is only a candidate until the corpus is reviewed and the claim is supported.

## 6. APA 7 quality checks

- [ ] Author names and order verified.
- [ ] Year verified.
- [ ] Article title capitalization/punctuation checked.
- [ ] Journal/conference/book title and formatting checked.
- [ ] Volume, issue, page range or article number checked.
- [ ] DOI formatted as a URL where available.
- [ ] In-text citations use author-date style.
- [ ] Multiple works by same author/year disambiguated.
- [ ] Every in-text citation has a reference entry.
- [ ] Every reference entry is cited where appropriate.
- [ ] Secondary citations are avoided when the primary source is available.
