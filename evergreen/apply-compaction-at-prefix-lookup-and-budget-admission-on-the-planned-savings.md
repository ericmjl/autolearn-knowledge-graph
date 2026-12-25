---
type: "evergreen"
title: "Apply compaction at prefix lookup and budget admission on the planned savings"
created_at: "2026-12-25T17:13:23Z"
updated_at: "2026-12-25T17:13:23Z"
inputs: ["notes-on-carta-coordinating-session-admission-context-compaction-and-cache-eviction-for-memory", "compaction-pays-twice-inference-plus-cache-collapse"]
provenance_urls: ["https://arxiv.org/html/2612.14381", "https://codex.danielvaughan.com/2026/08/07/agentic-coding-in-the-wild-github-copilot-production-traces-codex-cli-session-strategy/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams measure post-compaction cache hit rate and gate compaction triggers on both sides of the trade?"]
---

# Apply compaction at prefix lookup and budget admission on the planned savings

Agent synthesis

With the trigger decided, the engine still owns whether the rewrite pays: a compaction that invalidates a warm cached prefix spends the inference it saves. According to [[notes-on-carta-coordinating-session-admission-context-compaction-and-cache-eviction-for-memory|the CARTA source]], the harness prices each tool result by the tokens saved across remaining requests against the re-fetch cost, builds the plan of kept spans and fixed placeholders while the session is idle, and the engine applies the plan at prefix lookup only when the cached prefix ends at or before the first masked token. The harness adopts the compacted history only when the engine reports the plan was applied.

Admission and eviction then consume the plan. Admission budgets idle sessions at their projected compacted footprint every second, charging queued and running requests at full footprint, and admits only when the estimate allows. Eviction ranks idle caches by the memory the cache releases plus the sustained savings from the compacted footprint over time, divided by the tokens needed to rebuild the cache, and evicts the highest-scoring cache. This is the engine-side half of [[compaction-pays-twice-inference-plus-cache-collapse|the compaction-pays-twice note]]: the naive token saving is unproven until the post-compaction hit rate survives the rewrite.

The gains are concrete. On the same engine, mean request throughput rises 14-32% over Concur (24% and 14% on Qwen3.5-9B at 10.9 and 15.7 GiB, 32% and 17% on Qwen3.5-27B at 20.0 and 34.0 GiB). In long-session runs, more than 9 in 10 masking, clearing, or summarization rewrites invalidate resident state, rolling masking leaves 71% of returning requests cold, and its rewrites account for 81% of prefill. Across 106 continuations from 49 SWE-bench Verified tasks, 71.7% resolve with the masking plan against 72.6% without compaction (a 0.9-point drop) while cumulative context tokens fall 36%.

Plan compaction while the session is idle, apply it only at prefix lookup when the cache allows it, and budget admission and eviction from the plan rather than from the current footprint. Gate any trigger change on the post-compaction hit rate and the re-prefill cost, not on the token delta alone.

## Where it comes from

- [[notes-on-carta-coordinating-session-admission-context-compaction-and-cache-eviction-for-memory|CARTA: Coordinating Session Admission, Context Compaction, and Cache Eviction for Memory-Constrained LLM Agent Serving]]

## What this builds on

- [[compaction-pays-twice-inference-plus-cache-collapse|Compaction pays twice: inference plus cache collapse]]
