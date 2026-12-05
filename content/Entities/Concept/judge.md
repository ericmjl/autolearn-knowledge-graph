---
title: "judge"
---

A judge is a component or role that evaluates candidates or outputs, selecting among candidates via traces and proxy signals or scoring results, and can be limited when it shares the actor's blind spots.

**Type:** Concept  
**Also called:** judges  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]] — "with a judge selecting a candidate via traces and execution-derived proxy signals"
- [[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]] — "Deterministic checks run on all traffic; judges run on a biased sample."
- [[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]] — "when the judge shares the actor's blind spots"

## Relations

- measured by [[Entities/Metric/matthews-correlation|Matthews correlation]] — "Judges need agreement metrics and thresholds before they can drive alerts. Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])
- measured by [[Entities/Metric/rank-correlation|rank correlation]] — "Judges need agreement metrics and thresholds before they can drive alerts. Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])
- contrasts with [[Entities/Concept/deterministic-checks|deterministic checks]] — "Deterministic checks run on all traffic; judges run on a biased sample." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
