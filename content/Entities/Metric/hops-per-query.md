---
title: "hops per query"
---

Hops per query is a metric teams track in agentic retrieval loops, alongside tool selection precision and redundant retrieval rate, because answer quality alone is not a proxy for health in a loop.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]] — "teams must track hops per query, tool selection precision, redundant retrieval rate"
- [[Evergreen Notes/sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]] — "Track hops per query, tool selection precision, redundant retrieval rate, and how often the gate fires"

## Relations

- measures [[Entities/Concept/agentic-rag|Agentic RAG]] — "Agentic RAG failures are harder to reproduce and evaluate. The same question can take different paths and produce different answers; answer quality is no longer a proxy for system health, so teams must track hops per query, tool selection precision, redundant retrieval rate, and how often the sufficiency gate fires, and emit a trace on every request." ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
