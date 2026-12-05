---
title: "tool selection precision"
---

Tool selection precision is a metric teams track to evaluate agentic RAG system health, alongside hops per query, redundant retrieval rate, and sufficiency-gate frequency.

**Type:** Metric  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]] — "teams must track hops per query, tool selection precision, redundant retrieval rate"

## Relations

- measures [[Entities/Concept/agentic-rag|Agentic RAG]] — "Agentic RAG failures are harder to reproduce and evaluate. The same question can take different paths and produce different answers; answer quality is no longer a proxy for system health, so teams must track hops per query, tool selection precision, redundant retrieval rate, and how often the sufficiency gate fires, and emit a trace on every request." ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
