---
title: "production traces"
---

Production traces are sampled records of live system behavior used to size retry budgets, refresh eval sets, and re-surface failure modes.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "the right size comes from production traces"
- [[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]] — "Pull a fresh sample of production traces every three months"
- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "deciding the retry budget itself, which it tunes from production traces"
- [[Source Notes/notes-on-your-users-drift-while-your-model-stands-still-tianpan-co|Notes on: Your Users Drift While Your Model Stands Still - TianPan.co]] — "the fix is a refresh loop that samples production traces"

## Relations

- depended on by [[Entities/Concept/retry-budget|retry budget]] — "deciding the retry budget itself, which it tunes from production traces" ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
