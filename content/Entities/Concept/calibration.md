---
title: "calibration"
---

Calibration is the check that a judge or evaluation stays valid as the rubric, judge model, harness, mappings, or agent behavior change; it is rerun when those change and flags unreliable judgments.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "Calibration is the precondition, not a nice-to-have."
- [[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]] — "calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes"
- [[Evergreen Notes/ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]] — "calibration (rerun the same judgment 2-3 times; standard deviation above 0.5 on a 1-5 scale flags unreliable inputs)"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)"

## Relations

- depends on [[Entities/Concept/agent-behavior|agent behavior]] — "calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes" ([[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]])
- measured by [[Entities/Metric/standard-deviation|Standard deviation]] — "calibration (rerun the same judgment 2-3 times; standard deviation above 0.5 on a 1-5 scale flags unreliable inputs)" ([[Evergreen Notes/ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]])
- part of [[Entities/Method/refresh-cycle|refresh cycle]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)" ([[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
