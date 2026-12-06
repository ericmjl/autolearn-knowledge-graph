---
title: "NLI layer"
---

The explainer stage of a three-stage detection mechanism: it runs on detected spans and maps each to ENTAILMENT/NEUTRAL/CONTRADICTION with severity 0/2/4, supplying precision and explainability.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]] — "so the NLI layer supplies precision and explainability"

## Relations

- improves on [[Entities/Concept/token-level-detection|token-level detection]] — "token-level detection alone is recall-biased (59% F1 on the hallucinated class, one-third of flags false positives), so the NLI layer supplies precision and explainability" ([[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
