---
title: "cumulative cost"
---

Cumulative cost is the total cost of reaching a context-window size C; it grows roughly as C^2.5, so doubling the window costs about 6x.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-optimal-context-window-for-coding-agents-langwatch|Notes on: Optimal Context Window for Coding Agents \| LangWatch]] — "Cumulative cost of reaching a window size C grows as C^2.5."
- [[Evergreen Notes/set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]] — "Cumulative cost scales as C^2.5, so each doubling of window costs roughly 6x"

## Relations

- measured by [[Entities/Metric/r-2|R^2]] — "Cumulative cost of reaching a window size C grows as C^2.5. Fitted exponent 2.55 with R^2 = 0.994" ([[Source Notes/notes-on-optimal-context-window-for-coding-agents-langwatch|Notes on: Optimal Context Window for Coding Agents \| LangWatch]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
