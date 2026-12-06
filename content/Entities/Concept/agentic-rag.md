---
title: "Agentic RAG"
---

Agentic RAG is a retrieval approach that defers the retrieval decision to runtime: a planner decomposes the question, retrieval fans out across heterogeneous backends, and short- and long-term memory carry state across turns, bounded by a budget and stop contract.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Notes on: Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever \| HackerNoon]] — "Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever \| HackerNoon"
- [[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]] — "Agentic RAG defers the retrieval decision to runtime."
- [[Evergreen Notes/sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]] — "Agentic RAG decomposes the question with ReAct-style next-gap checks"

## Relations

- depends on [[Entities/Concept/search-budget|Search budget]] — "Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever" ([[Source Notes/notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Notes on: Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever \| HackerNoon]])
- measured by [[Entities/Metric/hops-per-query|hops per query]] — "Agentic RAG failures are harder to reproduce and evaluate. The same question can take different paths and produce different answers; answer quality is no longer a proxy for system health, so teams must track hops per query, tool selection precision, redundant retrieval rate, and how often the sufficiency gate fires, and emit a trace on every request." ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])
- measured by [[Entities/Metric/redundant-retrieval-rate|redundant retrieval rate]] — "Agentic RAG failures are harder to reproduce and evaluate. The same question can take different paths and produce different answers; answer quality is no longer a proxy for system health, so teams must track hops per query, tool selection precision, redundant retrieval rate, and how often the sufficiency gate fires, and emit a trace on every request." ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])
- measured by [[Entities/Metric/tool-selection-precision|tool selection precision]] — "Agentic RAG failures are harder to reproduce and evaluate. The same question can take different paths and produce different answers; answer quality is no longer a proxy for system health, so teams must track hops per query, tool selection precision, redundant retrieval rate, and how often the sufficiency gate fires, and emit a trace on every request." ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])
- contrasts with [[Entities/Method/standard-rag|Standard RAG]] — "standard RAG, which decides how to retrieve at design time, fails on multi-hop questions because a single vector search hands the model topically adjacent but factually useless chunks, while agentic RAG moves the retrieval decision to runtime" ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
