---
type: "evergreen"
title: "Compact when the cache is about to die, never while it is hot"
created_at: "2026-12-15T03:14:27Z"
updated_at: "2026-12-23T10:06:30Z"
inputs: ["notes-on-prompt-caching-how-viktor-runs-threads-80-cheaper", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger", "notes-on-prompt-caching-how-viktor-runs-threads-80-cheaper-b5ad89"]
provenance_urls: ["https://viktor.com/blog/how-we-built-viktor-around-prompt-caching", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://viktor.com/research/how-we-built-viktor-around-prompt-caching"]
refutation_status: "untested"
answers_questions: ["How does KV-cache invalidation change the cost model of model-driven compaction versus harness-driven compaction?", "What does the cache-breakpoint mechanism cost and does it hold when the system prompt is itself long and compacted many times?"]
---

# Compact when the cache is about to die, never while it is hot

Agent synthesis

Compaction timing follows the cache lifecycle: never rewrite a prefix while the thread is hot, and fold it in during the minutes before the cache dies. In [[notes-on-prompt-caching-how-viktor-runs-threads-80-cheaper|the Viktor source]], a compaction that replaces older turns rewrites the prompt prefix near the beginning and kills the thread's cache, forcing the next call to re-prefill everything at the 1.25x write premium. An active thread therefore compacts only once it passes roughly 50,000 tokens on top of the stable prefix, while a quiet thread drops to about 16,000 and compacts at minute 3 of idleness, inside the 5-minute Anthropic TTL that closes at minute 5.

The architecture upstream of the timing rule keeps the prefix byte-stable: 9,800+ tools exposed as SDK functions in the sandbox instead of tool schemas in the prompt, every thread run as an append-only log with no timestamps injected into the system prompt, and breakpoints on the system prompt, the tool block, and the last two user messages. Summarization rides the thread's own cache rather than a fresh call: the compaction request is the live thread, byte-for-byte, with one user message appended and the same tool definitions sent with tool_choice=none, at about $0.03 instead of $0.30 for 60,000 tokens. A budget model's worse summary costs the same as the frontier model's better one in this pattern, and the example thread drops from $11.35 to $2.07 on Claude Opus 4.8, an 81.8% reduction. The two timing rules keep the cache alive where it earns its keep and use the last warm minutes of a dying thread, with the newest ~13,000 tokens always surviving verbatim so a cold thread restarts at roughly 25,000 tokens instead of 60,000.

In [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|the sampled note]], the trigger is measured per model: tau, the share of budget in use at the first call, and the compression factor Tin(rk)/Tin(rk+1), each differing across models (GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x median compression). The per-model trigger answers when; the cache lifecycle answers what the trigger costs. The combined rule is an operating rule, not a constant: measure tau and compression per model, then ask the cache-lifecycle question before the trigger fires, compact late on a hot thread, compact early against the TTL on an idle one, and keep the verbatim tail.

## Where it comes from

- [[notes-on-prompt-caching-how-viktor-runs-threads-80-cheaper|Prompt caching: how Viktor runs threads 80% cheaper]]
- [[notes-on-prompt-caching-how-viktor-runs-threads-80-cheaper-b5ad89|Prompt caching: how Viktor runs threads 80% cheaper]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]
