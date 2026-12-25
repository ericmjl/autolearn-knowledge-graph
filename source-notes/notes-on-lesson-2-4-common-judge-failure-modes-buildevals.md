---
type: "source-note"
title: "Notes on: Lesson 2.4: Common judge failure modes | buildevals"
raw: "lesson-2-4-common-judge-failure-modes-buildevals"
url: "https://buildevals.com/lessons/2-4-common-judge-failure-modes"
created_at: "2026-12-25T06:03:00Z"
updated_at: "2026-12-25T06:03:00Z"
---

# Notes on: Lesson 2.4: Common judge failure modes | buildevals

- Source: [[lesson-2-4-common-judge-failure-modes-buildevals]]
- Link: <https://buildevals.com/lessons/2-4-common-judge-failure-modes>

## What it says

Buildevals Lesson 2.4 catalogs systematic judge failure modes (position bias, verbosity, leniency, self-enhancement, no-reference, score clustering), gives a detection test for each, and prescribes a drift-re-run protocol: freeze a 50-output calibration set with human labels, monthly re-run at temperature 0 plus after provider upgrades or prompt edits, diff against pre-committed baseline thresholds, and read flips to isolate the judge.

## Claims drawn from this source

- **Judge biases are inherited, not random noise.** Judge models were tuned on human preference data, so human raters prefer longer, more confident, more agreeable text; the judge inherits verbosity and leniency in one stroke. Systematic bias moves every verdict the same direction and silently rewrites rankings, unlike noise that averages out.
- **Each bias has a checkable detection test.** Position bias is the flip rate on order-swapped pairwise comparisons (95% agreement is usable, 70% is a coin with extra steps); verbosity is a gap in pass rate per length bucket (under 50 words, 50 to 150, over 150) vs human pass rates; leniency is the fail-side row of the confusion matrix; self-enhancement is disagreement split by judge family; no-reference is re-deriving 20 verdicts yourself; score clustering is a 1-to-10 histogram concentrated on 6, 7, or 8.
- **The full bias battery is an afternoon using artifacts already built.** Every test reuses the calibration set, pairwise runs, and stored verdicts; run it when you first stand a judge up and again after any mitigation change, because an unmeasured mitigation is hoped about, not run.
- **The drift re-run protocol freezes the control.** The calibration set is fifty outputs with human labels and baseline numbers (raw agreement, fail-side rate), stored alongside the judge prompt version and judge model version that produced the baseline; the re-run is monthly plus after any provider upgrade, deprecation notice, or judge prompt edit, at temperature 0 with the same fifty inputs.
- **Diff against a pre-committed threshold and read the flips.** Recompute raw agreement and fail-side rate, compare against the frozen baseline with an alarm threshold pre-committed before the alarm (say a drop of five or more points). Inputs and labels did not change, so every flipped verdict isolates the judge; re-pin the model version if possible, otherwise re-tune the prompt and re-calibrate.
- **Versions travel with verdicts.** Every stored verdict carries judge model plus prompt version, so historical scores stay interpretable after the judge moves on.
- **Blended dashboards hide drift.** Blending every criterion into one overall score dilutes a drifting faithfulness judge with five stable ones so no alarm fires; track pass rates per criterion, per judge. A dashboard dip reads as three days of bisecting agent changes, while the frozen-set re-run settles it before lunch.
- **Spot-check verdicts forever.** Never let the judge become an unread oracle: sample ten verdicts every week and read them against the transcripts, since calibration earned trust and spot-checks keep it.
