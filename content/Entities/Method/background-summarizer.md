---
title: "Background summarizer"
---

A background summarizer is a technique that compresses the oldest chunk into a vector store on a timer near 70% capacity, leaving the main reasoning loop unblocked and latency flat as history grows.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/deferred-compression-must-run-off-the-critical-path|Deferred compression must run off the critical path]] — "a background summarizer compresses the oldest chunk into a vector store on a timer near 70% capacity"
- [[Source Notes/notes-on-stateful-context-pruning-for-long-horizon-agents|Notes on: Stateful context pruning for long-horizon agents]] — "A background summarizer that compresses the oldest chunk and writes to a vector store leaves headroom for the main reasoning loop; triggering at full capacity means the agent is already late."

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
