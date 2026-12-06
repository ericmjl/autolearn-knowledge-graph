---
type: "evergreen"
title: "Sufficiency gates bound multi-hop retrieval loops"
created_at: "2026-12-03T07:02:44Z"
updated_at: "2026-12-03T07:02:44Z"
inputs: ["notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision", "sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating"]
provenance_urls: ["https://dev.to/shakti_mishra_308e9f36b5d/standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision-2e1d", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do sufficiency gates handle multi-hop questions where the answer requires evidence scattered across passages?"]
links: [{"to": "sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating", "rel": "extends", "why": "A builds on B by moving the sufficiency gate from generation-time decisions to a retrieval-loop control-flow decision."}]
created: "2026-12-03T07:02:44Z"
date: "2026-12-03"
---
Agent synthesis

Sufficiency gates bound multi-hop retrieval loops by turning the gate into the loop's termination condition. The new evidence moves the gate from a generation-time decision to a control-flow decision: before any hop, the planner asks whether the context already in hand is enough to answer, and when next_gap returns nothing the loop stops. Standard RAG cannot do this, because its one context window never gets a chance to re-check itself; a multi-hop question gets three topically adjacent chunks and the model answers anyway.

The mechanism is a loop with a nameable worst case. Agentic RAG decomposes the question with ReAct-style next-gap checks, fans out across SQL warehouses, search indexes, and time-series tools in their native language, and carries retrieval state in short- and long-term memory so hop three does not re-fetch hop one. The gate bounds it: MAX_HOPS and a token budget give a worst case you can name, and an unbounded loop against a live SQL tool is a denial-of-service vector aimed at the warehouse. The trace emitted on every request makes the loop debuggable, because agentic RAG's answers are harder to reproduce than standard RAG's.

This extends the sufficiency-gate evergreen rather than duplicating it. That note covers the generation side: whether to answer, retrieve, or abstain, and the false-pass regime in multi-hop where no single passage contains the full answer. The new evidence covers the retrieval side: whether to stop, retry, or re-plan before generation begins. Together they form a two-stage gate, one in the loop and one at the last step. The cost is worth it on the questions that decompose, and the wrong route on lookup traffic is the real trap: a cheap classifier should route most traffic to standard single-hop RAG, with the agentic loop reserved for questions that decompose. Track hops per query, tool selection precision, redundant retrieval rate, and how often the gate fires; answer quality alone is not a proxy for health in a loop.

## Where it comes from

- [[notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]]

## What this builds on

- [[sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]]

## How it relates

- Extends [[sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]]: A builds on B by moving the sufficiency gate from generation-time decisions to a retrieval-loop control-flow decision.

## Referenced by

- Extended by [[budget-contracts-turn-sufficiency-gates-into-a-termination-condition|Budget contracts turn sufficiency gates into a termination condition]]: Note A builds on Note B's control-flow gate by adding a runtime-owned budget contract, multi-dimensional limits, delegation, and evidence-ledger stopping rules.

## Entities mentioned

- [[Entities/Concept/agentic-rag|Agentic RAG]] (Concept)
- [[Entities/Concept/false-pass-regime|false-pass regime]] (Concept)
- [[Entities/Concept/max_hops|MAX_HOPS]] (Concept)
- [[Entities/Concept/multi-hop-retrieval-loops|Multi-hop retrieval loops]] (Concept)
- [[Entities/Concept/short--and-long-term-memory|short- and long-term memory]] (Concept)
- [[Entities/Concept/sufficiency-gates|Sufficiency gates]] (Concept)
- [[Entities/Concept/two-stage-gate|two-stage gate]] (Concept)
- [[Entities/Method/cheap-classifier|cheap classifier]] (Method)
- [[Entities/Method/standard-rag|Standard RAG]] (Method)
- [[Entities/Tool/sql-warehouses|SQL warehouses]] (Tool)
- [[Entities/Metric/hops-per-query|hops per query]] (Metric)
