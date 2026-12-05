---
title: "Transition-level governance"
---

Transition-level governance is a control approach that governs transitions rather than only final outputs, cutting internal exposure and recording audit events while staying admissible in offline policy search.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]] — "whereas transition-level governance cut internal exposure to 4.6%"
- [[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]] — "An AgentLeak replay of 4,979 traces shows output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it."

## Relations

- evaluated on [[Entities/Dataset/agentleak|AgentLeak]] — "shows in an AgentLeak replay of 4,979 traces that output-only filtering reduced final-output exposure to 2.9% while leaving inter-agent messages at 68.8% and shared-memory writes at 46.7%, whereas transition-level governance cut internal exposure to 4.6%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- evaluated on [[Entities/Dataset/agentleak|AgentLeak]] — "An AgentLeak replay of 4,979 traces shows output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it." ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- improves on [[Entities/Method/output-only-filtering|Output-only filtering]] — "output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it" ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- measured by [[Entities/Metric/admission-rate|Admission rate]] — "balanced transition-level governance stays admissible at 0.983 admission rate and 0.980 utility" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- measured by [[Entities/Metric/utility|Utility]] — "balanced transition-level governance stays admissible at 0.983 admission rate and 0.980 utility" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- contrasts with [[Entities/Method/output-only-filtering|Output-only filtering]] — "output-only filtering reduced final-output exposure to 2.9% while leaving inter-agent messages at 68.8% and shared-memory writes at 46.7%, whereas transition-level governance cut internal exposure to 4.6%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
