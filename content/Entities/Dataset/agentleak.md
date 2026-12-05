---
title: "AgentLeak"
---

AgentLeak is a dataset of traces used to replay multi-agent systems and compare output-only filtering with transition-level governance.

**Type:** Dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]] — "shows in an AgentLeak replay of 4,979 traces"
- [[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]] — "An AgentLeak replay of 4,979 traces shows output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it."

## Relations

- used to evaluate [[Entities/Method/output-only-filtering|Output-only filtering]] — "shows in an AgentLeak replay of 4,979 traces that output-only filtering reduced final-output exposure to 2.9%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- used to evaluate [[Entities/Method/transition-level-governance|Transition-level governance]] — "shows in an AgentLeak replay of 4,979 traces that output-only filtering reduced final-output exposure to 2.9% while leaving inter-agent messages at 68.8% and shared-memory writes at 46.7%, whereas transition-level governance cut internal exposure to 4.6%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- used to evaluate [[Entities/Method/transition-level-governance|Transition-level governance]] — "An AgentLeak replay of 4,979 traces shows output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it." ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
