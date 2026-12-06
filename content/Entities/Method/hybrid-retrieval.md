---
title: "hybrid retrieval"
---

Hybrid retrieval combines sparse and dense retrieval for RAG, typically BM25 plus vector search with Reciprocal Rank Fusion and optional cross-encoder reranking; it is a distribution-level improvement, not a strict win on every query.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "joint sparse + dense optimization (20-44% success) shows hybrid retrieval is a raised bar, not a wall"
- [[Source Notes/notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Notes on: Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG]] — "Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG"
- [[Evergreen Notes/retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]] — "fuse hybrid retrieval with RRF at the boundary"

## Relations

- contrasts with [[Entities/Method/joint-sparse-+-dense-optimization|joint sparse + dense optimization]] — "joint sparse + dense optimization (20-44% success) shows hybrid retrieval is a raised bar, not a wall" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- contrasts with [[Entities/Method/vector-search|vector search]] — "Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG" ([[Source Notes/notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Notes on: Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
