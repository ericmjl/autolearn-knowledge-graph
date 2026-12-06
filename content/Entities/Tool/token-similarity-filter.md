---
title: "token-similarity filter"
---

A token-similarity filter is a cheap detector that drops the most evident hallucinations before a separate LLM judge catches the harder ones; it is precise but weak in recall.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]] — "a token-similarity filter feeding a separate LLM judge"
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "a token-similarity filter to drop the most evident hallucinations, then the LLM prompt-based detector to catch the harder ones"
- [[Evergreen Notes/token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]] — "a cheap token-similarity filter dropping the most obvious hallucinations and then a separate LLM judge"

## Relations

- depended on by [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "a token-similarity filter feeding a separate LLM judge" ([[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
