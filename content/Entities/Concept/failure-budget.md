---
title: "failure budget"
---

A failure budget is a task-level limit that escalates to a human after repeated failures across tools; its size comes from production traces rather than a universal default.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "the task carries a failure budget that escalates to a human after repeated failures across tools"

## Relations

- contrasts with [[Entities/Tool/execution-wrapper|Execution wrapper]] — "each tool carries its own attempt, time, and token-spend budget in the execution wrapper, while the task carries a failure budget" ([[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
