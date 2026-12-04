---
title: "Output-only filtering"
---

Output-only filtering is a filtering approach that reduces final-output exposure while leaving inter-agent messages and shared-memory writes exposed.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]] — "output-only filtering reduced final-output exposure to 2.9%"

## Relations

- contrasts with [[Entities/Method/transition-level-governance|Transition-level governance]] — "output-only filtering reduced final-output exposure to 2.9% while leaving inter-agent messages at 68.8% and shared-memory writes at 46.7%, whereas transition-level governance cut internal exposure to 4.6%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- evaluated on [[Entities/Dataset/agentleak|AgentLeak]] — "shows in an AgentLeak replay of 4,979 traces that output-only filtering reduced final-output exposure to 2.9%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])
- measured by [[Entities/Metric/exposure|Exposure]] — "output-only filtering reduced final-output exposure to 2.9%" ([[Evergreen Notes/constraint-drift-not-final-output-is-what-sandbox-tests-must-catch|Constraint drift, not final output, is what sandbox tests must catch]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
