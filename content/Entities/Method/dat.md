---
title: "DAT"
---

DAT is a method that scores the top-1 result from each retriever with an LLM on a 0-5 effectiveness rubric and normalizes the two scores into a per-query alpha.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]] — "DAT scores the top-1 result from each retriever with an LLM on a 0-5 effectiveness rubric"

## Relations

- evaluated on [[Entities/Dataset/hybrid-sensitive-subset|hybrid-sensitive subset]] — "On the hybrid-sensitive subset (queries where BM25 and dense rankings actually differ), DAT beats fixed hybrid" ([[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]])
- measured by [[Entities/Metric/precision-1|Precision@1]] — "DAT beats fixed hybrid by roughly 5-7.5 points of Precision@1" ([[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
