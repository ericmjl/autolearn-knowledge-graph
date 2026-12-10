---
type: "evergreen"
title: "Semantic compaction boundaries move the trigger from the counter into the work"
created_at: "2026-12-10T11:10:07Z"
updated_at: "2026-12-10T11:10:07Z"
inputs: ["notes-on-context-compaction-is-a-decision-not-a-threshold", "compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers"]
provenance_urls: ["https://blakecrosley.com/blog/agent-context-compaction", "https://shreyansh26.github.io/post/2026-06-01_kv-cache-compaction-compression/", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you set the proactive compaction trigger per model at the harness layer, and does the serving-layer build cost amortize at the same point?"]
---

# Semantic compaction boundaries move the trigger from the counter into the work

Agent synthesis

The right compaction trigger is a judgment about work boundaries, not a count of tokens. A scaffold that compacts when accumulated tokens cross a threshold fires the same way at a finished sub-task and mid-derivation, and the mid-derivation case is the ruinous one: the summary discards partial results the model paid to compute, and the agent re-derives them later. According to [[notes-on-context-compaction-is-a-decision-not-a-threshold|the new source]], the fix is two inference-time pieces, neither of which works alone: a compaction tool the agent invokes, and a fire/suppress rubric that tells it when to compact (a sub-task resolved, the trajectory converging) and when to hold (mid-derivation, or stuck). The point holds even for open-weight models, which invoke the tool unevenly; the rubric is the load-bearing half.

The costs of the mistimed trigger are measurable. Across the six benchmarks and seven models in [[notes-on-context-compaction-is-a-decision-not-a-threshold|the new source]], the decision-based version beat the no-summarization baseline by up to 18.1 points on math and 5 to 9 points on agentic search at 30 to 70 percent lower cost per question, and matched or exceeded fixed-interval summarization on quality while spending far fewer tokens. Models summarize well and judge timing poorly, so the design effort belongs on the timing rubric, not the summarizer. Re-derivation is the observable symptom: when an agent comes back from a compaction and redoes work it had already done, the trigger fired in the wrong place.

The serving side answers a different question. [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|The sampled compaction note]] separates the layers, with the serving layer keeping a stable prefix cheap enough to reuse and the harness settling when to compact; the serving-side build cost amortizes only when a stable corpus sees many follow-up queries after the build, not at the trigger point itself. Set the harness trigger on semantic boundaries, treat re-derivation as a trigger bug, and measure the serving build cost as its own economy.

## Where it comes from

- [[notes-on-context-compaction-is-a-decision-not-a-threshold|Context Compaction Is a Decision, Not a Threshold]]

## What this builds on

- [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|Compaction keeps stable state cached at both the serving and harness layers]]
