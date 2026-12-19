---
type: "source-note"
title: "Notes on: When should I search more: Adaptive Complex Query Optimization with Reinforcement Learning"
raw: "when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning"
url: "https://arxiv.org/html/2601.21208"
created_at: "2026-12-19T07:03:18Z"
updated_at: "2026-12-19T07:03:18Z"
---

# Notes on: When should I search more: Adaptive Complex Query Optimization with Reinforcement Learning

- Source: [[when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning]]
- Link: <https://arxiv.org/html/2601.21208>

## What it says

The paper proposes ACQO, a two-stage reinforcement learning framework for complex query optimization in RAG. It lets an LLM decide when to decompose a query into sub-queries (AQR), fuses heterogeneous retriever lists with a rank-score fusion re-ranker (RSF), and trains with a curriculum that explores broadly then converges on moderately difficult cases. Across TopiOCQA, HotpotQA, and MultiHop-RAG, it beats strong baselines with a small 3B backbone and runs roughly 9 times faster than the best reasoning baseline.

## Claims drawn from this source

- **Decomposition need varies: 48.3% of queries require it, and the optimum is 1.2-2.5 sub-queries depending on the domain.** Structured analysis of 200 queries each across TopiOCQA, HotpotQA, and MultiHop-RAG found 48.3% require decomposition and 37.6% exhibit multiple intents; the optimal number of sub-queries varies from 1.2 to 2.5 across domains, so decomposition must be context-sensitive, not one-size-fits-all.
- **Adaptive Query Reformulation lets the model decide when and how to expand search.** The AQR module dynamically decides when to decompose a query into multiple sub-queries, and when to switch among disambiguation, decomposition, and single-query expansion, based on query complexity and intent diversity.
- **Rank-Score Fusion beats pure rank position for aggregating lists.** RSF combines rank positions and absolute retrieval scores with lexicographic sorting (rank consensus first, absolute score as tiebreak), unlike reciprocal rank fusion, which ignores scores. It adds zero inference latency, works across sparse and dense retrievers, and is the most critical component - removing it drops TopiOCQA sparse NDCG@3 from 37.7% to 35.0%.
- **Two-stage curriculum RL stabilizes training.** Stage I (Explore) trains on the full dataset to stabilize broad policies; Stage II (Converge) filters to the challenge zone (performance within tau_thres = 5/3 of full-batch optimal, K = 8 rollouts) and shifts reward from exploration to precision on top-ranked results. Removing this stage collapses TopiOCQA sparse NDCG@3 from 37.7% to 24.9%.
- **ACQO matches strong baselines with a 3B backbone and 9.1x lower latency.** On HotpotQA the 3B ACQO reaches 86.9% R@4 and 91.6% R@10 in sparse retrieval (+3.6% and +2.7% over raw query) and 82.2% R@4 (+13.9%) in dense. It achieves competitive 36.6% MRR@3 on TopiOCQA dense with 10x fewer tokens than ConvSearch-R1, which costs 10x more tokens and 9.1x more inference latency for the same gains.
- **Retriever-specific reformulation style matters more than human intuition.** Models trained with BM25 generate single queries enumerating all relevant keywords; models trained with ANCE generate multiple natural-language sub-queries that capture semantic relations. Human-preferred rewrites underperform in both settings, and cross-retriever switching drops retrieval effectiveness sharply.
- **ACQO generalizes zero-shot to unseen domains.** Evaluated on MultiHop-RAG without any fine-tuning, ACQO reaches 49.7% R@4 versus 45.7% for the raw query, with clear gains from llm-embedder (+4%) and bge-large-en-v1.5 (+3%).
