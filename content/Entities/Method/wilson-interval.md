---
title: "Wilson interval"
---

A Wilson interval is a confidence interval for a proportion that stays inside [0, 1], used to report pass rates and judge accuracy rather than single numbers.

**Type:** Method  
**Also called:** Wilson intervals  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]] — "a Wilson interval stays inside [0, 1]"
- [[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]] — "A 0.75-accuracy LLM detector is an instrument only after it clears Wilson intervals"
- [[Source Notes/notes-on-ai-agent-evaluations-task-suites-and-pass-criteria|Notes on: AI Agent Evaluations: Task Suites and Pass Criteria]] — "40 passes out of 50 tasks gives a 95% Wilson interval of roughly 67% to 89%."

## Relations

- contrasts with [[Entities/Concept/normal-approximation|normal approximation]] — "the normal approximation fails exactly when n is small or the proportion near 0 or 1; a Wilson interval stays inside [0, 1]" ([[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]])
- depended on by [[Entities/Tool/llm-detector|LLM detector]] — "A 0.75-accuracy LLM detector is an instrument only after it clears Wilson intervals" ([[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
