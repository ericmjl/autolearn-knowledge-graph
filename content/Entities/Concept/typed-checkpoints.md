---
title: "typed checkpoints"
---

Typed checkpoints are checkpoints kept with the event log as the authoritative record, with the summary acting only as a pointer to that record.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/typed-invariants-turn-compaction-boundaries-into-testable-checkpoints|Typed invariants turn compaction boundaries into testable checkpoints]] — "Preserve the event log and the typed checkpoints as the authoritative record"

## Relations

- depended on by [[Entities/Concept/milestone-boundaries|milestone boundaries]] — "Milestone boundaries (approvals, external mutations, incident handoffs) should therefore rebuild state from durable typed checkpoints plus selected source events" ([[Evergreen Notes/typed-invariants-turn-compaction-boundaries-into-testable-checkpoints|Typed invariants turn compaction boundaries into testable checkpoints]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
