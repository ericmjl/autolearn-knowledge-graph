---
type: "source-note"
title: "Notes on: Analyzing AI Model Behavior in Production"
raw: "analyzing-ai-model-behavior-in-production"
url: "https://scorable.ai/post/analyzing-ai-model-behavior-in-production"
created_at: "2026-12-03T12:02:01Z"
updated_at: "2026-12-03T12:02:01Z"
created: "2026-12-03T12:02:01Z"
date: "2026-12-03"
---
- Archived full text: [[analyzing-ai-model-behavior-in-production|Full archived text, with credits]]
- Link: <https://scorable.ai/post/analyzing-ai-model-behavior-in-production>

## What it says

According to the article, production LLM behavior should be treated as a continuous signal: every trace instrumented with model version, prompt version, judge version, dataset version, and rubric version; behavior decomposed into orthogonal dimensions (faithfulness, tool-call accuracy, refusal correctness, tone, latency, cost); each dimension scored by calibrated evaluators (deterministic checks on 100 percent of traffic, LLM judges on a sampled fraction biased toward anomalies); and every dimension monitored for drift, with week-over-week alerts tied to the versioned tuple. Drift comes in three forms: score drift, slice drift, and calibration drift. Calibration drift, agreement between the judge and humans decaying, triggers immediate recalibration against fresh labels; the article's example relabels 40 examples from an 80-example set after an upstream judge-model update. Alerts fire when a dimension moves more than two standard deviations from its trailing 8-week mean or when calibration agreement drops by more than 0.05, and every alert is wired to an owner.\n

## Claims drawn from this source

- **Behavior must be decomposed into independent dimensions, not aggregated.** Decompose first; aggregate later. Each dimension scores separately so regressions on one are not masked by gains on another. Fewer than three dimensions hides regressions; more than seven produces alert fatigue.
- **The unit of analysis is a versioned tuple.** Every result is tied to model version, prompt version, judge version, dataset version, and rubric version. Without that tuple, results are unreproducible and every regression is a guess.
- **Deterministic checks run on all traffic; judges run on a biased sample.** Schema validation, regex, length, and banned phrases run on 100 percent of traffic at near-zero cost. LLM judges run on a sampled fraction (20 percent in the example), biased toward anomalies such as re-submissions, low judge scores, and escalations.
- **Calibration drift triggers immediate recalibration.** Agreement between the judge and humans on the calibration set decays. Triggers immediate recalibration; do not trust the dimension's scores until agreement is back above threshold. Calibration agreement is recomputed weekly against fresh labels.
- **Judges need agreement metrics and thresholds before they can drive alerts.** Each evaluator reports a current agreement metric against humans: Matthews correlation for binary judgments, rank correlation for graded ones. Do not let an evaluator drive an alert until its agreement crosses Matthews 0.6 or rank correlation 0.7.
- **Alert thresholds are a two-standard-deviation rule and a 0.05 agreement drop.** Alert when the dimension moves by more than two standard deviations from the trailing 8-week mean, or when calibration agreement drops by more than 0.05.
- **Calibration sets refresh on model, rubric, and monthly changes.** Refresh calibration whenever the underlying judge model changes, whenever the rubric changes, and on a fixed cadence (monthly is common). Calibration is a continuous maintenance cost.
- **A concrete recalibration event relabels a fraction of the set.** In the example, a tone judge's agreement decayed from 0.61 to 0.52 after an upstream judge-model update; the team pulled the calibration set, relabeled 40 examples under the current rubric, and reran; agreement returned to 0.66.

## Entities mentioned

- [[Entities/Concept/alert-thresholds|alert thresholds]] (Concept)
- [[Entities/Concept/calibration-drift|Calibration drift]] (Concept)
- [[Entities/Concept/deterministic-checks|deterministic checks]] (Concept)
- [[Entities/Concept/drift|drift]] (Concept)
- [[Entities/Concept/judge|judge]] (Concept)
- [[Entities/Concept/schema-validation|schema validation]] (Concept)
- [[Entities/Concept/versioned-tuple|versioned tuple]] (Concept)
- [[Entities/Method/recalibration|recalibration]] (Method)
- [[Entities/Dataset/calibration-set|calibration set]] (Dataset)
- [[Entities/Metric/matthews-correlation|Matthews correlation]] (Metric)
- [[Entities/Metric/rank-correlation|rank correlation]] (Metric)
