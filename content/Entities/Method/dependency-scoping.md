---
title: "Dependency scoping"
---

Dependency scoping is a technique that validates only the action's declared keys, cutting median stall and traffic when an action depends on a sparse subset of shared state.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/lineage-validity-not-state-freshness-authorizes-an-action|Lineage validity, not state freshness, authorizes an action]] — "Dependency scoping compounds the win"

## Relations

- measured by [[Entities/Metric/median-stall|Median stall]] — "Dependency scoping compounds the win: validating only the action's declared keys cuts median stall from 199.2 to 66.0 ms/action and traffic from 81.7 to 8.1 KiB/action" ([[Evergreen Notes/lineage-validity-not-state-freshness-authorizes-an-action|Lineage validity, not state freshness, authorizes an action]])
- measured by [[Entities/Metric/traffic|Traffic]] — "Dependency scoping compounds the win: validating only the action's declared keys cuts median stall from 199.2 to 66.0 ms/action and traffic from 81.7 to 8.1 KiB/action" ([[Evergreen Notes/lineage-validity-not-state-freshness-authorizes-an-action|Lineage validity, not state freshness, authorizes an action]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
