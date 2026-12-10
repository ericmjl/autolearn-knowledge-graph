---
type: "source-note"
title: "Notes on: Context Compaction Is a Decision, Not a Threshold"
raw: "context-compaction-is-a-decision-not-a-threshold"
url: "https://blakecrosley.com/blog/agent-context-compaction"
created_at: "2026-12-10T11:03:12Z"
updated_at: "2026-12-10T11:03:12Z"
---

# Notes on: Context Compaction Is a Decision, Not a Threshold

- Source: [[context-compaction-is-a-decision-not-a-threshold]]
- Link: <https://blakecrosley.com/blog/agent-context-compaction>

## What it says

This source argues that context compaction should be a judgment call, not a counter. Production scaffolds compact when accumulated tokens cross a threshold, but a token counter cannot tell the difference between a clean sub-task boundary and a mid-derivation moment; firing mid-derivation throws away partial results the model paid to compute, and the agent re-derives them later. The June 2026 Self-Compacting Language Model Agents paper moves the compaction decision into the model with two inference-time pieces: a compaction tool the model can invoke, and a rubric that says when to fire (a sub-task resolved, the trajectory converging) and when to suppress (mid-derivation, stuck). Neither half works alone. The authors report six benchmarks and seven models where the decision-based version beat the no-summarization baseline by up to 18.1 points on math and 5 to 9 on agentic search at 30 to 70 percent lower cost per question, and matched or exceeded fixed-interval summarization at a fraction of the token cost. The fix generalizes: frontier models summarize well but judge timing poorly, and the operator's job is to shape trajectory boundaries so safe compaction moments line up, and to treat re-derivation after a compaction as a bug in the trigger.

## Claims drawn from this source

- **Token-threshold compaction fires without regard to where the agent is in its work.** Scaffolds compact when tokens cross a threshold, which cannot tell a clean sub-task boundary from a three-step-into-a-five-step derivation; both look identical to a counter.
- **Firing mid-derivation is the most expensive moment to forget.** The summary discards partial results the model paid to compute, which it then re-derives; the cost is systematic, not occasionally mistimed.
- **SelfCompact pairs a compaction tool with a fire/suppress rubric, and neither half works alone.** Open-weight models use the tool unevenly and skip it entirely; the rubric alone is instructions with no mechanism to act on, so the two compose into adaptive compaction without fine-tuning.
- **Models know how to summarize but judge timing poorly unprompted.** Knowing how to compress a trajectory is a generation skill frontier models handle well; knowing when compressing is safe is a self-monitoring skill they are bad at unprompted.
- **Judgment-based compaction cuts cost per question 30 to 70 percent with equal or better quality.** Across six benchmarks and seven models, SelfCompact beat the no-summarization baseline by up to 18.1 points on math and 5 to 9 points on agentic search, at 30 to 70 percent lower cost per question, and matched or exceeded fixed-interval summarization.
- **The operator should shape trajectory boundaries and treat re-derivation as a trigger bug.** Give the agent natural stopping points (finish a file, close a sub-task, reach a checkpoint) so safe moments and compaction moments line up, and treat an agent redo-ing work after a compaction as a mistimed trigger, not a quirk of the model.
