---
title: "QD-for-RAG"
---

QD-for-RAG is a paper showing that decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder improves retrieval and answer quality.

**Type:** Paper  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)."

## Relations

- evaluated on [[Entities/Dataset/hotpotqa|HotpotQA]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])
- evaluated on [[Entities/Dataset/multihop-rag|MultiHop-RAG]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])
- improves on [[Entities/Method/naive-rag|naive RAG]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])
- measured by [[Entities/Metric/answer-f1|answer F1]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])
- measured by [[Entities/Metric/hits-10|Hits@10]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
