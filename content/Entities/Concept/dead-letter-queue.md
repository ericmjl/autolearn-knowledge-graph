---
title: "dead-letter queue"
---

A dead-letter queue is a store for failures that survive a retry budget, parking the inputs, error class, and attempt history so a human or batch process can resolve them.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "The dead-letter queue is the third piece the two together produce."
- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "retry budgets instead of loops, and a dead-letter queue for failures that survive the budget"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
