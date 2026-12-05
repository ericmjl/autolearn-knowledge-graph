---
title: "error analysis"
---

Error analysis is a method that turns production failures into offline test cases: failing traces are read, added to the offline dataset, and used to guard against the same failure after the prompt or pipeline is fixed.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-agent-evaluation-readiness-checklist|Notes on: Agent Evaluation Readiness Checklist]] — "Spend 60-80% of eval effort on error analysis, not on metrics."
- [[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]] — "Production failures become offline test cases through error analysis"

## Relations

- depended on by [[Entities/Dataset/offline-test-cases|offline test cases]] — "Production failures become offline test cases through error analysis" ([[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]])
- has part [[Entities/Concept/failure-taxonomy|failure taxonomy]] — "Spend 60-80% of eval effort on error analysis, not on metrics. Gather traces, open-code them with a domain expert without pre-categorizing, group issues into a failure taxonomy (prompt problems, tool design problems, model limitations, tool failures, data gaps), and keep reviewing until no new categories surface." ([[Source Notes/notes-on-agent-evaluation-readiness-checklist|Notes on: Agent Evaluation Readiness Checklist]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
