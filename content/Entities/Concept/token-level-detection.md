---
title: "token-level detection"
---

Token-level detection is a hallucination-detection approach that classifies answer tokens; alone it is recall-biased and is paired with NLI for precision and explanation.

**Type:** Concept  
**Also called:** token-level detector  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]] — "Token-level detection achieves only 59% F1 on the hallucinated class"
- [[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]] — "a token-level detector classifies answer tokens at ~125ms for 4K-token context and ~365ms for 16K"

## Relations

- improves on [[Entities/Method/5-class-model|5-class model]] — "Token-level detection achieves only 59% F1 on the hallucinated class, missing nearly half of hallucinations with one-third false positives; a unified 5-class model scored only 21.7% F1" ([[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]])
- improves on [[Entities/Method/sentence-level-llm-judging|sentence-level LLM judging]] — "Token-level detection with an NLI explanation layer beats sentence-level LLM judging at production volume" ([[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]])
- measured by [[Entities/Metric/f1|F1]] — "Token-level detection achieves only 59% F1 on the hallucinated class" ([[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]])
- measured by [[Entities/Metric/f1|F1]] — "token-level detection alone is recall-biased (59% F1 on the hallucinated class" ([[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]])
- improved on by [[Entities/Method/nli-layer|NLI layer]] — "token-level detection alone is recall-biased (59% F1 on the hallucinated class, one-third of flags false positives), so the NLI layer supplies precision and explainability" ([[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
