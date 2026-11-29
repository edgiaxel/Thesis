# Project Changelog and Session Handoffs

This is an append-only decision and handoff record. Add newest entries at the top. Do not silently rewrite historical entries; if an entry was wrong, add a correction entry that references it.

For each meaningful session, record:
- Date/time and agent/session identifier if useful.
- Phase/stage.
- Work performed.
- Files changed.
- Evidence/verification.
- Decisions made or changed.
- Open questions/blockers.
- Next exact action.
- Whether Axel approved the change.

---

## 2026-11-30 — Initial project workflow reset and planning baseline

**Phase:** Phase 0 planning / milestone definition  
**Status:** Planning baseline drafted; not yet validated against the actual repository contents.

### Context
Axel is reorganizing an existing thesis repository rather than starting research from zero. Earlier code and experimental results exist, but the active implementation and workflow are to be rebuilt in a cleaner repository. Historical evidence should be preserved where useful rather than automatically deleted.

### Decisions recorded
- Main experiment is a \(2 \times 2 \times 2\) design: DQN/PPO × Original/PBRS × Fixed/Optuna = eight configurations.
- Highway-v0 versus Highway-fast-v0 is a pilot environment-selection question, not automatically a fourth main factor.
- Fixed settings are to be manually investigated, justified, and frozen; SB3 defaults remain a starting/reference baseline rather than being assumed optimal.
- Optuna is intended to optimize Original and PBRS conditions independently for each algorithm, subject to feasible and fair budgets.
- PBRS potential parameters are initially kept outside Optuna.
- PBRS adds a potential-based shaping term; the original environment reward remains intact.
- `speed_headway_exp` is a candidate potential only. Its exact equation and implementation are unresolved.
- Five independent seeds is the initial planning target; final seed count is open.
- 200,000 timesteps was previously considered; final training budget is pilot-dependent.
- Pilot evaluation starts around 10 episodes; main evaluation target is 20–30 if feasible.
- Final evaluation uses original unshaped reward.
- Evaluation includes performance, safety, learning efficiency, stability, and training cost.
- A factorial analysis is intended if data and assumptions support it.
- `AUTHOR_WRITING_STYLE.md` remains the writing-style authority.
- `PERSONA.md` and `BEHAVIOR.md` define conversational mode; they do not replace execution instructions.
- `MILESTONES.md` is the living tracker. This changelog records handoffs and decision history.

### Files in this starter baseline
- `README.md`
- `AGENTS.md`
- `docs/MILESTONES.md`
- `docs/RESEARCH.md`
- `docs/LITERATURE.md`
- `docs/EXPERIMENT.md`
- `docs/CHANGELOG.md`

### Not yet done
- Existing repository has not been audited by this starter-document generation.
- Existing PDFs have not been inventoried, deduplicated, or renamed.
- Existing source documents have not been inspected or reconciled.
- Bibliographic records have not been extracted or verified.
- Research questions/hypotheses are working drafts.
- PBRS potential equation is not finalized.
- Environment, dependencies, hyperparameters, HPO budget, seeds, and training budget are not frozen.
- No experiment is claimed to have been run or verified by this entry.

### Next action
Inspect the actual repository and existing six source documents; preserve historical work; then inventory/hash PDFs and create a verified paper bibliography.

**Researcher approval:** Workflow direction discussed and accepted in principle; individual open methodological decisions remain subject to approval.
