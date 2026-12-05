---
title: "day-one guardrails"
---

Three guardrails for production agents: idempotency keys per logical operation, retry budgets instead of loops, and a dead-letter queue for failures that survive the budget.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "three day-one guardrails: idempotency keys per logical operation"

## Relations

- has part [[Entities/Concept/idempotency-key|idempotency key]] — "three day-one guardrails: idempotency keys per logical operation" ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
