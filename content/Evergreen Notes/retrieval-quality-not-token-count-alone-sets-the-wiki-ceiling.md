---
type: "evergreen"
title: "Retrieval quality, not token count alone, sets the wiki ceiling"
created_at: "2026-12-02T20:02:29Z"
updated_at: "2026-12-02T20:02:29Z"
inputs: ["notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag", "scale-sets-the-wiki-versus-rag-crossover"]
provenance_urls: ["https://www.infoq.com/articles/vector-search-hybrid-retrieval-rag/", "https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["Where exactly does the 50,000-100,000 token wiki ceiling land in practice — does the crossover shift with retrieval quality (hybrid vs pure vector)?"]
links: [{"to": "scale-sets-the-wiki-versus-rag-crossover", "rel": "extends", "why": "Note A builds on Note B's hard 50,000-100,000-token crossover and adds a new mechanism/scope: the ceiling depends on the fused retrieval stack and exact-entity task success, not token count alone."}]
created: "2026-12-02T20:02:29Z"
date: "2026-12-02"
---
Agent synthesis

Retrieval quality, not token count alone, sets where a curated wiki gives way to per-query retrieval. The scale note draws the crossover as a hard line: the wiki wins below roughly 50,000-100,000 tokens of curated knowledge, and retrieval is forced beyond it. The hybrid-retrieval source sharpens that line. The wiki's failure at the boundary is not lost recall; it is wrong-entity retrieval. Pure vector search is an approximation engine: it clusters semantically similar documents and collapses the small distinctions - version numbers, error codes, feature flags - that operational queries demand, so the runbook for enabling a flag can outrank the one for disabling it with the same confidence.

The mechanism is the gap between approximate and exact retrieval. BM25 brings rare-token precision (IDF, term-frequency saturation, length normalization) that embeddings cannot produce, and Reciprocal Rank Fusion combines the two ranked lists by rank position alone, rewarding documents both retrievers put near the top without normalizing unbounded BM25 scores against bounded cosine similarity. A fused top-K is what makes the system trustworthy at the exact moment the wiki index stops fitting in the window. Pure-identifier queries are the one case where BM25 alone is cleaner than RRF, so the crossover also depends on query shape, not just corpus size.

The synthesis is that the wiki ceiling is a property of the retrieval stack stacked on the wiki, not a constant. Hybrid fusion pushes the useful wiki ceiling lower: it carries the exact-entity load so the wiki stays small and trustworthy, and task success on exact-match queries - not the token count - is the right line to draw. Naive retrieval pushes the crossover earlier for a subtler reason: a system that returns confidently wrong answers at the boundary degrades the wiki's value even below the ceiling, because the wiki index itself is a retrieval surface. The moderate-scale note already favors compiled wikis over per-query RAG; this adds that the crossover is not a fixed 50-100K window but the scale at which the fused retriever stops being better than the wiki for your actual queries. (see: scale sets the wiki-versus-rag crossover) Measure the wiki's ceiling on exact-entity task success, fuse hybrid retrieval with RRF at the boundary, and treat the token count as a floor, not a ceiling.

## Where it comes from

- [[notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG]]

## What this builds on

- [[scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]]

## How it relates

- Extends [[scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]]: Note A builds on Note B's hard 50,000-100,000-token crossover and adds a new mechanism/scope: the ceiling depends on the fused retrieval stack and exact-entity task success, not token count alone.

## Entities mentioned

- [[Entities/Concept/embeddings|embeddings]] (Concept)
- [[Entities/Concept/retrieval-quality|Retrieval quality]] (Concept)
- [[Entities/Concept/retrieval-stack|retrieval stack]] (Concept)
- [[Entities/Concept/wiki-ceiling|wiki ceiling]] (Concept)
- [[Entities/Method/bm25|BM25]] (Method)
- [[Entities/Method/hybrid-retrieval|hybrid retrieval]] (Method)
- [[Entities/Method/naive-retrieval|Naive retrieval]] (Method)
- [[Entities/Method/pure-vector-search|Pure vector search]] (Method)
- [[Entities/Method/rrf|RRF]] (Method)
- [[Entities/Metric/exact-entity-task-success|exact-entity task success]] (Metric)
- [[Entities/Metric/token-counts|token counts]] (Metric)
