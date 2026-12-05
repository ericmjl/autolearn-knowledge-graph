---
title: "naive RAG"
---

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]] — "versus 31.3 F1 / 25.4 EM for naive RAG"
- [[Source Notes/notes-on-question-decomposition-for-retrieval-augmented-generation|Notes on: Question Decomposition for Retrieval-Augmented Generation]] — "versus naive RAG at 31.3 F1 / 25.4 EM"

## Relations

- contrasts with [[Entities/Method/qd+rr|qd+rr]] — "The combined qd+rr system reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG (+16.5% and +8.4% over the prior strongest 74.7% Hits@10 / 0.586 MRR@10), and 35.0 F1 / 28.1 EM on HotpotQA, versus naive RAG at 31.3 F1 / 25.4 EM." ([[Source Notes/notes-on-question-decomposition-for-retrieval-augmented-generation|Notes on: Question Decomposition for Retrieval-Augmented Generation]])
- improved on by [[Entities/Paper/qd-for-rag|QD-for-RAG]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
