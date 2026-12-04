---
type: "evergreen"
title: "Escalation thresholds come from measured error rates per score band"
created_at: "2026-12-04T03:02:21Z"
updated_at: "2026-12-04T03:02:21Z"
inputs: ["notes-on-confidence-thresholds-for-model-escalation-routing", "costly-per-call-judges-should-escalate-only-miscalibrated-cases"]
provenance_urls: ["https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do production teams set the escalation band for a cheap per-call judge without ground-truth labels at scale?"]
links: [{"to": "costly-per-call-judges-should-escalate-only-miscalibrated-cases", "rel": "extends", "why": "Note B supplies the cascade/routing mechanism and evidence; Note A builds on it by adding the measured-error-rate-per-band setting, live re-derivation, and per-task-type thresholds."}]
created: "2026-12-04T03:02:21Z"
date: "2026-12-04"
---
Agent synthesis

Escalation thresholds must be set from measured error rates per score band on the team's own traffic, not copied from a guide or guessed from a raw confidence number. The cheap judge does not need to be right; it needs to sort, and the sort is only trustworthy if a representative batch is graded and grouped by band. The OpenRouter guide prescribes the exact exercise: run a sample of requests through the cheap model with a structured confidence field, group by band, and place the cutoff where the error rate climbs, starting conservative because over-escalation costs money while under-escalation ships confident wrong answers. According to the sampled escalation note, the band mechanism is a cheap calibrated decision model that routes only the uncertain band to a frontier judge, reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone. The synthesis is that the two are the same control loop at different timescales: the escalation evergreen defines the band to route on, and the confidence-threshold guide defines how to set and re-set that band from live measurements. A band picked offline from an old sample rots the moment traffic shifts or the cheap model is swapped, so the band is a live setting: log the score distribution, the escalation rate, and the error rate on non-escalated answers from day one, and re-derive the cutoff from the fresh band table whenever the model or traffic changes. Per-task-type thresholds, not one global cutoff, keep the band honest when a support bot and a billing bot carry different costs of a wrong answer. Validate the parsed JSON before routing on it, because strict-mode enforcement varies by endpoint. Start conservative, re-derive the band as a scheduled control, and alert when the error rate on kept answers moves outside the pre-set tolerance.

## Where it comes from

- [[notes-on-confidence-thresholds-for-model-escalation-routing|Confidence Thresholds for Model Escalation Routing]]

## What this builds on

- [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]]

## How it relates

- Extends [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]]: Note B supplies the cascade/routing mechanism and evidence; Note A builds on it by adding the measured-error-rate-per-band setting, live re-derivation, and per-task-type thresholds.

## Entities mentioned

- [[Entities/Concept/escalation-thresholds|Escalation thresholds]] (Concept)
- [[Entities/Concept/one-global-cutoff|One global cutoff]] (Concept)
- [[Entities/Concept/per-task-type-thresholds|Per-task-type thresholds]] (Concept)
- [[Entities/Concept/score-band|Score band]] (Concept)
- [[Entities/Method/cheap-calibrated-decision-model|Cheap calibrated decision model]] (Method)
- [[Entities/Method/structured-confidence-field|Structured confidence field]] (Method)
- [[Entities/Tool/frontier-judge|Frontier judge]] (Tool)
- [[Entities/Tool/jev|Jev]] (Tool)
- [[Entities/Tool/opus|Opus]] (Tool)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/error-rate|Error rate]] (Metric)
- [[Entities/Paper/openrouter-guide|OpenRouter guide]] (Paper)
