---
type: "source-note"
title: "Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co"
raw: "llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co-6f0943"
url: "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression"
created_at: "2026-12-06T20:03:52Z"
updated_at: "2026-12-06T20:03:52Z"
---

# Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co

- Source: [[llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co-6f0943]]
- Link: <https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression>

## What it says

The author argues that an LLM judge is a ruler on its own clock, not a fixed instrument. Providers ship behavioral refreshes to production model aliases without a version bump, so scores that look like progress can actually be a different judge measuring a different candidate. The operational fix is to pin the baseline judge by snapshot ID, version the judge config next to the candidate's in every eval artifact, re-pin on a schedule with a parallel old-vs-new run, and run judge-vs-judge calibration on a fixed stratified sample weekly, with disagreement triage and a hard floor for agreement. The dashboard that flat-lines both clocks into one line is measuring a story, not a quantity.

## Claims drawn from this source

- **Judge drift runs on its own clock.** The candidate clock ticks when a prompt changes, but the judge clock ticks every time the vendor issues a behavioral refresh, often without a version bump because providers treat quality improvements to production model aliases as non-breaking.
- **Judge drift moves in a direction, not as noise.** In-family judges reward stylistic markers of the candidate's family and report improvements that look like wins; out-of-family judges apply a different rubric and report regressions that feel catastrophic but are actually a different instrument.
- **Phantom wins are worse than phantom regressions.** When scores trend up after a judge update, the team ships the change and the prompt goes to production; user complaints spike months later on a behavior the judge stopped penalizing. Uncorrelated judge-update-plus-score-movement should trigger a re-calibration, not a ship.
- **Pin the baseline judge by snapshot ID.** Every eval run should record the judge's model ID with snapshot date, temperature, system prompt hash, and rubric version alongside the candidate's identifiers. Score comparisons across time must match on judge identity; if the judge column changes between two runs, the score delta is unspecified, not zero.
- **Re-pin on a schedule, in parallel.** Run the old pinned judge and the new candidate judge on the same dataset (production traces, eval set, held-out meta-eval set) in parallel, measure per-category agreement, rebase the baseline for high-agreement categories with a discontinuity annotation, and freeze low-agreement categories as known drift zones.
- **Calibrate judge-vs-judge weekly on a stratified sample.** Running an independent judge, ideally a different family and provider, on a fixed stratified sample of the same traces weekly with threshold-based alerting; if agreement drops below a pre-registered floor, freeze eval-driven decisions until disagreement triage completes. Cohen's Kappa and Krippendorff's Alpha misbehave in skewed score distributions; Gwet's AC2 and rank correlations (Spearman, Kendall) are more robust.
- **Disagreement triage is the heart of the cadence.** Every disagreement trace usually lands in one of three outcomes: the rubric is ambiguous (fix the rubric), one judge has a bias the other does not (document it), or the traces genuinely sit on a boundary (mark the category high-variance and require human review). None of these is 'our judge is bad, upgrade it'.
- **Dashboards must refuse to draw lines through judge discontinuities.** When a dashboard number moves, the first question is 'did the ruler change?' not 'what prompt changed?'. Longitudinal lines across a judge-version boundary render with an explicit visual discontinuity, and comparisons across judges require explicit opt-in.
