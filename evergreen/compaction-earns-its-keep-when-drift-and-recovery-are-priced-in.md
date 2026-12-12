---
type: "evergreen"
title: "Compaction earns its keep when drift and recovery are priced in"
created_at: "2026-12-12T17:14:13Z"
updated_at: "2026-12-12T17:14:13Z"
inputs: ["notes-on-agent-context-compaction-cost-measure-summary-drift-before-tokens-saved", "three-surface-instruments-detect-compaction-induced-agent-drift"]
provenance_urls: ["https://ai-cost-estimator.com/blog/agent-context-compaction-summary-drift-cost-guide", "https://github.com/agent-morrow/compression-monitor", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the compaction-induced drift spike (41.9%) hold across task types and models, and what is the practical calibration process?"]
---

# Compaction earns its keep when drift and recovery are priced in

Agent synthesis

Compaction earns its keep when drift and recovery are priced in. A fifty-percent reduction in repeated context is not a fifty-percent task saving when the agent later reopens files, repeats searches, or rebuilds an invalidated design.

According to [[notes-on-agent-context-compaction-cost-measure-summary-drift-before-tokens-saved|the compaction cost source]], the saving is real only after compaction-call cost, extra storage, evaluation, repeated tools, recovery tokens, and human minutes come off the top. The winning policy is the one that lowers cost per correct completed task while keeping important decisions intact, not the one that shrinks the context graph. That source prescribes drift tests: replay representative long sessions, ask the post-compaction agent to state the objective, constraints, files changed, latest test state, rejected alternatives, and next safe action, then score exact facts rather than writing similarity. Adversarial cases include two similar filenames, a decision reversed late, a failed command followed by a successful one, an instruction embedded in untrusted content, and a price or date with a source. Short sessions may never recover the overhead while migrations and investigations benefit substantially, so the break-even must be segmented by task length.

The three-surface instruments add the other half. According to [[three-surface-instruments-detect-compaction-induced-agent-drift|the three-instruments note]], ghost lexicon decay, behavioral footprint drift, and semantic embedding distance turn a silent boundary into a scored signal, and a clean reading excludes surface drift only. Detection answers whether the boundary fired cleanly; the scorecard answers whether it was worth firing at all. The compaction scorecard, reported per agent and task class, tracks compactions per session, tokens before and after, summary-generation cost, exact-state recall, repeated tool calls, recovery turns, defects, and human correction; a healthy average can hide severe drift in rare high-consequence work.

Set rollback criteria before launch: critical-constraint recall below the threshold, repeated destructive intent, or defect-adjusted cost above the control. Then reload authoritative files, git state, task plans, and test output when confidence drops, instead of reconstructing them from summary prose, and keep stable references attached to the compacted state that invalidate when the underlying files change. Run drift tests at real boundaries, report the scorecard per task class, and treat a token-graph win with unpriced recovery as a liability, not a saving.

## Where it comes from

- [[notes-on-agent-context-compaction-cost-measure-summary-drift-before-tokens-saved|Agent Context Compaction Cost: Measure Summary Drift Before Tokens Saved]]

## What this builds on

- [[three-surface-instruments-detect-compaction-induced-agent-drift|Three surface instruments detect compaction-induced agent drift]]
