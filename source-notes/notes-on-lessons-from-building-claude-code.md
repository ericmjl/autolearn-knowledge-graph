---
type: "source-note"
title: "Notes on: Lessons from Building Claude Code"
raw: "lessons-from-building-claude-code"
url: "https://madkangyu.github.io/prompt-caching-slides/"
created_at: "2026-12-17T19:02:48Z"
updated_at: "2026-12-17T19:02:48Z"
---

# Notes on: Lessons from Building Claude Code

- Source: [[lessons-from-building-claude-code]]
- Link: <https://madkangyu.github.io/prompt-caching-slides/>

## What it says

Thariq Shafi's slides for the Claude Code Team lay out the mechanics of prompt caching: static content leads the prefix and dynamic content trails it, updates to the system prompt or toolset invalidate the cache, and several patterns (system messages in the next turn, plan-mode as callable tools, defer_loading, compaction appended as the final message) keep the prefix intact and cheap. The economics are stark: a 50-turn session drops from about $30 to about $3.60 when cached, and the Manus founder Peak Ji calls the KV-cache hit rate the single most important metric for a production-stage AI agent.

## Claims drawn from this source

- **Static content leads the prefix, dynamic content trails it.** The slides put static content first (system prompt, tools, project configuration) so the shared prefix is maximized and the variable conversation sits at the end.
- **Updating the system prompt invalidates the whole cache prefix.** Sending time or file changes in the system prompt invalidates the entire cache prefix; sending the same information as a system message in the next conversation turn leaves the prefix intact.
- **Toolset swaps break the cache; plan mode as a callable tool does not.** Swapping to a read-only toolset breaks the cache; EnterPlanMode and ExitPlanMode are implemented as callable tools, so tool definitions never change.
- **Deferring tool schemas keeps the prefix stable.** A defer_loading: true flag keeps tools out of the prefix until they are needed.
- **Compaction as a final user message preserves the prefix.** A different system prompt with no tools pays full price for the entire history; the same prefix (prompt, tools, history) with compaction appended as the final message manages cost.
- **Cached economics measured: 50-turn session drops from $30 to $3.60.** Claude Sonnet: $0.60 per turn times 50 turns equals $30.00, versus $0.06 per turn times 50 turns equaling $3.60.
- **KV-cache hit rate is the single most important metric.** Peak Ji, Manus founder: the KV-cache hit rate is the single most important metric for a production-stage AI agent.
