---
title: "central orchestrator"
---

A central orchestrator is a coordination point that can misclassify and propagate the error through every worker even when each behaves per spec.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]] — "A central orchestrator can misclassify and propagate the error through every worker even when each behaves per spec"

## Relations

- contrasts with [[Entities/Concept/round-robin-pipelines|Round-robin pipelines]] — "Round-robin pipelines drift gradually across iterations and need intermediate checks on state transformations. A central orchestrator can misclassify and propagate the error through every worker even when each behaves per spec." ([[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
