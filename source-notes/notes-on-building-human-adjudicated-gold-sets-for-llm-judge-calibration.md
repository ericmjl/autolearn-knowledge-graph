---
type: "source-note"
title: "Notes on: Building Human-Adjudicated Gold Sets for LLM Judge Calibration"
raw: "building-human-adjudicated-gold-sets-for-llm-judge-calibration"
url: "https://qabattle.com/blog/human-adjudicated-gold-sets-llm-judge-calibration"
created_at: "2026-12-09T11:02:59Z"
updated_at: "2026-12-09T11:02:59Z"
---

# Notes on: Building Human-Adjudicated Gold Sets for LLM Judge Calibration

- Source: [[building-human-adjudicated-gold-sets-for-llm-judge-calibration]]
- Link: <https://qabattle.com/blog/human-adjudicated-gold-sets-llm-judge-calibration>

## What it says

The guide builds an LLM-judge gold set as a measurement asset: a coverage matrix over production intents, known defects, policy risks, and output forms; blind independent review with at least two labels where disagreement matters; adjudication that preserves uncertainty; error-class calibration with intervals and predeclared vetoes; and versioned governance with a fixed sentinel subset for drift. It says to preserve natural prevalence in one reporting view while oversampling rare critical failures for diagnosis, and to tag the stratum so a balanced set is never presented as production incidence.

## Claims drawn from this source

- **A gold set is a measurement asset, not a folder of favorite examples.** The guide says the set needs scope, sampling rules, reviewer qualifications, blind labeling, adjudication, versioning, and a decision policy for judge errors before labels are collected.
- **One reporting view keeps natural prevalence; a second oversamples rare critical failures for diagnosis.** The guide says preserve natural prevalence in one reporting view, but oversample rare critical failures for diagnosis, and tag the sampling stratum so a deliberately balanced calibration set is never later presented as production incidence.
- **Near-duplicates across partitions leak the answer pattern.** The guide warns that outputs generated from the same source prompt with superficial paraphrases can leak the answer pattern, and says to group related cases before splitting development and held-out partitions.
- **Blind independent review with at least two labels where disagreement matters.** Reviewers must not see the model name, candidate status, expected release outcome, or other reviewers' choices unless that fact is explicitly part of the rubric; at least two independent judgments go on each item wherever disagreement matters, and train reviewers on a separate practice set.
- **Calibration runs by error class with intervals and predeclared boundaries.** The frozen judge prompt or configuration is compared against the gold label; invalid output, refusal, timeout, and parsing failure are captured separately; exact agreement, class recall, false-pass and false-fail rates at the operational decision boundary are reported with intervals; a false pass on a critical policy violation is not equivalent to calling a clean response minor_error.
- **A zero critical false-pass rule acts as a veto, not a proof of zero risk.** The guide frames a zero critical false-pass limit as an example veto; a finite sample cannot prove zero future risk, so the observed result is reported with retention of monitoring, and slices lacking evidence are marked unsupported.
- **A fixed sentinel subset tracks reviewer and judge drift between formal releases.** The versioned dataset is released with checksums, rubric version, label schema, sampling notes, adjudication log, supported scope, and partition policy; a fixed sentinel subset is monitored for reviewer and judge drift, and new production failures enter only through controlled intake and adjudication.
- **Recalibration is triggered by changes, not by calendar.** The guide says to recalibrate when the task, rubric, traffic mix, judge configuration, output schema, risk policy, or label guidance changes, and to continue auditing stable sentinel items and newly adjudicated cases between formal calibration releases.
