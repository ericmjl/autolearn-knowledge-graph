---
title: "retry budget"
---

A retry budget is a design constraint that bounds retries in an agentic loop, allocating attempts, time, tokens, and spend up front so failed tool calls do not burn the token budget.

**Type:** Concept  
**Also called:** Retry budgets  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "A retry budget is a design constraint, not an afterthought."
- [[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]] — "Retry budgets, not just max attempt counts, bound an oracle-backed loop"

## Relations

- contrasts with [[Entities/Concept/max-attempt-count|Max attempt count]] — "Retry budgets, not just max attempt counts, bound an oracle-backed loop" ([[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
