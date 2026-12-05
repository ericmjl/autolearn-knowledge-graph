---
title: "Tool-level retry budgets"
---

Tool-level retry budgets are limits in the execution wrapper, not the prompt, giving each tool a maximum attempt count, maximum total time, and maximum token spend.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "Tool-level retry budgets live in the execution wrapper, not the prompt."

## Relations

- part of [[Entities/Tool/execution-wrapper|Execution wrapper]] — "**Tool-level retry budgets live in the execution wrapper, not the prompt.**" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])
- has part [[Entities/Method/exponential-backoff|Exponential backoff]] — "**Tool-level retry budgets live in the execution wrapper, not the prompt.** Each tool should carry a maximum attempt count, a maximum total time, and a maximum token spend; a sensible default is three attempts with exponential backoff (1s, 2s, 4s)" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
