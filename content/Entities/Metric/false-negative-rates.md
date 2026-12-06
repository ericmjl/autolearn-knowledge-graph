---
title: "false-negative rates"
---

False-negative rates are a metric for missed detections, used to quantify misses on open-ended traffic and long-context probe performance.

**Type:** Metric  
**Also called:** False-negative rate, false-negative rate  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-how-we-monitor-internal-coding-agents-for-misalignment|Notes on: How we monitor internal coding agents for misalignment]] — "false-negative rates on open-ended real-world traffic remain unquantified without dedicated control evaluations and red-teaming"
- [[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]] — "reducing long-context false-negative rate to 1.7%"
- [[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]] — "without enough failures in the set, the false-negative rate is invisible"

## Relations

- depends on [[Entities/Method/red-teaming|red-teaming]] — "false-negative rates on open-ended real-world traffic remain unquantified without dedicated control evaluations and red-teaming" ([[Source Notes/notes-on-how-we-monitor-internal-coding-agents-for-misalignment|Notes on: How we monitor internal coding agents for misalignment]])
- measures [[Entities/Method/max-of-rolling-means-attention|Max of Rolling Means Attention]] — "MultiMax replaces the softmax average with a hard max per head, reducing long-context false-negative rate to 1.7%; Max of Rolling Means Attention (w=10) achieves 3.0%, versus 87.9% for standard attention." ([[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]])
- measures [[Entities/Method/multimax|MultiMax]] — "MultiMax replaces the softmax average with a hard max per head, reducing long-context false-negative rate to 1.7%" ([[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
