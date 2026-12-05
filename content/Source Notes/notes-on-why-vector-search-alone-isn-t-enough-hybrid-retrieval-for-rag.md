---
type: "source-note"
title: "Notes on: Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG"
raw: "why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag"
url: "https://www.infoq.com/articles/vector-search-hybrid-retrieval-rag/"
created_at: "2026-12-02T20:01:42Z"
updated_at: "2026-12-02T20:01:42Z"
created: "2026-12-02T20:01:42Z"
date: "2026-12-02"
---
- Archived full text: [[why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Full archived text, with credits]]
- Link: <https://www.infoq.com/articles/vector-search-hybrid-retrieval-rag/>

## What it says

The author argues that pure vector search is a systematically inadequate retriever for production RAG because embeddings are approximation engines that collapse small but critical distinctions between entities. It shows that production queries are mostly hybrid (semantic intent plus exact identifiers), that BM25 plus vector search fused with Reciprocal Rank Fusion is the architecturally correct answer, and that a cross-encoder reranking stage adds a final precision gain.

## Claims drawn from this source

- **Embeddings find semantically similar content but collapse small distinctions between specific entities.** Text with similar meaning produces similar vectors, so 'enable' and 'disable' runbooks for the same flag sit almost on top of each other in embedding space; the distinguishing trailing word carries little weight.
- **Production queries are mostly hybrid: semantic intent plus exact identifiers.** The author reports that most real-world queries combine semantic understanding (a runbook for a deployment-rollback operation) with exact matches on tokens like 'v3.2' or 'ERR_PAYMENT_GATEWAY_TIMEOUT'.
- **BM25 provides the precision embeddings cannot, via IDF, term-frequency saturation, and length normalization.** IDF weights rare distinguishing tokens heavily; TF saturation gives diminishing returns for repeated terms; length normalization stops long documents from outranking short ones.
- **Reciprocal Rank Fusion sidesteps score normalization by operating on rank position alone.** RRF_Score(d) = sum of 1/(k+rank) with k typically 60; it rewards documents that both retrievers rank highly and does not require a common scale between unbounded BM25 scores and bounded cosine similarity.
- **Hybrid retrieval is a distribution-level improvement, not a strict win on every query.** On a pure exact-match error code query, BM25 alone gives a cleaner top-K than RRF, whose runners-up are sibling error-code runbooks that can mislead the LLM.
- **A layered stack - BM25 plus vector, RRF fusion, optional cross-encoder reranking - is what production systems converge on.** Perplexity fuses lexical and embedding scorers across hundreds of billions of URLs on Vespa with cross-encoder reranking at the end; Glean layers lexical retrieval and dense embeddings over a proprietary knowledge graph.

## Entities mentioned

- [[Entities/Concept/embeddings|embeddings]] (Concept)
- [[Entities/Concept/idf|IDF]] (Concept)
- [[Entities/Concept/proprietary-knowledge-graph|proprietary knowledge graph]] (Concept)
- [[Entities/Method/bm25|BM25]] (Method)
- [[Entities/Method/cross-encoder-reranking|cross-encoder reranking]] (Method)
- [[Entities/Method/hybrid-retrieval|hybrid retrieval]] (Method)
- [[Entities/Method/reciprocal-rank-fusion|reciprocal rank fusion]] (Method)
- [[Entities/Method/vector-search|vector search]] (Method)
- [[Entities/Tool/vespa|Vespa]] (Tool)
- [[Entities/Metric/perplexity|Perplexity]] (Metric)
- [[Entities/Organization/glean|Glean]] (Organization)
