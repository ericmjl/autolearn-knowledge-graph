---
title: "rank correlation"
---

Rank correlation is an agreement metric against humans for graded judgments; evaluator alerts fire only when it clears 0.7.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]] — "Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7"
- [[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]] — "Judges need agreement metrics and thresholds before they can drive alerts. Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones."

## Relations

- measures [[Entities/Metric/agreement|agreement]] — "Alerts fire only from evaluators whose agreement clears Matthews 0.6 or rank correlation 0.7" ([[Evergreen Notes/judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|Judge calibration re-baselines on judge change, task-mix shift, or slice failure]])
- measures [[Entities/Concept/judge|judge]] — "Judges need agreement metrics and thresholds before they can drive alerts. Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
