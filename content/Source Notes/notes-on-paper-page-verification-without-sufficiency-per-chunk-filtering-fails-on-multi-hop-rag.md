---
type: "source-note"
title: "Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It"
raw: "paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag"
url: "https://huggingface.co/papers/2608.00585"
created_at: "2026-12-02T07:01:28Z"
updated_at: "2026-12-02T07:01:28Z"
created: "2026-12-02T07:01:28Z"
date: "2026-12-02"
---
- Archived full text: [[paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Full archived text, with credits]]
- Link: <https://huggingface.co/papers/2608.00585>

## What it says

Per-chunk verification cannot work for multi-hop retrieval: no single chunk is a sufficient premise for a multi-hop answer, and conditioning verification on decomposed sub-questions instead of the original query restores accuracy.

## Claims drawn from this source

- **Per-chunk filtering is structurally wrong for multi-hop.** Per-chunk scoring assumes one chunk is a sufficient premise for the answer; multi-hop questions are built so that none is, and the paragraph carrying the answer is the one the question does not name.
- **Entailment scoring collapses on multi-hop.** Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD.
- **The failure is structural, not a capacity problem.** Seven controls rule out model capacity, premise length, hypothesis template, decision threshold, retriever, answer-matching criterion and prompt.
- **Gating hurts end to end.** Across three datasets, three generator sizes and two prompts, per-chunk gating is significantly worse than not filtering at all in every cell, and the penalty grows with generator capability.
- **Decomposition-conditioned verification recovers accuracy.** Using MuSiQue's gold decomposition, entailment on a later hop rises from 0.546 (chance) to 0.840, a paired lift of +0.355 with a bootstrap interval of [0.331, 0.382].
- **Off-the-shelf decomposers capture only part of the ceiling.** An off-the-shelf Qwen2.5-7B decomposer, given the question and the top retrieved paragraph, reaches 0.637 and captures 31% of that ceiling; decomposing without retrieval reaches 0.533, below the original question.
- **Iterative retrievers already throw away the repair.** Iterative retrieval systems already produce such decompositions and discard them before verifying.

## Entities mentioned

- [[Entities/Concept/multi-hop-retrieval|multi-hop retrieval]] (Concept)
- [[Entities/Concept/per-chunk-gating|per-chunk gating]] (Concept)
- [[Entities/Method/decomposition-conditioned-verification|Decomposition-conditioned verification]] (Method)
- [[Entities/Method/entailment-scoring|entailment scoring]] (Method)
- [[Entities/Method/per-chunk-filtering|Per-Chunk Filtering]] (Method)
- [[Entities/Tool/qwen2.5-7b|Qwen2.5-7B]] (Tool)
- [[Entities/Dataset/2wikimultihopqa|2WikiMultiHopQA]] (Dataset)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/musique|MuSiQue]] (Dataset)
- [[Entities/Dataset/squad|SQuAD]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Paper/verification-without-sufficiency|Verification Without Sufficiency]] (Paper)
