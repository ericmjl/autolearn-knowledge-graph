---
title: "entailment"
---

Entailment is a metric for whether a chunk is a sufficient premise for an answer, reported as a score that drops on multi-hop datasets.

**Type:** Metric  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]] — "entailment drops to 0.643 on HotpotQA"

## Relations

- measures [[Entities/Method/per-chunk-verification|Per-chunk verification]] — "Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
