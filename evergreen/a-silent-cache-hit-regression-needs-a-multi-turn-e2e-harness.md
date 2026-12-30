---
type: "evergreen"
title: "A silent cache-hit regression needs a multi-turn e2e harness"
created_at: "2026-12-30T04:04:36Z"
updated_at: "2026-12-30T04:04:36Z"
inputs: ["notes-on-incident-report-prompt-cache-invalidation-for-claude-code-on-bedrock-invoke-litellm", "frozen-tool-definitions-in-the-prefix-turn-caching-into-a-production-discipline"]
provenance_urls: ["https://docs.litellm.ai/blog/bedrock-invoke-prompt-caching-incident", "https://www.implicator.ai/anthropic-says-cache-misses-are-production-incidents-reveals-caching-shaped-claude-code/", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339", "https://developers.openai.com/api/docs/guides/tools-tool-search"]
refutation_status: "untested"
answers_questions: ["What does an operational production incident process look like when a cached-prefix hit rate slips, and where does it sit relative to cache economics?"]
---

# A silent cache-hit regression needs a multi-turn e2e harness

Agent synthesis

A silent cache-hit regression is a cost incident, not a correctness failure, and the honest instrument is a multi-turn e2e session, not a synthetic curl check.

In [[notes-on-incident-report-prompt-cache-invalidation-for-claude-code-on-bedrock-invoke-litellm|the LiteLLM incident source]], PR #31364 moved every role=system entry in messages into the top-level system field on Bedrock Invoke, invalidating every cache breakpoint past the tool definitions and system prompt. Warm-session cache hit rates fell from roughly 90% to 25-45% and team daily spend rose 2-3x for the same usage, while every response still returned 200s with a correct completion. The only signal was cache-read token counts, which nothing in CI or monitoring measured, and the original single-turn curl check that showed a 400 become a 200 missed the caching implication entirely.

The fix was model-aware hoisting: #32578 disables mid-conversation system hoisting on Invoke, #32831 re-enables it for models below Opus 4.8, and #32882 disables it for Sonnet 5 and Fable 5 as well, all with regression tests that fail on pre-fix code. CI now runs concurrent Claude Code-shaped sessions weekly against real Bedrock and Anthropic deployments and fails if error rate, warm-turn cache reads, cache write volume, p95 turn latency, or recorded spend drifts outside its baseline, and a bug fix now carries a higher merge bar: reproduced against the real client's traffic on the end-user application, with a complete understanding of the root cause.

That is the discipline [[frozen-tool-definitions-in-the-prefix-turn-caching-into-a-production-discipline|the frozen-prefix evergreen]] practices, treating a cache hit-rate drop as a severity-rated production incident, and it matches the live signal the [[kv-cache-hit-rate-is-the-alertable-signal-that-prefix-discipline-is-holding|KV-cache hit-rate note]] pages on (see: [[kv-cache-hit-rate-is-the-alertable-signal-that-prefix-discipline-is-holding|KV-cache hit rate is the alertable signal that prefix discipline is holding]]). The cold-start 400-to-200 check is what a team ships when the monitor does not exist yet.

Pin the harness to real deployments, give it roughly a quarter-million tokens of context, watch cache reads as the live alertable signal, and page on a silent drop.

## Where it comes from

- [[notes-on-incident-report-prompt-cache-invalidation-for-claude-code-on-bedrock-invoke-litellm|Incident Report: Prompt Cache Invalidation for Claude Code on Bedrock Invoke | LiteLLM]]

## What this builds on

- [[frozen-tool-definitions-in-the-prefix-turn-caching-into-a-production-discipline|Frozen tool definitions in the prefix turn caching into a production discipline]]
