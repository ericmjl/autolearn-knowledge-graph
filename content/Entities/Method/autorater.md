---
title: "autorater"
---

An autorater is a prompted LLM that labels each query-context pair sufficient or insufficient, feeding that label into generation-time decisions about answering, retrieving more, or abstaining.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]] — "validate the autorater against human-built multi-hop gold labels rather than atomic-question benchmarks"
- [[Evergreen Notes/sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]] — "The mechanism is an autorater: a prompted LLM labels each query-context pair sufficient or insufficient, validated against human gold labels at roughly 93% accuracy"

## Relations

- evaluated on [[Entities/Dataset/multi-hop-gold-labels|multi-hop gold labels]] — "validate the autorater against human-built multi-hop gold labels rather than atomic-question benchmarks" ([[Evergreen Notes/passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]])
- improves on [[Entities/Tool/palm-24b|PaLM-24B (FLAMe)]] — "Google's autorater matches human-expert labels on 115 examples at least 93% of the time, outperforming fine-tuned PaLM-24B and ground-truth-in-context checks." ([[Evergreen Notes/sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "The mechanism is an autorater: a prompted LLM labels each query-context pair sufficient or insufficient, validated against human gold labels at roughly 93% accuracy" ([[Evergreen Notes/sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
