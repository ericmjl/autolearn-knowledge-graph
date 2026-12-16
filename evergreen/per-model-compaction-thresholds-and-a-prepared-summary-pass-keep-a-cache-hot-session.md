---
type: "evergreen"
title: "Per-model compaction thresholds and a prepared summary pass keep a cache-hot session inside its window"
created_at: "2026-12-16T02:08:54Z"
updated_at: "2026-12-16T02:08:54Z"
inputs: ["notes-on-context-compression-and-caching", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger", "compact-when-the-cache-is-about-to-die-never-while-it-is-hot"]
provenance_urls: ["https://hermes-agent.nousresearch.com/docs/developer-guide/context-compression-and-caching", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://viktor.com/blog/how-we-built-viktor-around-prompt-caching"]
refutation_status: "untested"
answers_questions: ["How do teams measure tau and compression factor per model, and what does a per-model compaction trigger look like in practice?"]
---

# Per-model compaction thresholds and a prepared summary pass keep a cache-hot session inside its window

Agent synthesis

Per-model compaction thresholds and a prepared summary pass keep a cache-hot session inside its window. In [[notes-on-context-compression-and-caching|the Hermes source]], the trigger is a configurable fraction of the main model's context window, not a global constant: compression.model_thresholds maps substring-matched model names to thresholds, the longest key wins, provider-scoped keys restrict an override to one route, and windows under 512K are floored at 0.75. On the Codex OAuth route the gpt-5.4/5.5/5.6 and GPT-6 Astra families are hard-capped at 272K, so the default 50% trigger auto-raises to 85% (about 231K) and the model keeps its real window.

The threshold is derived from the main model, never the auxiliary summary model: threshold_tokens equals the threshold times the main window (262,144 times 0.50 gives 131,072). When the last provider-reported prompt count sits within 12% of the trigger, a background prepared pass builds the summary on a copy of the compressor and the window, leaving the live transcript, the system prompt, and the prompt cache untouched until the trigger fires. The compaction then splices the prepared summary when it still covers the same messages.

[[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|The per-model measurement note]] adds the measurement layer: tau, the budget share in use at the first call, and the compression factor c = Tin(rk)/Tin(rk+1), with GPT at 3.7x, Kimi at 2.1x, DeepSeek at 1.8x, and Opus at 1.5x median compression. Same logic, different layer: tau and c say how a model behaves, and the Hermes trigger plus the prepared pass say how the harness enforces that behavior. That is complementary to [[compact-when-the-cache-is-about-to-die-never-while-it-is-hot|the cache-lifecycle note]], which compacts when the cache is about to die rather than while it is hot: the prepared pass is the mechanism that makes that timing cheap, since the summary is built before the live cache is invalidated.

Measure tau and compression per model, set the trigger per model name with the floor and the autoraise, run the prepared pass inside the 12% window, and keep the summary-first-then-archive discipline.

## Where it comes from

- [[notes-on-context-compression-and-caching|Context Compression and Caching]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]
- [[compact-when-the-cache-is-about-to-die-never-while-it-is-hot|Compact when the cache is about to die, never while it is hot]]
