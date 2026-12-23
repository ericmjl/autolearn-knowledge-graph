---
type: "source-note"
title: "Notes on: Context Window Economics and Budgeting | EngineersOfAI - Technical Education for AI Engineers"
raw: "context-window-economics-and-budgeting-engineersofai-technical-education-for-ai-engineers"
url: "https://engineersofai.com/docs/agentic-ai/context-engineering/context-window-economics-and-budgeting"
created_at: "2026-12-23T15:03:25Z"
updated_at: "2026-12-23T15:03:25Z"
---

# Notes on: Context Window Economics and Budgeting | EngineersOfAI - Technical Education for AI Engineers

- Source: [[context-window-economics-and-budgeting-engineersofai-technical-education-for-ai-engineers]]
- Link: <https://engineersofai.com/docs/agentic-ai/context-engineering/context-window-economics-and-budgeting>

## What it says

The EngineersOfAI lesson treats the context window as a finite, priced resource that needs explicit per-category allocation, not as an unbounded container. Caching, budgeting, compaction and subagent tracking are separate disciplines that compound. The multi-agent case is the sharp edge: each subagent has its own context window, cache lineage and cost profile, none of which shows up in the coordinator's usage field, so a coordinator-only spend view systematically undercounts session cost.

## Claims drawn from this source

- **Subagent spend never appears in the coordinator's usage field.** A coordinator's own usage field only reflects tokens it directly sent and received; subagent API calls, context windows and cache lineage are invisible to it, and a dashboard summing only the coordinator's usage understates true cost potentially by several multiples.
- **Per-thread budget tracking is the structural fix.** Every thread that makes its own API calls, coordinator and every subagent, needs its own budget tracker instance, rolled up into one session total; watching one thread's number as representative of the whole mis-measures the session.
- **Only condensed findings should cross the subagent boundary.** A subagent that ran 15 tool calls and accumulated 40,000 tokens of working context should return a few hundred to a few thousand tokens of synthesized findings, not its raw transcript; otherwise the coordinator balloons with content it could have avoided seeing.
- **Cache lineage does not transfer across model switches.** If a coordinator delegates to a subagent on a cheaper model, the subagent's cache is entirely separate from the coordinator's; the subagent's first call on a given prefix pays the full write cost as if it were a brand-new session.
- **Silent cache misses cost real money with no error.** A single byte of difference in the cached prefix disables caching with no error telling you; every turn then pays full price on the stable prefix (for a 22,000-token prefix over 45 turns, roughly 990,000 versus 124,300 cost-equivalent tokens, an 87% reduction when caching works).
- **Cache_read_input_tokens of zero is the bug signal.** If cache_read_input_tokens is consistently zero on requests that should share a prefix, something is silently breaking the cache upstream of the breakpoint and the agent is paying full price; a dynamic field near the top of the system prompt ahead of the breakpoint is the classic offender.
- **A single breakpoint walking backward at most 20 blocks can silently miss.** Agentic loops with many tool_use/tool_result pairs per turn can blow past 20 blocks in a single turn, so the next request's breakpoint silently fails to find the previous cache; a breakpoint roughly every 15 blocks keeps the cache warm.
- **Fan-out requests cannot read a cache that is not written yet.** Concurrent requests sharing an identical prefix all pay full price because none can read what the others are still writing; for fan-out patterns, fire one request first, wait for the first streamed token, then fire the rest.
- **Budget tracking must survive compaction.** The compaction block itself consumes tokens; treating the budget tracker as starting fresh after compaction silently mis-measures remaining room.
