---
title: "distribution shift"
---

Distribution shift is a change in input statistics or traffic that can make probes and judges miss failures; it is the dominant production failure mode, led by sequence-length mismatch, and begins at launch.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-monitoring-judge-drift|Notes on: Monitoring Judge Drift]] — "Distribution shift, probability shape, input statistics and human-audit agreement all tell you where to look, but only human-audit agreement measures correctness."
- [[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]] — "The dominant failure mode is distribution shift, led by sequence-length mismatch"
- [[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]] — "Launch is the start of distribution shift, not the end of development."

## Relations

- improved on by [[Entities/Metric/human-audit-agreement|human-audit agreement]] — "Distribution shift, probability shape, input statistics and human-audit agreement all tell you where to look, but only human-audit agreement measures correctness." ([[Source Notes/notes-on-monitoring-judge-drift|Notes on: Monitoring Judge Drift]])
- has part [[Entities/Concept/sequence-length-mismatch|Sequence-length mismatch]] — "The dominant failure mode is distribution shift, led by sequence-length mismatch" ([[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
