---
title: "PlanFence"
---

PlanFence is a dependency-scoped action-validation protocol from a paper on stale-plan execution in live five-agent systems. It validates only the declared dependency set against owner heads immediately before execution, replans once on mismatch and blocks on incomplete validation.

**Type:** Paper  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/lineage-validity-not-state-freshness-authorizes-an-action|Lineage validity, not state freshness, authorizes an action]] — "The PlanFence paper shows the failure mode in live five-agent systems"
- [[Source Notes/notes-on-fresh-memory-stale-plans-dependency-scoped-validation-for-distributed-llm-agent-memory|Notes on: Fresh Memory, Stale Plans: Dependency-Scoped Validation for Distributed LLM-Agent Memory]] — "introduce PlanFence, a dependency-scoped action-validation protocol"

## Relations

- improves on [[Entities/Concept/freshness-only-executor|freshness-only executor]] — "a freshness-only executor issued an obsolete action in every task, while PlanFence and centralized lineage completed all tasks with no invalid action." ([[Source Notes/notes-on-fresh-memory-stale-plans-dependency-scoped-validation-for-distributed-llm-agent-memory|Notes on: Fresh Memory, Stale Plans: Dependency-Scoped Validation for Distributed LLM-Agent Memory]])
- improves on [[Entities/Method/per-update-synchronization|Per-update synchronization]] — "At low churn, per-update synchronization avoids action-time owner round trips; at churn >= 4 updates per action, PlanFence leads by 1.5x to 7.1x." ([[Evergreen Notes/lineage-validity-not-state-freshness-authorizes-an-action|Lineage validity, not state freshness, authorizes an action]])
- measured by [[Entities/Metric/stall|stall]] — "PlanFence lowers median stall from 115.5 to 67.8 ms/action at 8 loopback keys" ([[Source Notes/notes-on-fresh-memory-stale-plans-dependency-scoped-validation-for-distributed-llm-agent-memory|Notes on: Fresh Memory, Stale Plans: Dependency-Scoped Validation for Distributed LLM-Agent Memory]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
