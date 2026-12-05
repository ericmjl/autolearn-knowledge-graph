---
title: "idempotency key"
---

An idempotency key is a guardrail generated once per logical operation for non-idempotent charges, sends, and increments.

**Type:** Concept  
**Also called:** idempotency keys  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "non-idempotent charges, sends, and increments need an idempotency key generated once per logical operation"
- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "three day-one guardrails: idempotency keys per logical operation"

## Relations

- part of [[Entities/Concept/day-one-guardrails|day-one guardrails]] — "three day-one guardrails: idempotency keys per logical operation" ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
