---
title: "Execution wrapper"
---

An execution wrapper is the layer that enforces tool-level retry budgets, such as maximum attempts, maximum total time, and maximum token spend, outside the model.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "Tool-level retry budgets live in the execution wrapper, not the prompt."
- [[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]] — "enforced in the execution wrapper"

## Relations

- has part [[Entities/Concept/tool-level-retry-budgets|Tool-level retry budgets]] — "**Tool-level retry budgets live in the execution wrapper, not the prompt.**" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
