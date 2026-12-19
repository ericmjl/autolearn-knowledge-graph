---
type: "evergreen"
title: "Sub-query budgets are retriever-specific, not fixed"
created_at: "2026-12-19T07:12:08Z"
updated_at: "2026-12-19T07:12:08Z"
inputs: ["notes-on-when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning", "decomposition-transfers-to-real-rag-only-with-a-precision-filter"]
provenance_urls: ["https://arxiv.org/html/2601.21208", "https://arxiv.org/html/2507.00355v1", "https://arxiv.org/html/2605.14473v4", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How can sub-query budgets in decomposed RAG be made adaptive instead of a fixed five per question?"]
---

# Sub-query budgets are retriever-specific, not fixed

Agent synthesis

Sub-query budgets should adapt to the retriever and the intent, not to a fixed five per question. [[decomposition-transfers-to-real-rag-only-with-a-precision-filter|The precision-filter decomposition note]] caps structural cost: decomposition alone adds noise, reranking alone is stronger, and together they deliver the gains. According to [[notes-on-when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning|the ACQO source]], the failure starts one step earlier, at the budget itself.

In [[notes-on-when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning|the ACQO source]], 48.3% of queries require decomposition and the optimal budget varies from 1.2 to 2.5 sub-queries across domains. The Adaptive Query Reformulation decides when to decompose at all; the Rank-Score Fusion aggregates the returned lists by rank consensus first, absolute score second; the two-stage curriculum moves from broad exploration into the challenge zone of moderately difficult cases. Models trained with BM25 write one keyword-dense query; models trained with ANCE write several natural-language sub-queries, so the budget is retriever-specific, not a setting.

The joint picture is that the precision filter from [[decomposition-transfers-to-real-rag-only-with-a-precision-filter|the precision-filter decomposition note]] belongs inside a learned budget controller, not behind a fixed split. A decomposition budget that over-fires spends ranking capacity on sub-queries carrying no intent; one that under-fires throws away the one decomposition the query needs. The joint rule is to size the budget per query and retriever, then rerank the widened pool against the original query with consensus-first fusion (see: [[decomposition-transfers-to-real-rag-only-with-a-precision-filter|decomposition pays off only with a precision filter]]).

A 3B backbone reaches 86.9% R@4 and 91.6% R@10 on HotpotQA in sparse retrieval, 13.9 points above the raw query in dense retrieval, and holds 49.7% R@4 on unseen MultiHop-RAG without fine-tuning. Ship decomposition only when the adaptive decision fires; never as a fixed setting; keep the original-query rerank as the gate.

## Where it comes from

- [[notes-on-when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning|When should I search more: Adaptive Complex Query Optimization with Reinforcement Learning]]

## What this builds on

- [[decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]]
