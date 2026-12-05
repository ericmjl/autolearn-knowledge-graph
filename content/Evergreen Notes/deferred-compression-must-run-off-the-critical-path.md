---
type: "evergreen"
title: "Deferred compression must run off the critical path"
created_at: "2026-12-05T01:04:07Z"
updated_at: "2026-12-05T01:04:07Z"
inputs: ["notes-on-stateful-context-pruning-for-long-horizon-agents", "long-horizon-context-keep-raw-material-addressable-and-defer-compression"]
provenance_urls: ["https://www.knackline.com/reports/stateful-context-pruning-long-horizon-agents", "https://abnershang.com/blog/prime-intellect-rlm", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What is the practical latency and overhead cost of deferring compression in long-horizon agents, and how does it compare to upfront summaries?"]
created: "2026-12-05T01:04:07Z"
date: "2026-12-05"
---
Agent synthesis

Deferred compression still pays its latency cost unless it runs off the critical path. When the window fills with redundant history, inference time roughly doubles and the user waits on a summary that was cheaper to build earlier. The fix: a hybrid store, an append-only raw log plus a semantic summary that navigates it. The main loop truncates or checks the window deterministically while a background summarizer compresses the oldest chunk into a vector store on a timer near 70% capacity, leaving the reasoning loop unblocked and latency flat as history grows.

Sliding-window truncation keeps responses real-time but loses immediate access to old turns. Semantic summarization compresses well but erases dates, IDs, and exact error codes, so a precision question must fall back to the raw log. Shadow-mode summaries validated against raw history catch dropped constraints before the prune happens. Coding agents need code blocks and stack traces kept verbatim; support agents need policy citations kept while chit-chat is summarized. One pruning policy fits neither.

The defer-compression note already holds that the optimal context size is governed by what the next question needs. The authors of the new source quantify why deferring in place fails and specify the shield: move compression off the user's critical path, trigger at about 70% capacity, keep precision in the raw log, and set TTL on vector entries so the hot index stays lean. (see: long-horizon context: keep raw material addressable and defer compression)

Measure token growth per agent, chart where latency inflects, wire async summarization at that threshold, and run the summarizer in shadow mode before enabling it in production.

## Where it comes from

- [[notes-on-stateful-context-pruning-for-long-horizon-agents|Stateful context pruning for long-horizon agents]]

## What this builds on

- [[long-horizon-context-keep-raw-material-addressable-and-defer-compression|Long-horizon context: keep raw material addressable and defer compression]]

## Entities mentioned

- [[Entities/Concept/deferred-compression|Deferred compression]] (Concept)
- [[Entities/Concept/hybrid-store|Hybrid store]] (Concept)
- [[Entities/Concept/raw-history|Raw history]] (Concept)
- [[Entities/Concept/raw-log|Raw log]] (Concept)
- [[Entities/Concept/semantic-summary|Semantic summary]] (Concept)
- [[Entities/Method/background-summarizer|Background summarizer]] (Method)
- [[Entities/Method/semantic-summarization|Semantic summarization]] (Method)
- [[Entities/Method/shadow-mode-summaries|Shadow-mode summaries]] (Method)
- [[Entities/Method/sliding-window-truncation|Sliding-window truncation]] (Method)
- [[Entities/Tool/vector-store|Vector store]] (Tool)
