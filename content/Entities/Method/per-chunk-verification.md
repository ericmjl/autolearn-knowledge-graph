---
title: "Per-chunk verification"
---

Per-chunk verification is a method that treats one chunk as a sufficient premise, a shortcut that breaks down in multi-hop retrieval.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]] — "Per-chunk verification treats one chunk as a sufficient premise"

## Relations

- evaluated on [[Entities/Dataset/2wikimultihopqa|2WikiMultiHopQA]] — "Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA, 0.523 on 2WikiMultihopQA" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])
- evaluated on [[Entities/Dataset/hotpotqa|HotpotQA]] — "Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])
- measured by [[Entities/Metric/entailment|entailment]] — "Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
