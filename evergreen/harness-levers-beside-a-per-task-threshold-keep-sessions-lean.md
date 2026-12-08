---
type: "evergreen"
title: "Harness levers beside a per-task threshold keep sessions lean"
created_at: "2026-12-08T01:06:39Z"
updated_at: "2026-12-08T01:06:39Z"
inputs: ["notes-on-managing-context-compaction", "set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide"]
provenance_urls: ["https://docs.docker.com/ai/docker-agent/guides/compaction", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should the compaction verbatim tail length and threshold be tuned per task type, and does a fixed 30k-60k tail beat a digest across different workloads?"]
---

# Harness levers beside a per-task threshold keep sessions lean

Agent synthesis

The compaction trigger is only one knob; the harness around the compaction call decides how lean a session stays. According to [[notes-on-managing-context-compaction|the Docker source]], Docker Agent auto-compacts at 90% of the model window by default, and the compaction_threshold and compaction_model knobs shift the trigger and the summary call's cost, since that call runs when context is largest and is the most expensive call in the session.

According to [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|the per-task threshold note]], the trigger should be set by workload and the tail preserved verbatim, because the harm concentrates at the compaction discontinuity. The harness described there fills in the levers that threshold tuning does not touch: max_tool_result_tokens and max_old_tool_call_tokens cap oversized tool results and reclaim space from stale calls before compaction sees them (both disabled by default, approximated as len/4 tokens), and the context gauge and the /context header turn the trigger into a visible signal. A compaction_model with a smaller window than the primary model pushes the trigger against the smaller window, and only the /context header's "compaction cap" line says so plainly.

Cost never resets across compaction: the session total only goes up, so the running /cost figure is the honest accounting of what a summarized window actually bought. The synthesis is that threshold tuning and harness levers are complementary: per-task thresholds decide when to compact, while the harness levers decide what the compaction call costs and how much of the session arrives before the trigger fires. Pair per-task tuning with a cheaper compaction model and trimmed results, and read the gauge before trusting any token budget.

## Where it comes from

- [[notes-on-managing-context-compaction|Managing Context & Compaction]]

## What this builds on

- [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]]
