---
title: "semantic summary generation"
---

Semantic summary generation is the process of compressing context into summaries, best kept off the main loop so it does not block the user.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-stateful-context-pruning-for-long-horizon-agents|Notes on: Stateful context pruning for long-horizon agents]] — "Waiting on semantic summary generation inside the main loop blocks the user; sliding-window truncation keeps responses running while the agent still has headroom."

## Relations

- contrasts with [[Entities/Method/sliding-window-truncation|Sliding-window truncation]] — "Waiting on semantic summary generation inside the main loop blocks the user; sliding-window truncation keeps responses running while the agent still has headroom." ([[Source Notes/notes-on-stateful-context-pruning-for-long-horizon-agents|Notes on: Stateful context pruning for long-horizon agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
