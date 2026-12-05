---
title: "MultiHop-RAG"
---

MultiHop-RAG is a dataset used to evaluate retrieval on multi-hop queries, with results reported as Hits@10 and MRR@10.

**Type:** Dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]] — "reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG"
- [[Source Notes/notes-on-question-decomposition-for-retrieval-augmented-generation|Notes on: Question Decomposition for Retrieval-Augmented Generation]] — "On MultiHop-RAG and HotpotQA"

## Relations

- used to evaluate [[Entities/Method/qd+rr|qd+rr]] — "The combined qd+rr system reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG" ([[Source Notes/notes-on-question-decomposition-for-retrieval-augmented-generation|Notes on: Question Decomposition for Retrieval-Augmented Generation]])
- used to evaluate [[Entities/Paper/qd-for-rag|QD-for-RAG]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
