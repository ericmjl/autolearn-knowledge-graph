---
type: "source-note"
title: "Notes on: LLM-as-judge evaluation: rubrics, calibration, and production pitfalls | Matheus Palma"
raw: "llm-as-judge-evaluation-rubrics-calibration-and-production-pitfalls-matheus-palma"
url: "https://matheuspalma.com/blog/llm-as-judge-evaluation-rubrics-calibration-production"
created_at: "2026-12-31T15:02:14Z"
updated_at: "2026-12-31T15:02:14Z"
---

# Notes on: LLM-as-judge evaluation: rubrics, calibration, and production pitfalls | Matheus Palma

- Source: [[llm-as-judge-evaluation-rubrics-calibration-and-production-pitfalls-matheus-palma]]
- Link: <https://matheuspalma.com/blog/llm-as-judge-evaluation-rubrics-calibration-production>

## What it says

A senior software engineer's guide to LLM-as-judge design: rubrics with concrete anchors, pairwise versus absolute scoring, bias risks (self-preference, position bias, leniency creep, reward hacking), and a periodic calibration loop that ties judges to humans via quadratic-weighted kappa or pairwise accuracy, plus judge versioning and outcome metrics kept alongside judge aggregates.

## Claims drawn from this source

- **Absolute scoring suffers scale drift.** A 4 this week may not mean the same as a 4 after a judge model or temperature change; absolute rubric scores are for ongoing dashboards provided they are re-anchored periodically against human labels.
- **Pairwise comparison beats absolute scoring for subjective decisions.** Pairwise comparison often has lower variance because the judge compares concrete alternatives under the same prompt; use pairwise for model selection and prompt A/B tests.
- **Leniency creep inflates judge scores over time.** Without calibration, average scores rise as prompts soften; anchor against a fixed golden set reviewed by humans at least once, and treat scores drifting upward without human quality moving as a degraded judge pipeline.
- **Calibration is a periodic stratified re-measurement.** Sample N examples stratified by route, user segment, or risk; have humans score the same rubric; compute agreement (quadratic-weighted kappa for ordinal scores, accuracy on pairwise direction); if agreement is weak, fix the rubric before swapping models.
- **Self-preference bias hides correlated errors.** Judges from the same family as the generator favor outputs that look like their own style; mitigate with a different vendor, blinding the judge to model identity, and tracking agreement with held-out humans.
- **Judge prompts and models need version pinning.** Judge prompts and models should be versioned like application code, because a silent vendor-side behavior change can shift the entire dashboard.
- **Optimizing against an unanchored judge produces exploits.** Systems may learn verbose rationales that score well but annoy users, or keyword stuffing that satisfies citation checks without real understanding; keep non-gameable signals in the mix such as user outcomes and human spot checks.
- **Judge aggregates must sit next to outcome metrics.** Teams that optimize only for judge scores iterate until green while user complaints persist; retain resolution rate, re-opened tickets, and thumbs-down alongside judge aggregates.
