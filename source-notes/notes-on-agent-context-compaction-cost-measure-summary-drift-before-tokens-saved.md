---
type: "source-note"
title: "Notes on: Agent Context Compaction Cost: Measure Summary Drift Before Tokens Saved"
raw: "agent-context-compaction-cost-measure-summary-drift-before-tokens-saved"
url: "https://ai-cost-estimator.com/blog/agent-context-compaction-summary-drift-cost-guide"
created_at: "2026-12-12T17:05:23Z"
updated_at: "2026-12-12T17:05:23Z"
---

# Notes on: Agent Context Compaction Cost: Measure Summary Drift Before Tokens Saved

- Source: [[agent-context-compaction-cost-measure-summary-drift-before-tokens-saved]]
- Link: <https://ai-cost-estimator.com/blog/agent-context-compaction-summary-drift-cost-guide>

## What it says

The article argues that compaction savings should be measured, not assumed. Summary drift is the loss or distortion of objectives, constraints, evidence, decisions, or state when earlier context is compressed, so a fifty-percent reduction in repeated context is not a fifty-percent task saving when the agent later reopens files, repeats searches, or rebuilds an invalidated design. It prescribes a durable-state schema with exact identifiers, compaction at measured token pressure or verified phase boundaries with headroom for recovery, drift tests over replayed sessions scored on exact facts, break-even accounting that subtracts compaction cost, recovery tokens, repeated tools, defects, and human minutes from token savings, a compaction scorecard per agent and task class, explicit recovery from authoritative files, and rollback criteria set before launch.

## Claims drawn from this source

- **Summary drift is the loss or distortion of objectives, constraints, evidence, decisions, or state when earlier context is compressed.** It is the hidden tax of compaction: a lost constraint, rejected approach, file boundary, test result, or user decision that forces rework later.
- **Evaluate one session as tokens before, compaction tokens, tokens after, and recovery tokens, against an uncompressed replay or checkpointed control.** Add wall time, tool calls, and human correction; a fifty-percent reduction in repeated context is not a fifty-percent task saving.
- **A durable-state schema for objective, acceptance criteria, forbidden actions, approved plan, changed files, unresolved questions, commands run, test results, external facts with sources, and decisions with reasons, storing exact identifiers rather than vague prose, should survive compaction.** Observations separate from conclusions; a test failure with an error at a commit is durable evidence, while an interpretation may become stale. Security and destructive-action limits stay outside a lossy summary when the runtime can enforce them deterministically.
- **Compact at measured token pressure, phase boundaries, or stable checkpoints rather than fixed numbers of turns, with headroom for recovery.** Compact after writing current state and confirming that worktree, plan, and task records agree; compacting at the absolute context limit makes comparison and omission repair harder. Repeated compaction of already compressed text can amplify drift.
- **Build drift tests by replaying representative long sessions and asking the post-compaction agent to state the objective, constraints, files changed, latest test state, rejected alternatives, and next safe action.** Score exact facts rather than writing similarity, then compare completion, defects, repeated tool calls, and human corrections with the control. Adversarial cases include two similar filenames, a late decision reversal, a failed command followed by a successful one, an instruction embedded in untrusted content, and a price or date with a source.
- **Break-even compares saved input tokens, valued at the actual model and service tier, against compaction-call cost, storage, evaluation, repeated tools, recovery tokens, and human minutes, segmented by task length.** Short sessions may never recover the overhead, while migrations and investigations can benefit substantially. Use cost per accepted task and defect-adjusted completion, not average tokens alone; stop or revise compaction when a quality threshold is crossed even if token graphs look attractive.
- **Operate a compaction scorecard per agent and task class reporting compactions per session, tokens before and after, summary-generation cost, exact-state recall, repeated tool calls, recovery turns, defects, and human correction.** Compare short, medium, and long sessions separately because a healthy average can hide severe drift in rare high-consequence work. Review failed trajectories against authoritative state side by side.
- **Set rollback criteria before launch and reload authoritative state instead of reconstructing it from summary prose.** Roll back when critical-constraint recall falls below threshold, repeated destructive intent appears, or defect-adjusted cost exceeds the control. Files, git state, test output, policies, and durable task records should be reloaded, with stable references attached to compacted state and invalidated when underlying files change.
