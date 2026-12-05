---
type: "source-note"
title: "Notes on: Question Decomposition for Retrieval-Augmented Generation"
raw: "question-decomposition-for-retrieval-augmented-generation"
url: "https://arxiv.org/html/2507.00355v1"
created_at: "2026-11-29T16:03:55Z"
updated_at: "2026-11-29T16:03:55Z"
created: "2026-11-29T16:03:55Z"
date: "2026-11-29"
---
- Archived full text: [[question-decomposition-for-retrieval-augmented-generation|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2507.00355v1>

## What it says

This paper proposes a drop-in multi-hop RAG pipeline: an LLM decomposes a complex query into sub-queries (no task-specific training), retrieves passages for each sub-query, merges the pool, and re-ranks with an off-the-shelf cross-encoder before generation. Retrieval, not generation, is evaluated, so gains are attributed to evidence selection. On MultiHop-RAG and HotpotQA, the combined pipeline (qd+rr) beats standard RAG and single-component variants in retrieval recall and ranking: Hits@10 of 87.2% and MRR@10 of 0.635 on MultiHop-RAG (about +16.5% and +8.4% over the strongest prior config), and answer F1 of 35.0 / EM of 28.1 on HotpotQA (vs 31.3 / 25.4 naive), with no domain fine-tuning. The authors also report a large latency tax and note that the strategy can backfire on precise queries, depend on prompt and reranker alignment, and is single-shot with no iterative retrieval.

## Claims drawn from this source

- **Decomposition plus reranking beats either component alone on multi-hop retrieval.** The combined qd+rr system reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG (+16.5% and +8.4% over the prior strongest 74.7% Hits@10 / 0.586 MRR@10), and 35.0 F1 / 28.1 EM on HotpotQA, versus naive RAG at 31.3 F1 / 25.4 EM.
- **Decomposition alone is marginal on HotpotQA answer metrics.** QD alone lifts HotpotQA answer F1 only from 31.3 to 32.3 (EM 25.4 to 26.1), while reranking alone reaches F1 32.9 and EM 26.4.
- **Reranking restores precision despite decomposition's wider pool.** The combined system hits 46.8 supporting-fact precision and 23.1 joint precision on HotpotQA, the highest in the table, even though decomposition expands the candidate set.
- **The LLM over-produces sub-queries relative to evidence needs.** Most queries need only two or three supporting facts (67.4% of HotpotQA have two), yet the LLM generates exactly five sub-queries: 93.3% of MultiHop-RAG and 98.6% of HotpotQA. Pearson and Spearman correlations between sub-query count and evidence count are near zero.
- **The latency tax is large but cacheable.** Naive RAG runs 0.03s/query; adding a cross-encoder reranker raises latency to 0.88s/query; decomposition adds 16.7s/query; qd+rr reaches 18.9s/query. Caching sub-queries by raw query key makes latency identical to the baseline on a cache hit.
- **The approach backfires on precise queries and depends on reranker alignment.** If a query is already specific, sub-queries introduce noise and in rare cases none retrieve stronger evidence than the original query alone. Gains also depend on a strong, domain-aligned cross-encoder; mismatched rerankers can erase the decomposition benefit.
- **The pipeline is single-shot with no iterative retrieval.** Sub-queries are generated once and never updated based on retrieved evidence, limiting support for adaptive multi-step reasoning; the authors suggest efficiency variants (smaller QD models, sub-query caching, variable-size decomposition) as future work.

## Entities mentioned

- [[Entities/Concept/latency-tax|latency tax]] (Concept)
- [[Entities/Concept/single-shot|single-shot]] (Concept)
- [[Entities/Method/naive-rag|naive RAG]] (Method)
- [[Entities/Method/qd+rr|qd+rr]] (Method)
- [[Entities/Tool/cross-encoder|cross-encoder]] (Tool)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/multihop-rag|MultiHop-RAG]] (Dataset)
- [[Entities/Metric/em|EM]] (Metric)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Metric/hits-10|Hits@10]] (Metric)
- [[Entities/Metric/mrr-10|MRR@10]] (Metric)
- [[Entities/Paper/question-decomposition-for-retrieval-augmented-generation|Question Decomposition for Retrieval-Augmented Generation]] (Paper)
