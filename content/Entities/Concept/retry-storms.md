---
title: "Retry storms"
---

Retry storms are cascading agentic-system failures in which retries re-process full conversation context and can multiply token cost, following tool-failure, rate-limit, and user-resubmit patterns.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]] — "Retry storms follow three cascading patterns."

## Relations

- measured by [[Entities/Metric/cascade-depth|Cascade depth]] — "**Three observability signals make retry storms visible.** Retry ratio per tool (healthy under 0.1, alert above 0.3, failing above 0.5), waste-token share of spend (under 5% tuned, up to 80% in a storm), and cascade depth (1 normal, 3 or more systemic)" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])
- measured by [[Entities/Metric/retry-ratio|Retry ratio]] — "**Three observability signals make retry storms visible.** Retry ratio per tool (healthy under 0.1, alert above 0.3, failing above 0.5)" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])
- measured by [[Entities/Metric/waste-token-share|Waste-token share]] — "**Three observability signals make retry storms visible.** Retry ratio per tool (healthy under 0.1, alert above 0.3, failing above 0.5), waste-token share of spend (under 5% tuned, up to 80% in a storm)" ([[Source Notes/notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|Notes on: The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
