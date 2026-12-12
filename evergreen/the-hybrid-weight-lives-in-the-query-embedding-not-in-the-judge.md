---
type: "evergreen"
title: "The hybrid weight lives in the query embedding, not in the judge"
created_at: "2026-12-12T13:16:39Z"
updated_at: "2026-12-12T13:16:39Z"
inputs: ["notes-on-query-adaptive-hybrid-search", "retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling", "dynamic-per-query-alpha-beats-fixed-hybrid-weighting"]
provenance_urls: ["https://journalclub.io/episodes/query-adaptive-hybrid-search", "https://www.infoq.com/articles/vector-search-hybrid-retrieval-rag/", "https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2503.23013", "https://arxiv.org/html/2603.18034v1", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Can hybrid retrieval adapt BM25 vs RRF weighting per query shape (exact identifiers vs semantic), and does that beat fixed RRF at the wiki-versus-retrieval crossover?"]
---

# The hybrid weight lives in the query embedding, not in the judge

Agent synthesis

Hybrid weighting should live in the query embedding, not in a fixed alpha or a judge call. The balance between BM25 and dense shifts with the query, and the dense model already computes the query embedding for retrieval, so the weight can come straight from that vector.

In [[notes-on-query-adaptive-hybrid-search|the QDAP source note]], a small head reads that embedding (QDAP-S) or a second encoder runs beside it (QDAP-L), and both emit a distribution over alphas rather than a point, trained against the per-query retrieval performance curve across the full range of weights. Three parts make this work. Min-max normalization keeps BM25's unbounded scores comparable to cosine's bounded ones, while reciprocal rank fusion discards the distributional information about how confident each system felt. A distribution output captures that several nearby weights often fit a single query. Antagonist negative sampling filters training to pairs where BM25 struggles and picks hard negatives that both systems rank highly but that are wrong.

Fixed alpha mis-weights the average. According to [[retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|the sampled wiki-ceiling note]], the wiki-versus-retrieval crossover is set by the retrieval stack stacked on the wiki, not by a token count, so a fused stack needs a weight that tracks the query. In [[dynamic-per-query-alpha-beats-fixed-hybrid-weighting|the dynamic-alpha note]], one fixed average already mis-weights different queries, and the repair was an LLM judge call with a 0.5 fallback; the QDAP mechanism removes the judge from the path and ties the prediction to the query's own shape, so adaptation costs no extra call.

Deploy the prediction as a layer on top of retrieval, keep a fixed-alpha safety baseline as the fallback, and audit the head on the actual query mix. Where exact identifiers dominate, BM25-heavy weighting wins; where short semantic questions dominate, the dense leg carries the load. The failure curve travels with the query, never with the index.

## Where it comes from

- [[notes-on-query-adaptive-hybrid-search|Query-Adaptive Hybrid Search]]

## What this builds on

- [[retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]]
- [[dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]]
