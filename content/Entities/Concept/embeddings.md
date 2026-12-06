---
title: "embeddings"
---

Embeddings are approximate vector representations used in retrieval and RAG; they collapse small but critical distinctions between entities and cannot produce rare-token precision.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-retrieval-augmented-generation-wikipedia|Notes on: Retrieval-augmented generation (Wikipedia)]] — "The source covers the RAG pipeline (embeddings, vector databases, retrieval, prompt augmentation, generation)"
- [[Source Notes/notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Notes on: Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG]] — "The author argues that pure vector search is a systematically inadequate retriever for production RAG because embeddings are approximation engines that collapse small but critical distinctions between entities."
- [[Evergreen Notes/retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]] — "that embeddings cannot produce"

## Relations

- improved on by [[Entities/Method/bm25|BM25]] — "BM25 provides the precision embeddings cannot, via IDF, term-frequency saturation, and length normalization." ([[Source Notes/notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Notes on: Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG]])
- improved on by [[Entities/Method/bm25|BM25]] — "BM25 brings rare-token precision (IDF, term-frequency saturation, length normalization) that embeddings cannot produce" ([[Evergreen Notes/retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
