---
title: "Exponential backoff"
---

Exponential backoff is a retry timing pattern in which waits grow between attempts, such as 1s, 2s, 4s, used as a sensible default with three attempts and a 30-second timeout.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "a sensible default is three attempts with exponential backoff (1s, 2s, 4s)"

## Relations

- part of [[Entities/Concept/tool-level-retry-budgets|Tool-level retry budgets]] — "**Tool-level retry budgets live in the execution wrapper, not the prompt.** Each tool should carry a maximum attempt count, a maximum total time, and a maximum token spend; a sensible default is three attempts with exponential backoff (1s, 2s, 4s)" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
