---
title: "confidence escalation"
---

Confidence escalation is a model-agnostic routing pattern that scores a cheaper candidate and escalates to the next candidate only when the score misses a threshold.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|Notes on: AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders]] — "confidence escalation does not care which model produced the candidate answer"

## Relations

- contrasts with [[Entities/Concept/classifiers|classifiers]] — "A classifier is trained against a specific roster of models and its calibration goes stale silently when either the cheap or frontier tier is swapped, the same way it goes stale under traffic drift; confidence escalation does not care which model produced the candidate answer because every model in the roster generates its own confidence signal per request." ([[Source Notes/notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|Notes on: AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
