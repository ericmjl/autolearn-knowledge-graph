---
type: "evergreen"
title: "Decomposition transfers to real RAG only with a precision filter"
created_at: "2026-11-29T16:04:53Z"
updated_at: "2026-11-29T16:04:53Z"
inputs: ["notes-on-question-decomposition-for-retrieval-augmented-generation", "grounding-alone-cannot-show-which-source-controlled-the-answer"]
provenance_urls: ["https://arxiv.org/html/2507.00355v1", "https://arxiv.org/html/2605.14473v4", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does CDD-style decomposition transfer beyond synthetic stress tests to real-world grounded answers?"]
links: [{"to": "grounding-alone-cannot-show-which-source-controlled-the-answer", "rel": "extends", "why": "A builds on B’s decompose-then-filter framing and adds a new condition/scope: real-RAG coverage only works when paired with a precision filter/reranker."}]
created: "2026-11-29T16:04:53Z"
date: "2026-11-29"
---
Agent synthesis

Decomposition transfers beyond synthetic stress tests as a broad-coverage strategy, but only when paired with a precision filter. The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best). The mechanism is coverage plus precision: decomposition expands the candidate pool beyond what a single query would retrieve, and the reranker re-scores the widened pool against the original query, restoring ranking quality. That pairing is what makes decomposition pay off on open-domain benchmarks: decomposition alone is marginal (HotpotQA F1 31.3 to 32.3), reranking alone is stronger (32.9), and only the combination delivers the highlights (46.8 supporting-fact precision, 23.1 joint precision).

The cost is structural, and it is not uniform. The LLM over-produces sub-queries (exactly five for 93.3% of MultiHop-RAG and 98.6% of HotpotQA questions while most need only two or three supporting facts), the pipeline is single-shot with no iterative retrieval, and latency grows from 0.03s to 18.9s per query unless sub-queries are cached by raw query. The gains also depend on prompt, reranker alignment, and an evidence-spread question type; on a precise query, decomposition adds noise that reranking sometimes cannot remove.

Set beside the CDD note (see: grounding alone cannot show which source controlled the answer), the two meet as complementary halves of decomposition. CDD decomposes the answer path into context-implied and parametric answers to make the locus of control auditable, then perturbs the trace to ask whether the resolution was load-bearing. QD decomposes the question to buy coverage in retrieval, then filters the widened pool with a reranker. Both are decompose-then-filter pipelines, but answering which source controlled the answer stays CDD's job; QD's five-sub-query budget and an uncalibrated reranker are exactly the failure modes CDD's mistake-injection and truncation tests would probe.

Decompose only questions whose evidence is genuinely multi-hop, always re-rank against the original query, and treat decomposition as a retrieval strategy that must sit inside a trace-audit layer before a grounded answer is trusted.

## Where it comes from

- [[notes-on-question-decomposition-for-retrieval-augmented-generation|Question Decomposition for Retrieval-Augmented Generation]]

## What this builds on

- [[grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]]

## How it relates

- Extends [[grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]]: A builds on B’s decompose-then-filter framing and adds a new condition/scope: real-RAG coverage only works when paired with a precision filter/reranker.

## Entities mentioned

- [[Entities/Concept/decomposition|decomposition]] (Concept)
- [[Entities/Method/cdd|CDD]] (Method)
- [[Entities/Method/naive-rag|naive RAG]] (Method)
- [[Entities/Method/qd|QD]] (Method)
- [[Entities/Tool/cross-encoder|cross-encoder]] (Tool)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/multihop-rag|MultiHop-RAG]] (Dataset)
- [[Entities/Metric/answer-f1|answer F1]] (Metric)
- [[Entities/Metric/hits-10|Hits@10]] (Metric)
- [[Entities/Paper/qd-for-rag|QD-for-RAG]] (Paper)
