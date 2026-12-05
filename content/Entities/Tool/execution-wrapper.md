---
title: "Execution wrapper"
---

Execution wrapper is a software layer that enforces per-tool budgets outside the model, including maximum attempts, total time, and token spend.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]] — "each tool carries its own attempt, time, and token-spend budget in the execution wrapper"
- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "Tool-level retry budgets live in the execution wrapper, not the prompt."
- [[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]] — "enforced in the execution wrapper"

## Relations

- contrasts with [[Entities/Concept/failure-budget|failure budget]] — "each tool carries its own attempt, time, and token-spend budget in the execution wrapper, while the task carries a failure budget" ([[Evergreen Notes/classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]])
- has part [[Entities/Concept/tool-level-retry-budgets|Tool-level retry budgets]] — "**Tool-level retry budgets live in the execution wrapper, not the prompt.**" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
