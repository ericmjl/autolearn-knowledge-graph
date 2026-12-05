---
title: "retry budget"
---

A retry budget is a design constraint that caps retry spend, attempts, time and tokens for tool calls and tasks, so failures can be parked or escalated instead of looping.

**Type:** Concept  
**Also called:** Retry budgets  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "A retry budget bounds the spend."
- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "deciding the retry budget itself, which it tunes from production traces"
- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "A retry budget is a design constraint, not an afterthought."
- [[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]] — "Retry budgets, not just max attempt counts, bound an oracle-backed loop"

## Relations

- contrasts with [[Entities/Concept/classification-gate|classification gate]] — "A retry budget bounds the spend. The classification gate bounds the legality." ([[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]])
- contrasts with [[Entities/Concept/max-attempt-count|Max attempt count]] — "Retry budgets, not just max attempt counts, bound an oracle-backed loop" ([[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]])
- contrasts with [[Entities/Concept/retry-loops|retry loops]] — "Retry budgets replace retry loops." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])
- depends on [[Entities/Concept/production-traces|production traces]] — "deciding the retry budget itself, which it tunes from production traces" ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
