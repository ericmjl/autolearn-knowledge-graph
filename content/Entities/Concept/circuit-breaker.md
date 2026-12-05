---
title: "Circuit breaker"
---

A circuit breaker is a limit that stops a failing process, such as a dollar-denominated breaker that stops retry spend without progress, and is required for infrastructure-systemic failures.

**Type:** Concept  
**Also called:** Circuit breakers  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "a dollar-denominated circuit breaker (more than $0.50 in retry spend without progress) should stop it."
- [[Source Notes/notes-on-types-of-multi-agent-system-failures-7-common-failures-splunk|Notes on: Types of Multi-Agent System Failures: 7 Common Failures \| Splunk]] — "Organizing agents by function, real-time feedback, distributed tracing, asynchronous queues, and circuit breakers reduce the pain."

## Relations

- part of [[Entities/Concept/agent-level-failure-budgets|Agent-level failure budgets]] — "**Agent-level failure budgets force escalation past systemic failure.** Five tool failures across different tools in one task signals something systemic; the agent should escalate to a human or degrade, and a dollar-denominated circuit breaker (more than $0.50 in retry spend without progress) should stop it." ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
