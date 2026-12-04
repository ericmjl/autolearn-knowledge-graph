---
title: "hybrid BM25 + vector retriever"
---

A hybrid BM25 + vector retriever re-ranks by exact term overlap, which a gradient-guided optimizer cannot control.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "A hybrid BM25 + vector retriever re-ranks by exact term overlap"

## Relations

- improves on [[Entities/Method/pure-vector-retrieval|pure vector retrieval]] — "pure vector retrieval cannot distinguish them. A hybrid BM25 + vector retriever re-ranks by exact term overlap, which the gradient-guided optimizer cannot control, cutting attack success from 38.0% to 0% across all 50 attacks." ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- measured by [[Entities/Metric/attack-success|attack success]] — "A hybrid BM25 + vector retriever re-ranks by exact term overlap, which the gradient-guided optimizer cannot control, cutting attack success from 38.0% to 0% across all 50 attacks." ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
