---
title: "routing"
---

Routing is a model-selection technique that sends routine work to cheap models and escalates hard cases to stronger models, used to cut LLM cost while preserving required performance.

**Type:** Method  
**Also called:** routing strategies  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]] — "routing (routine work on cheap models, escalate hard cases)"
- [[Source Notes/notes-on-a-token-is-not-a-unit-of-work|Notes on: A token is not a unit of work]] — "Routing cuts cost roughly 74% on a 145-task agent benchmark, but quality floats six points downward."
- [[Source Notes/notes-on-llm-model-routing-cost-optimization-without-the-quality-hit|Notes on: LLM Model Routing: Cost Optimization Without the Quality Hit]] — "Model routing is the most reliable LLM cost optimization that does not touch quality"
- [[Source Notes/notes-on-model-routing-as-an-eval-problem-mercor-enterprise|Notes on: Model Routing as an Eval Problem \| Mercor Enterprise]] — "It gives three routing strategies (static model selection, query-classification routing, dynamic delegation)"

## Relations

- depends on [[Entities/Metric/escalation-rate|escalation rate]] — "Escalation rate is the number that decides whether routing pays." ([[Source Notes/notes-on-llm-model-routing-cost-optimization-without-the-quality-hit|Notes on: LLM Model Routing: Cost Optimization Without the Quality Hit]])
- depends on [[Entities/Concept/failure-cost|failure cost]] — "Failure cost flips the routing ranking." ([[Source Notes/notes-on-a-token-is-not-a-unit-of-work|Notes on: A token is not a unit of work]])
- evaluated on [[Entities/Dataset/145-task-agent-benchmark|145-task agent benchmark]] — "Routing cuts cost roughly 74% on a 145-task agent benchmark, but quality floats six points downward." ([[Source Notes/notes-on-a-token-is-not-a-unit-of-work|Notes on: A token is not a unit of work]])
- has part [[Entities/Method/dynamic-delegation|dynamic delegation]] — "It gives three routing strategies (static model selection, query-classification routing, dynamic delegation)" ([[Source Notes/notes-on-model-routing-as-an-eval-problem-mercor-enterprise|Notes on: Model Routing as an Eval Problem \| Mercor Enterprise]])
- has part [[Entities/Method/query-classification-routing|Query-classification routing]] — "It gives three routing strategies (static model selection, query-classification routing, dynamic delegation)" ([[Source Notes/notes-on-model-routing-as-an-eval-problem-mercor-enterprise|Notes on: Model Routing as an Eval Problem \| Mercor Enterprise]])
- has part [[Entities/Method/static-model-selection|Static model selection]] — "It gives three routing strategies (static model selection, query-classification routing, dynamic delegation)" ([[Source Notes/notes-on-model-routing-as-an-eval-problem-mercor-enterprise|Notes on: Model Routing as an Eval Problem \| Mercor Enterprise]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
