---
title: "Max of Rolling Means Attention"
---

Max of Rolling Means Attention is an attention architecture that preserves concentrated signal; with w=10 it achieves a 3.0% long-context false-negative rate, versus 87.9% for standard attention.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]] — "Max of Rolling Means Attention (w=10) achieves 3.0%, versus 87.9% for standard attention."
- [[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]] — "Max of Rolling Means Attention (window 10, max across windows) hits 3.0%"

## Relations

- measured by [[Entities/Metric/false-negative-rates|false-negative rates]] — "MultiMax replaces the softmax average with a hard max per head, reducing long-context false-negative rate to 1.7%; Max of Rolling Means Attention (w=10) achieves 3.0%, versus 87.9% for standard attention." ([[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]])
- improved on by [[Entities/Method/multimax|MultiMax]] — "MultiMax replaces the softmax average with a per-head hard max and cuts long-context false negatives to 1.7%; Max of Rolling Means Attention (window 10, max across windows) hits 3.0%" ([[Evergreen Notes/probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
