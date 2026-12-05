---
title: "Sliding-window truncation"
---

Sliding-window truncation is a context-pruning method that keeps responses running in real time while the agent still has headroom, but loses immediate access to old turns.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/deferred-compression-must-run-off-the-critical-path|Deferred compression must run off the critical path]] — "Sliding-window truncation keeps responses real-time but loses immediate access to old turns."
- [[Source Notes/notes-on-stateful-context-pruning-for-long-horizon-agents|Notes on: Stateful context pruning for long-horizon agents]] — "sliding-window truncation keeps responses running while the agent still has headroom."

## Relations

- contrasts with [[Entities/Method/semantic-summarization|Semantic summarization]] — "Sliding-window truncation keeps responses real-time but loses immediate access to old turns. Semantic summarization compresses well but erases dates, IDs, and exact error codes" ([[Evergreen Notes/deferred-compression-must-run-off-the-critical-path|Deferred compression must run off the critical path]])
- contrasts with [[Entities/Method/semantic-summary-generation|semantic summary generation]] — "Waiting on semantic summary generation inside the main loop blocks the user; sliding-window truncation keeps responses running while the agent still has headroom." ([[Source Notes/notes-on-stateful-context-pruning-for-long-horizon-agents|Notes on: Stateful context pruning for long-horizon agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
