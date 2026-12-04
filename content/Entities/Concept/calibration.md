---
title: "calibration"
---

Calibration is the check and adjustment of judge or model confidence used to catch miscalibrated cases and to re-run or recalibrate judges during dataset refresh.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "Calibration is the precondition, not a nice-to-have."
- [[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]] — "calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)"

## Relations

- depends on [[Entities/Concept/agent-behavior|agent behavior]] — "calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes" ([[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]])
- part of [[Entities/Method/refresh-cycle|refresh cycle]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)" ([[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
