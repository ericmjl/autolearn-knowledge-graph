---
title: "Output-only filtering"
---

Output-only filtering is a filtering approach that reduces final-output exposure while leaving inter-agent messages and shared-memory writes exposed.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]] — "output-only filtering reduced final-output exposure to 2.9%"
- [[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]] — "An AgentLeak replay of 4,979 traces shows output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it."

## Relations

- contrasts with [[Entities/Method/transition-level-governance|Transition-level governance]] — "output-only filtering reduced final-output exposure to 2.9% while leaving inter-agent messages at 68.8% and shared-memory writes at 46.7%, whereas transition-level governance cut internal exposure to 4.6%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- evaluated on [[Entities/Dataset/agentleak|AgentLeak]] — "shows in an AgentLeak replay of 4,979 traces that output-only filtering reduced final-output exposure to 2.9%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- evaluated on [[Entities/Dataset/agentleak-replay|AgentLeak replay]] — "In the AgentLeak replay (4,979 traces), output-only filtering reduced final-output exposure to 2.9%" ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- measured by [[Entities/Metric/exposure|Exposure]] — "output-only filtering reduced final-output exposure to 2.9%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- contrasts with [[Entities/Method/csg-lite|CSG Lite]] — "CSG Lite, a minimal replay implementation checking each observed transition, reduced hidden exposure to 3.3% (inter-agent) and 2.7% (memory), 4.6% (internal total) and 5.7% (total), and recorded 19,916 audit events versus 1,556 under output-only filtering and zero under no defense." ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- improved on by [[Entities/Method/transition-level-governance|Transition-level governance]] — "output-only filtering leaves internal exposure almost unchanged while transition-level governance catches it" ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
