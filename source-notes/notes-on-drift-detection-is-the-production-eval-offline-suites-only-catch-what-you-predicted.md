---
type: "source-note"
title: "Notes on: Drift detection is the production eval — offline suites only catch what you predicted"
raw: "drift-detection-is-the-production-eval-offline-suites-only-catch-what-you-predicted"
url: "https://madhavrao.in/garden/drift-is-the-production-eval.html"
created_at: "2026-12-08T05:02:12Z"
updated_at: "2026-12-08T05:02:12Z"
---

# Notes on: Drift detection is the production eval — offline suites only catch what you predicted

- Source: [[drift-detection-is-the-production-eval-offline-suites-only-catch-what-you-predicted]]
- Link: <https://madhavrao.in/garden/drift-is-the-production-eval.html>

## What it says

Madhav Rao argues that drift detection in production is the primary eval, and the offline suite is only its supporting cast. An offline suite tests the failures you predicted on the distribution you sampled, while production LLM systems rot along axes nobody predicted: prompt distribution drift, response quality and hallucination drift, and provider-side drift behind an unchanged model ID. Detection is statistical process control, not a research problem: rolling task-success and quality scores on control charts (Shewhart for step changes, CUSUM and EWMA for slow drift), KS tests against input-distribution baselines, deliberate calibration of window sizes and thresholds, and sliced analysis because aggregate metrics hide localized regressions. Deployment machinery closes the loop: sampled LLM-as-judge scoring on live traffic, shadow mode for new prompts and models, canary rollouts with metric gates, and automated rollback. The ground-truth problem is genuine: online monitoring lacks labels, judge models are noisy and biased toward fluency and drift with the system they watch, so judge scores need periodic calibration against human labels, and the offline suite keeps its job as the pre-merge regression gate.

## Claims drawn from this source

- **Drift detection in production is the primary eval, not the offline suite.** An offline suite tests the failures you predicted on the distribution you sampled when you built it; production degrades along axes nobody predicted, so drift detection is the primary eval and the offline suite is its supporting cast.
- **Production systems rot along three axes an offline suite cannot see.** Prompt distribution drift as users change what they ask, response quality and hallucination drift as context accumulates and corpora age, and provider-side drift where behavior shifts behind an unchanged model ID.
- **Drift detection is statistical process control.** Track rolling task-success and quality scores on control charts: Shewhart for step changes, CUSUM and EWMA for slow drifts; compare input distributions against baselines with KS tests; calibrate window sizes and thresholds deliberately to trade sensitivity against alarm fatigue.
- **Aggregate metrics hide localized regressions.** Slice the analysis: overall flat accuracy is compatible with a broken customer segment, so per-segment distributions must be compared.
- **Sampled judge scoring, shadow mode, canaries, and automated rollback close the loop.** Sampled LLM-as-judge scoring gives a continuous quality signal on live traffic; shadow mode runs a new prompt or model invisibly against production input; canary rollouts step traffic with metric gates; automated rollback triggers close the loop when a gate fails.
- **Online monitoring lacks labels, so judge scores need calibration.** A judge model is itself a model: noisy, biased toward fluency, and capable of drifting exactly when the system it monitors drifts. Judge scores need periodic calibration against human labels, and no drift alarm tells you the answer is wrong the way a curated test case does.
- **The offline suite keeps its job as the pre-merge regression gate.** Offline gates what you predicted and online catches what you didn't; teams invert the budget by spending most effort curating offline cases and treating production monitoring as a latency dashboard.
