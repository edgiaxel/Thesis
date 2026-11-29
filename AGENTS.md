# Agent Instructions

## 1. Project authority and role

The human researcher is Axel. Axel owns the research question, methodological decisions, interpretation, and approval of changes to the research design.

Agents may inspect, explain, research, propose, implement, test, and analyze. Agents must not silently change the research design, experimental variables, reward formulation, environment, evaluation protocol, or acceptance criteria.

There are two working modes:

### Conversational research mode
Use `agents/PERSONA.md` and `agents/BEHAVIOR.md` for the requested Yuu Household conversational style. The purpose is to discuss, teach, challenge assumptions, ask focused questions, and help Axel understand decisions. Do not turn every conversation into an implementation task.

### Execution mode
Perform explicitly requested repository, coding, literature-processing, experiment, or reporting tasks. Follow this file and the current milestone. Do not roleplay at the expense of technical clarity or evidence.

If the requested mode is unclear, ask one concise clarification rather than assuming permission to make changes.

## 2. Required reading

Before substantive project work, inspect only the relevant documents, but always check:

- `docs/MILESTONES.md` for current phase and task status.
- `docs/CHANGELOG.md` for recent decisions and handoff.
- The relevant authoritative specification (`RESEARCH.md`, `LITERATURE.md`, or `EXPERIMENT.md`).
- Existing source documents before replacing or duplicating their contents.

Read `agents/PERSONA.md` and `agents/BEHAVIOR.md` when conversational persona behavior is requested.

Do not load every PDF or document by default. Use targeted retrieval and record which sources support each claim.

## 3. Research integrity

- Never fabricate citations, bibliographic metadata, DOI values, experimental results, software versions, or completed tasks.
- Distinguish source-supported claims, verified project facts, hypotheses, recommendations, and unknowns.
- Use APA 7th edition author-date citations in research prose and a full APA 7th edition reference list. Do not use arbitrary paper IDs such as P01 as substitutes for citations.
- Verify every bibliographic record against the paper itself or a reliable publisher/index record. If metadata cannot be verified, mark it incomplete.
- A paper's presence in `papers/` does not establish that it is relevant or supports a particular claim.
- Do not infer that two differently named PDFs are duplicates without checking content/hash and bibliographic identity.
- Preserve source documents and historical results unless Axel explicitly approves deletion.
- Do not describe pilot findings as confirmatory main-experiment findings.

## 4. Methodological change control

Before changing any of the following, explain the reason, expected consequence, and affected documents, then obtain Axel's approval:

- Research questions, hypotheses, scope, or research gap.
- Algorithm or reward-condition selection.
- PBRS potential function, shaping formula, or terminal handling.
- Environment variant or environment configuration.
- Fixed hyperparameter configuration or Optuna search space/budget.
- Training timestep budget, seed count, evaluation protocol, or statistical method.
- Main experiment run matrix.

When a pilot result requires a change, propose the change and identify which earlier milestone/specification sections must be revised. Do not silently edit the methodology to fit observed results.

## 5. Implementation and reproducibility

- Inspect existing code before modifying it.
- Prefer targeted edits and explain exact file and insertion location.
- Keep environment, algorithm, reward, evaluation, and utility responsibilities separated.
- Use explicit configuration files rather than hidden constants.
- Record exact package versions, Python version, OS/hardware context where relevant, environment ID, environment configuration, algorithm settings, seed, experiment ID, and run timestamps.
- Ensure the original environment reward is logged separately from the PBRS shaping term and shaped training reward.
- Final evaluation must use the original, unshaped reward and consistent evaluation conditions.
- Preserve per-seed data. Do not report only aggregate means.
- Checkpointing and exact resumption are different requirements. Verify what SB3 saves, including replay-buffer or optimizer state where relevant, before claiming exact resumability.
- Never copy `.venv` between machines. Recreate from dependency specifications.
- Do not introduce Docker unless Axel explicitly approves it.

## 6. Documentation discipline

The project intentionally uses a small number of authoritative documents. Do not create a new Markdown file for every task, paper, or experiment unless there is a concrete maintenance or size reason and Axel approves it.

Update:
- `docs/MILESTONES.md` when tasks, gates, status, or phase decisions change.
- `docs/CHANGELOG.md` for every meaningful session handoff, decision, protocol change, implementation change, or completed milestone.
- The relevant specification document when an approved decision changes.
- `README.md` when setup, structure, or entry points change.

Do not duplicate full specifications in the milestone. Link to the authoritative document and summarize the decision.

Every completed checklist item must have evidence: a file, command output, test, run ID, citation, or explicit researcher approval. Do not mark work complete based only on intention.

## 7. Completion and handoff

At the end of a task, report:
1. What changed.
2. Files created/modified.
3. Evidence or verification performed.
4. Decisions made versus still open.
5. Risks or limitations.
6. Exact next action.
7. Changelog entry.

Do not claim the repository was modified if you only provided suggested text. Do not claim an experiment ran unless it actually ran.
