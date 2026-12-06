---
type: "evergreen"
title: "Static eval thresholds decay; self-calibrating eval recommends adjustments for human approval"
created_at: "2026-12-06T00:06:04Z"
updated_at: "2026-12-06T00:06:04Z"
inputs: ["notes-on-self-calibrating-eval-the-end-of-manual-threshold-tuning", "tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores", "eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation"]
provenance_urls: ["https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should a team tune and recalibrate decision-model thresholds on live production traffic instead of offline traces?"]
created: "2026-12-06T00:06:04Z"
date: "2026-12-06"
---
Agent synthesis

Static eval thresholds decay silently in live traffic, so the eval system must monitor its own scoring distribution and recommend adjustments for a human to approve. The environment shifts under the threshold: model providers change pricing, weights, and decoding parameters without announcement, the input distribution of users moves month to month, and token prices reset mid-quarter, so a threshold calibrated at launch stops meaning what it meant. Chen et al. measured GPT-4's rate of directly executable code generations falling from 52% to 10% in three months, with no changelog and no API version bump, and after a pricing change a $0.50 cost threshold that was the 95th percentile at launch is the 60th percentile.

According to the threshold-tuning note, the starting bar is set offline: minimum precision and recall requirements, stratified cross-validation, calibration checks, and Platt scaling only when calibration is poor. The production loop that one-time tuning cannot perform comes from the new source: track rolling-window scoring distributions bucketed by day or week, flag shifts in the shape of the distribution (mean, variance, failure-rate departure from baseline), recommend percentile-targeted fixes (restore 95th percentile targeting), and have a human approve every change. Auto-tuning without approval is explicitly dangerous because it can mask real quality degradation by silently loosening standards. The eval advisor turns a failing output into attribution (token usage 3.2x the historical median, driven by a retry loop in the tool-calling chain), trend context (14th cost failure in the hour against a baseline of 2, coinciding with a model endpoint switch), and a recommendation (adjust the threshold from $0.50 to $0.68, or investigate the loop). The discipline is to tell threshold drift apart from actual quality drift before trusting a failure spike: real degradation means weights changed or a prompt regression slipped in; threshold drift means the outputs are the same quality and the instrument moved.

According to the cadence note, baselines and thresholds need a re-baseline cadence matched to the domain, weekly for fast movers like recommendation engines and monthly for stable ones. Together these disciplines say that deployment-time tuning and launch-day baselines are one-time events, while monitor-detect-recommend-approve and re-baseline are ongoing. According to the source, only 37% of teams run online evals on production traffic, and the tooling gap, not the will, is the bottleneck. When the failure rate changes, ask whether the agent got worse or the threshold went stale, record the answer with the fix, and run the check on the cadence.

## Where it comes from

- [[notes-on-self-calibrating-eval-the-end-of-manual-threshold-tuning|Self-Calibrating Eval: The End of Manual Threshold Tuning]]

## What this builds on

- [[tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]]
- [[eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]]

## Entities mentioned

- [[Entities/Concept/human-approval|Human approval]] (Concept)
- [[Entities/Concept/launch-day-baselines|launch-day baselines]] (Concept)
- [[Entities/Concept/quality-drift|quality drift]] (Concept)
- [[Entities/Concept/self-calibrating-eval|self-calibrating eval]] (Concept)
- [[Entities/Concept/starting-bar|starting bar]] (Concept)
- [[Entities/Concept/static-eval-thresholds|Static eval thresholds]] (Concept)
- [[Entities/Concept/threshold-drift|threshold drift]] (Concept)
- [[Entities/Method/platt-scaling|Platt scaling]] (Method)
- [[Entities/Method/re-baseline|re-baseline]] (Method)
- [[Entities/Method/stratified-cross-validation|Stratified cross-validation]] (Method)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Metric/directly-executable-code-generations|directly executable code generations]] (Metric)
