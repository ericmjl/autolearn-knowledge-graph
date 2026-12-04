---
type: "evergreen"
title: "Budget contracts turn sufficiency gates into a termination condition"
created_at: "2026-12-04T06:01:49Z"
updated_at: "2026-12-04T06:01:49Z"
inputs: ["notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon", "sufficiency-gates-bound-multi-hop-retrieval-loops"]
provenance_urls: ["https://hackernoon.com/agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever", "https://dev.to/shakti_mishra_308e9f36b5d/standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision-2e1d", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do sufficiency gates interact with token budgets in agentic retrieval loops?"]
links: [{"to": "sufficiency-gates-bound-multi-hop-retrieval-loops", "rel": "extends", "why": "Note A builds on Note B's control-flow gate by adding a runtime-owned budget contract, multi-dimensional limits, delegation, and evidence-ledger stopping rules."}]
created: "2026-12-04T06:01:49Z"
date: "2026-12-04"
---
Agent synthesis

Sufficiency gates become reliable only when the loop has a budget contract the runtime owns, not just a boolean stop signal. The mechanism is a division of labor: the model prioritizes the next evidence gap, while the runtime enforces independent limits on queries, branches, sources, documents, evidence tokens, model calls, wall-clock time, and estimated cost. The new source note shows that find enough information is not a termination condition, and the sampled sufficiency-gate note adds the control-flow side: a planner checks whether the context already in hand is enough before any hop, with MAX_HOPS and a token budget naming a worst case. Together they split the two-stage gate from generation into retrieval: the budget is the outer bound, the gate is the inner check. A multi-dimensional budget is necessary because one broad query can return 100 documents while ten tiny queries stay cheap, so a single counter cannot capture the cost. The delegation rule matters too. Child branches receive a slice of the parent budget and cannot reset it, and a retry spends from the same deadline, which is why a retry is not a free way to recover from a failed search. The evidence ledger gives the gate its data: decompose the question into claims, track which ones are supported, contradicted, or gap-filled, and stop only on explicit reasons such as SUFFICIENT, BUDGET_EXHAUSTED, DEADLINE_EXCEEDED, SOURCE_UNAVAILABLE, PERMISSION_BLOCKED, CONTRADICTION_UNRESOLVED, NO_AUTHORITY_FOUND, or USER_CLARIFICATION_REQUIRED. Only SUFFICIENT means the contract passed; the rest can still produce an honest partial answer that names what remains unresolved. Redundant evidence is the hidden cost of the loop: ten pages repeating one press release do not count as ten independent sources, so the gate rewards marginal coverage, a new claim, a resolved contradiction, better authority, or more freshness. The route is also question-shaped: exact ID or clause goes to lexical metadata, semantic fact routes to vector RAG, entity neighborhood to local graph, corpus theme to global graph, real-time state to a direct tool, and ambiguous multi-part questions to a bounded agentic plan with the human as reviewer. The cost of this discipline is real, and an over-sized context is one way to burn the budget before it earns its tokens (see: the focused-vs-full gap is the metric that tells you which tokens carry signal). Answer the design question by scoping the task class first: a support FAQ gets one retrieval and 300 milliseconds, a legal-research draft gets several sources and minutes with human review, and a live account question deserves a direct tool rather than a harder search. Treat the budget as a product contract, not a safety knob, and measure cost per supported claim rather than documents retrieved.

## Where it comes from

- [[notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever | HackerNoon]]

## What this builds on

- [[sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]]

## How it relates

- Extends [[sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]]: Note A builds on Note B's control-flow gate by adding a runtime-owned budget contract, multi-dimensional limits, delegation, and evidence-ledger stopping rules.

## Entities mentioned

- [[Entities/Concept/budget-contract|Budget contract]] (Concept)
- [[Entities/Concept/deadline|Deadline]] (Concept)
- [[Entities/Concept/evidence-ledger|Evidence ledger]] (Concept)
- [[Entities/Concept/marginal-coverage|Marginal coverage]] (Concept)
- [[Entities/Concept/max_hops|MAX_HOPS]] (Concept)
- [[Entities/Concept/redundant-evidence|Redundant evidence]] (Concept)
- [[Entities/Concept/retry|Retry]] (Concept)
- [[Entities/Concept/sufficiency-gates|Sufficiency gates]] (Concept)
- [[Entities/Method/bounded-agentic-plan|Bounded agentic plan]] (Method)
- [[Entities/Method/vector-rag|Vector RAG]] (Method)
- [[Entities/Paper/agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever|Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever]] (Paper)
