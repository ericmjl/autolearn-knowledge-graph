---
title: "MultiMax"
---

MultiMax is a hard-max-per-head aggregation method for attention probes that preserves concentrated signal and reduces long-context false-negative rate to 1.7%.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]] — "MultiMax replaces the softmax average with a hard max per head, reducing long-context false-negative rate to 1.7%"
- [[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]] — "MultiMax replaces the softmax average with a per-head hard max"

## Relations

- improves on [[Entities/Method/max-of-rolling-means-attention|Max of Rolling Means Attention]] — "MultiMax replaces the softmax average with a per-head hard max and cuts long-context false negatives to 1.7%; Max of Rolling Means Attention (window 10, max across windows) hits 3.0%" ([[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]])
- improves on [[Entities/Method/standard-attention|Standard attention]] — "MultiMax replaces the softmax average with a hard max per head, reducing long-context false-negative rate to 1.7%; Max of Rolling Means Attention (w=10) achieves 3.0%, versus 87.9% for standard attention." ([[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]])
- measured by [[Entities/Concept/false-negatives|false negatives]] — "MultiMax replaces the softmax average with a per-head hard max and cuts long-context false negatives to 1.7%" ([[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]])
- measured by [[Entities/Metric/false-negative-rates|false-negative rates]] — "MultiMax replaces the softmax average with a hard max per head, reducing long-context false-negative rate to 1.7%" ([[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
