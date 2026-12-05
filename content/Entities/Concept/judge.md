---
title: "judge"
---

A judge is a component that evaluates or selects candidates in agentic harnesses and LLM evaluation; an LLM judge is a measurement instrument that must be calibrated against human labels.

**Type:** Concept  
**Also called:** judges  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]] — "with a judge selecting a candidate via traces and execution-derived proxy signals"
- [[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]] — "Deterministic checks run on all traffic; judges run on a biased sample."
- [[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]] — "when the judge shares the actor's blind spots"
- [[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]] — "an LLM judge is a measurement instrument, not a reliable oracle"
- [[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]] — "The judge must be calibrated with Cohen's kappa against human labels"

## Relations

- contrasts with [[Entities/Concept/reliable-oracle|reliable oracle]] — "an LLM judge is a measurement instrument, not a reliable oracle" ([[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]])
- depends on [[Entities/Dataset/human-labeled-ground-truth|human-labeled ground truth]] — "an LLM judge is a measurement instrument, not a reliable oracle, and must be calibrated against human-labeled ground truth" ([[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]])
- measured by [[Entities/Metric/agreement|agreement]] — "score the judge and measure agreement" ([[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]])
- measured by [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] — "The judge must be calibrated with Cohen's kappa against human labels" ([[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]])
- measured by [[Entities/Metric/matthews-correlation|Matthews correlation]] — "Judges need agreement metrics and thresholds before they can drive alerts. Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])
- measured by [[Entities/Metric/rank-correlation|rank correlation]] — "Judges need agreement metrics and thresholds before they can drive alerts. Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])
- contrasts with [[Entities/Concept/deterministic-checks|deterministic checks]] — "Deterministic checks run on all traffic; judges run on a biased sample." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
