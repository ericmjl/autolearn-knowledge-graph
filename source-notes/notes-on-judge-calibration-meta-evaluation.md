---
type: "source-note"
title: "Notes on: Judge Calibration & Meta-Evaluation"
raw: "judge-calibration-meta-evaluation"
url: "https://menuagentic.com/deep-dives/evaluating-agents/judge-calibration-and-meta-evaluation/"
created_at: "2026-12-10T04:05:25Z"
updated_at: "2026-12-10T04:05:25Z"
---

# Notes on: Judge Calibration & Meta-Evaluation

- Source: [[judge-calibration-meta-evaluation]]
- Link: <https://menuagentic.com/deep-dives/evaluating-agents/judge-calibration-and-meta-evaluation/>

## What it says

Judge Calibration & Meta-Evaluation lays out the 2026 production discipline for LLM-as-judge evaluation: calibration against a versioned human-labeled gold set, an 85-90% agreement operating band, a monthly recalibration cadence, named alarms for judge drift and score-vs-complaints divergence, and a pinned rollback configuration. The essay argues that meta-evaluation collapse, where the judge itself drifts while the scoreboard keeps producing plausible numbers, is the failure mode every eval pipeline must instrument against, and that the gold set, the floor, the cadence, the alarms, and the separation of owners are the five commitments that keep it from happening.

## Claims drawn from this source

- **Judge drift is a live-system failure, not a one-time hygiene problem.** The judge model itself gets silently updated by the vendor or the host, or the prompt drifts as engineers touch it, and the scoring distribution shifts while the eval keeps running and producing plausible numbers. In a rolling seven-day window over the same 500 traces, a collapsing pipeline shows a monotonically drifting mean score while the human complaint rate moves the opposite way.
- **The operating floor is 85-90% agreement with a human gold set.** Human inter-annotator agreement sits in the 88-93% band, so tuning to 96%+ overfits the judge to one labeler's idiosyncrasies. Below 85%, the noise floor is too high to rank two systems separated by a couple of points; above 90%, calibration effort buys labeler-idiosyncrasy overfit rather than signal.
- **Track Cohen's kappa or class-balanced accuracy, not raw accuracy.** Most eval rubrics are imbalanced, with the pass class dominating, so raw accuracy hides the failures the judge gets wrong on the minority class. The gold set must also include the disagreement cases, because those are the items where a judge with hidden position bias looks fine on an all-agree set.
- **Gold sets run 100-300 items per rubric dimension and are versioned.** Below 100 the confidence intervals on judge-vs-gold agreement are wide enough to hide a full point of drift; above 300 the marginal labeler-hour buys nothing. Sample from production traces, stratified across known failure modes and a random tail slice, never only from failures, and label with at least two humans per item.
- **Recalibrate monthly, on a scheduled cadence, with an emergency trigger on drift alarms.** A monthly cadence catches vendor-side model updates and prompt drift before they compound at roughly twelve rounds per year, and weekly recalibration costs four times as much for little benefit. A recalibration re-scores the gold set with the current judge and re-computes the agreement metric, not a relabel of every item.
- **Two pre-defined alarms catch judge collapse.** Agreement-below-floor: rolling seven-day judge-vs-gold agreement under 0.85 pages on-call and blocks any eval-gated deployment. Score-drift-against-complaints: a rolling 14-day window where the eval score trend and the user complaint trend diverge by more than 15% in either direction pages and opens a recalibration. The first alarm catches classical judge-model regressions; the second catches meta-evaluation collapse where judge and gold set drift together.
- **Rollback targets a pinned judge configuration, not a status quo.** The rollback target is a pinned judge model version, prompt, rubric, and gold-set version known-good at the last passing calibration. Rolling back the judge does not roll back the system-under-test: product keeps shipping, only the eval gate stops gating. The owner of judge calibration should not be the same person who owns the system-under-test.
- **A two-judge pipeline splits cheap drift monitoring from expensive diagnosis.** A cheap Prometheus 2 judge (7B and 8x7B, stable distribution, one to two orders of magnitude cheaper than frontier models) scores every production trace for the rolling dashboard, while a frontier-model judge scores a stratified 5-10% sample for recalibration and gold-set extension. JudgeBench measures raw discriminative ability on known preference pairs; RubricEval gives per-dimension breakdowns; the human gold set remains the ship gate.
