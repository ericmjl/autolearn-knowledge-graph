---
type: "source-note"
title: "Notes on: Retrieval-Augmented Generation with Conflicting Evidence"
raw: "retrieval-augmented-generation-with-conflicting-evidence"
url: "https://www.alphaxiv.org/abs/2504.13079"
created_at: "2026-11-29T08:01:20Z"
updated_at: "2026-11-29T08:01:20Z"
created: "2026-11-29T08:01:20Z"
date: "2026-11-29"
---
- Archived full text: [[retrieval-augmented-generation-with-conflicting-evidence|Full archived text, with credits]]
- Link: <https://www.alphaxiv.org/abs/2504.13079>

## What it says

According to the paper, current RAG systems handle conflicting evidence in isolation, treating ambiguity, misinformation, and noise separately, which fails on real queries where all three occur at once. It introduces RAMDocs, a benchmark of 500 ambiguous queries with multiple valid answers, imbalanced support, and 0-2 misinformation and noise documents each, and MADAM-RAG, a multi-agent debate framework in which independent per-document agents debate through an aggregator that distinguishes ambiguity from misinformation. MADAM-RAG improves over strong baselines by up to 11.40% absolute on AmbigDocs and 15.80% on FaithEval, stays stable under document support imbalance, and still reaches only 34.40% exact match on RAMDocs with Llama3.3-70B-Instruct, showing a large remaining gap.

## Claims drawn from this source

- **Current RAG systems handle conflicts in isolation.** Existing RAG systems typically treat information conflicts in isolation, focusing on either filtering out incorrect information or handling ambiguous queries with multiple valid answers, and fail to address real-world scenarios where these challenges occur simultaneously.
- **RAMDocs unifies ambiguity, misinformation, and noise in one benchmark.** RAMDocs contains 500 ambiguous queries with 1-3 correct answers each, variable document support (1-3 documents per answer), 0-2 misinformation documents, and 0-2 noise documents, averaging 5.53 documents per query.
- **MADAM-RAG uses independent per-document agents plus a debate aggregator.** For each retrieved document d_i, an independent LLM agent generates a response based solely on the query and its assigned document, then the aggregator collects responses, shuffles them to mitigate position bias, and synthesizes an answer that distinguishes between ambiguity and misinformation; agents revise positions across multiple rounds.
- **Independent agents prevent frequency and position bias.** Independent processing prevents long-context degradation, frequency bias toward more commonly mentioned answers, and position bias from document ordering that affects concatenated approaches.
- **MADAM-RAG outperforms strong baselines.** MADAM-RAG improves up to 11.40% absolute accuracy over Astute RAG on AmbigDocs and up to 15.80% over the concatenated-prompt baseline on FaithEval with Llama3.3-70B-Instruct.
- **MADAM-RAG stays stable under evidence imbalance.** Traditional baselines degrade up to 8% as document support imbalance increases, while MADAM-RAG maintains stable performance with only 3.33% average variance across imbalance levels.
- **Even MADAM-RAG leaves a large gap on RAMDocs.** RAMDocs is significantly more challenging than existing benchmarks: Llama3.3-70B-Instruct alone scores 32.60 exact match, and MADAM-RAG reaches only 34.40 exact match on RAMDocs versus 57.70 on FaithEval.

## Entities mentioned

- [[Entities/Concept/rag|RAG]] (Concept)
- [[Entities/Method/astute-rag|Astute RAG]] (Method)
- [[Entities/Method/concatenated-prompt-baseline|concatenated-prompt baseline]] (Method)
- [[Entities/Method/madam-rag|MADAM-RAG]] (Method)
- [[Entities/Tool/llama3.3-70b-instruct|Llama3.3-70B-Instruct]] (Tool)
- [[Entities/Dataset/ambigdocs|AmbigDocs]] (Dataset)
- [[Entities/Dataset/faitheval|FaithEval]] (Dataset)
- [[Entities/Dataset/ramdocs|RAMDocs]] (Dataset)
- [[Entities/Metric/exact-match|exact match]] (Metric)
