---
type: "source-note"
title: "Notes on: LLM-as-a-judge calibration against human ratings - 23Minds"
raw: "llm-as-a-judge-calibration-against-human-ratings-23minds"
url: "https://dfzoo.ai/guides/llm-judge-calibration-against-human-ratings"
created_at: "2026-12-20T19:04:09Z"
updated_at: "2026-12-20T19:04:09Z"
---

# Notes on: LLM-as-a-judge calibration against human ratings - 23Minds

- Source: [[llm-as-a-judge-calibration-against-human-ratings-23minds]]
- Link: <https://dfzoo.ai/guides/llm-judge-calibration-against-human-ratings>

## What it says

A protocol that calibrates LLM-as-a-judge against trained human raters, per criterion, before the judge is allowed to gate a release. It builds a reference set labelled independently by at least two raters, measures human-human agreement before the judge, and produces a per-criterion decision (gate alone, screen and route, or stay human) wired into CI with a pinned judge version, hashed prompt, and a CI check that fails when either changes without a recorded recalibration.

## Claims drawn from this source

- **Calibration starts with humans, not the judge.** Each criterion gets a written definition, scale, and worked examples; a sample of real outputs is labelled independently by at least two raters who cannot see each other's scores, and adjudicated labels become the reference. Every rubric edit during adjudication is recorded.
- **Human-human agreement is the ceiling for the judge.** Per criterion, agreement is reported as percent agreement plus Cohen's kappa (two raters) and Krippendorff's alpha (more raters), with McHugh (2012) recommending both, and a kappa below 0.60 read as inadequate; a judge cannot be expected to out-agree humans on that criterion.
- **The judge is pinned and recalibrated on four triggers.** The judge is pinned to a version identifier and its prompt is hashed; recalibration runs on judge model or version change, judge prompt change, rubric change, and a shift in what the product sends, such as a new language or task type. A release that changes the judge prompt reruns calibration before it changes the gate.
- **Confusion matrices are reported per criterion with costed cells.** One aggregate score hides the criterion that fails; agreement and a confusion matrix are computed per criterion, the cost of each cell is named (a false pass on a safety criterion weighs differently from a false fail on tone), and each criterion gets its own gate owner with an aggregate pass dropped from the pipeline.
- **Position and length biases are tested, not assumed away.** Every pairwise judgement runs in both orders and the share of pairs where the verdict changes is counted; the correlation between score and length is computed for the judge and for the human labels, and pairs that flip are excluded from the gate until the prompt is fixed.
- **Same-family judges are re-run with the candidate hidden.** A judge from the family that produced the answers tends to score its own outputs higher; teams rerun the calibration sample with a judge from a different family and with the candidate's identity hidden, and compare agreement with the adjudicated labels for both judges.
- **Post-launch, agreement becomes a time series.** After launch the judge scores a sample of production traces and at a fixed cadence a person relabels a random slice; agreement becomes a time series per criterion, and a drop is the signal to look at the judge or the product before customers do.
- **The calibration set stays versioned with the rubric.** The calibration set is stored beside the test suite, versioned with the rubric; recalibration reuses the same reference set so before-and-after agreement are directly comparable, and the decision register is updated with the date and the new values.
