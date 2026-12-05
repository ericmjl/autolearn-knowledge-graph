---
type: "source-note"
title: "Notes on: Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever | HackerNoon"
raw: "agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon"
url: "https://hackernoon.com/agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever"
created_at: "2026-12-04T06:01:21Z"
updated_at: "2026-12-04T06:01:21Z"
created: "2026-12-04T06:01:21Z"
date: "2026-12-04"
---
- Archived full text: [[agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Full archived text, with credits]]
- Link: <https://hackernoon.com/agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever>

## What it says

According to the article, agentic RAG turns retrieval into an adaptive search policy, and production systems need a budget and a stop contract instead of letting the loop run until the model feels done. The runtime, not the model, owns the budget, tool access, and termination, while the model only prioritizes the next evidence gap.

## Claims drawn from this source

- **Agentic RAG is a search policy, not a pipeline.** The system chooses whether retrieval is needed, which source to query, query decomposition, filters, follow-up questions, source expansion, and another retrieval round. These are search policies that need an objective, constraints, state, and termination.
- **Budgets must be multi-dimensional.** Independent limits for queries, parallel branches, sources, documents, evidence tokens, model calls, wall-clock time, and estimated cost, because a broad query can return 100 documents in one call while ten tiny queries may be cheap.
- **Child branches inherit a slice of the parent budget.** Delegation cannot reset the budget and a retry spends from the same deadline; every child branch receives a slice of the parent budget.
- **Sufficiency is task-specific and must be defined over claims.** The question decomposes into claims (e.g. current stable protocol version, authorization requirements) tracked in an evidence ledger with status, sources, authority, and contradictions, with sufficiency requiring every must-answer claim to have evidence meeting an authority threshold.
- **Stop reasons must be explicit.** A run terminates with SUFFICIENT, BUDGET_EXHAUSTED, DEADLINE_EXCEEDED, SOURCE_UNAVAILABLE, PERMISSION_BLOCKED, CONTRADICTION_UNRESOLVED, NO_AUTHORITY_FOUND, or USER_CLARIFICATION_REQUIRED; only SUFFICIENT means the evidence contract passed.
- **Redundant evidence must be penalized.** Track source lineage and independence, and reward only marginal coverage: a retrieval that supports a new claim, resolves a contradiction, improves authority, or increases freshness. If not, stop spending.
- **Route retrieval by question shape.** Exact ID or clause routes to metadata/lexical search, semantic factual questions to vector RAG, entity neighborhoods to local graph search, corpus-wide themes to global graph search, and real-time user state to a direct API/tool. The agent may propose a route; the runtime applies budget and policy.
- **The runtime owns the loop.** A bounded loop runs while budget remains: identify the highest-value evidence gap, choose one allowed retrieval action, execute within the remaining deadline, validate and add evidence, update claim coverage and contradictions, and stop with SUFFICIENT or an explicit incomplete reason.

## Entities mentioned

- [[Entities/Concept/adaptive-search-policy|adaptive search policy]] (Concept)
- [[Entities/Concept/agentic-rag|Agentic RAG]] (Concept)
- [[Entities/Concept/budget|budget]] (Concept)
- [[Entities/Concept/child-branches|child branches]] (Concept)
- [[Entities/Concept/claim-coverage|claim coverage]] (Concept)
- [[Entities/Concept/evidence-gap|evidence gap]] (Concept)
- [[Entities/Concept/evidence-ledger|Evidence ledger]] (Concept)
- [[Entities/Concept/parent-budget|parent budget]] (Concept)
- [[Entities/Concept/redundant-evidence|Redundant evidence]] (Concept)
- [[Entities/Concept/retrieval-loop|Retrieval loop]] (Concept)
- [[Entities/Concept/search-budget|Search budget]] (Concept)
- [[Entities/Concept/search-policy|search policy]] (Concept)
- [[Entities/Concept/stop-contract|stop contract]] (Concept)
- [[Entities/Concept/stop-reasons|stop reasons]] (Concept)
- [[Entities/Concept/sufficiency|sufficiency]] (Concept)
- [[Entities/Concept/sufficient|SUFFICIENT]] (Concept)
- [[Entities/Method/bounded-loop|bounded loop]] (Method)
- [[Entities/Method/direct-api-tool|direct API/tool]] (Method)
- [[Entities/Method/metadata-lexical-search|metadata/lexical search]] (Method)
- [[Entities/Method/vector-rag|Vector RAG]] (Method)
- [[Entities/Tool/model|model]] (Tool)
- [[Entities/Tool/runtime|runtime]] (Tool)
- [[Entities/Organization/hackernoon|HackerNoon]] (Organization)
