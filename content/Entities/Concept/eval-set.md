---
title: "eval set"
---

An eval set is a set of cases used to check a system, built from real edge cases and replayed against production prompts.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "the queue doubles as the source of real edge cases for the eval set"
- [[Source Notes/notes-on-monitoring-judge-drift|Notes on: Monitoring Judge Drift]] — "add the cases that surfaced it to the eval set."
- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "The DLQ is also the best source of real edge cases for the eval set."
- [[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]] — "replay the eval set daily or weekly against production prompts"

## Relations

- evaluated on [[Entities/Dataset/production-prompts|Production prompts]] — "replay the eval set daily or weekly against production prompts" ([[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]])
- measured by [[Entities/Metric/pass-rate|pass rate]] — "replay the eval set daily or weekly against production prompts, and alert when the pass rate drops five points below the mean of the last seven days" ([[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
