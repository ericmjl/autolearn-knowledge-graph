---
title: "pure vector retrieval"
---

Pure vector retrieval is a retrieval method that cannot distinguish poisoned documents designed to be retrieved for specific malicious queries from benign ones.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "pure vector retrieval cannot distinguish them"

## Relations

- improved on by [[Entities/Method/hybrid-bm25-+-vector-retriever|hybrid BM25 + vector retriever]] — "pure vector retrieval cannot distinguish them. A hybrid BM25 + vector retriever re-ranks by exact term overlap, which the gradient-guided optimizer cannot control, cutting attack success from 38.0% to 0% across all 50 attacks." ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
