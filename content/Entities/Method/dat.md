---
title: "DAT"
---

DAT (Dynamic Alpha Tuning) is a hybrid-retrieval framework for RAG that scores each retriever's top-1 result with an LLM and normalizes the scores into a per-query weighting factor instead of fixed sparse/dense weighting.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]] — "DAT scores the top-1 result from each retriever with an LLM on a 0-5 effectiveness rubric"
- [[Source Notes/notes-on-dat-dynamic-alpha-tuning-for-hybrid-retrieval-in-retrieval-augmented-generation|Notes on: DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation]] — "DAT (Dynamic Alpha Tuning) is a hybrid-retrieval framework for RAG that abandons fixed weighting between sparse (BM25) and dense retrieval."

## Relations

- evaluated on [[Entities/Dataset/hybrid-sensitive-subset|hybrid-sensitive subset]] — "On the hybrid-sensitive subset (queries where BM25 and dense rankings actually differ), DAT beats fixed hybrid" ([[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]])
- improves on [[Entities/Concept/fixed-weighting-hybrid-retrieval|fixed-weighting hybrid retrieval]] — "Empirical results show that DAT consistently significantly outperforms fixed-weighting hybrid retrieval methods across various evaluation metrics." ([[Source Notes/notes-on-dat-dynamic-alpha-tuning-for-hybrid-retrieval-in-retrieval-augmented-generation|Notes on: DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/precision-1|Precision@1]] — "DAT beats fixed hybrid by roughly 5-7.5 points of Precision@1" ([[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
