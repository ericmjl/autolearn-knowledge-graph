---
type: "evergreen"
title: "KV-cache hit rate is the alertable signal that prefix discipline is holding"
created_at: "2026-12-17T19:14:54Z"
updated_at: "2026-12-17T19:14:54Z"
inputs: ["notes-on-lessons-from-building-claude-code", "frozen-tool-definitions-in-the-prefix-turn-caching-into-a-production-discipline"]
provenance_urls: ["https://madkangyu.github.io/prompt-caching-slides/", "https://www.implicator.ai/anthropic-says-cache-misses-are-production-incidents-reveals-caching-shaped-claude-code/", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339", "https://developers.openai.com/api/docs/guides/tools-tool-search"]
refutation_status: "untested"
answers_questions: ["How do production teams monitor and alert on prompt-cache hit-rate drops in agent prefixes?"]
---

# KV-cache hit rate is the alertable signal that prefix discipline is holding

Agent synthesis

KV-cache hit rate is the alertable signal that prefix discipline is holding: one number, watched live, that turns the frozen-prefix contract into an incident. Everything else in the cache-keeping playbook only matters insofar as it holds that rate up.

According to [[notes-on-lessons-from-building-claude-code|the Claude Code source]], the prefix discipline runs on concrete mechanisms: static content leads (system prompt, tools, project configuration), system-prompt updates ride as a message in the next turn instead of in the prompt, plan mode works as callable tools rather than a toolset swap, schemas defer behind defer_loading, and compaction appends as the final user message. Each one keeps the shared prefix intact and billed at the cached rate, and the economics are stark: $30.00 over 50 turns becomes $3.60, while a 50-turn session pays full price when the prefix breaks. Peak Ji calls the KV-cache hit rate the single most important metric for a production-stage AI agent.

According to [[frozen-tool-definitions-in-the-prefix-turn-caching-into-a-production-discipline|the frozen-prefix evergreen]], the loaded tool set cannot move mid-conversation and a drop in cache hit rate is treated as a severity-rated production incident. The mechanisms in [[notes-on-lessons-from-building-claude-code|the Claude Code source]] add the wiring: the prefix-preserving patterns keep the rate high, and the rate itself is what a team pages on.

Watch hit rate as the single live metric, page on degradation, and treat every prefix-preserving pattern as a way of holding that number up, not as a token-saving trick.

## Where it comes from

- [[notes-on-lessons-from-building-claude-code|Lessons from Building Claude Code]]

## What this builds on

- [[frozen-tool-definitions-in-the-prefix-turn-caching-into-a-production-discipline|Frozen tool definitions in the prefix turn caching into a production discipline]]
