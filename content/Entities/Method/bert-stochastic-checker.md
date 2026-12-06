---
title: "BERT stochastic checker"
---

The BERT stochastic checker is a method that detects hallucinations by regenerating the answer N times, embedding sentences, and comparing cosine similarity between the original paragraph and its stochastic variants to flag sentences that vary across generations.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "A BERT stochastic checker detects hallucinations by comparing the original answer against N stochastic resamples."
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "the BERT stochastic checker scored 0.76 accuracy and 0.90 recall at N+1 calls by regenerating the answer and flagging sentences that vary across generations"
- [[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]] — "with the BERT stochastic checker as a recall-heavy oracle at N+1 calls"

## Relations

- improves on [[Entities/Method/single-pass-judge|single-pass judge]] — "The BERT stochastic checker fits the same loop as a recall-heavy oracle, catching the variation that the single-pass judge misses when the original generation happens to look plausible." ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "the BERT stochastic checker scored 0.76 accuracy and 0.90 recall at N+1 calls" ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])
- measured by [[Entities/Metric/recall|recall]] — "the BERT stochastic checker scored 0.76 accuracy and 0.90 recall at N+1 calls" ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
