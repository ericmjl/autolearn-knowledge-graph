---
type: "source-note"
title: "Notes on: Your Gold Eval Set Has Drifted and Its Pass Rate Is the Reason You Can't See It - TianPan.co"
raw: "your-gold-eval-set-has-drifted-and-its-pass-rate-is-the-reason-you-can-t-see-it-tianpan-co"
url: "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift"
created_at: "2026-12-07T23:01:49Z"
updated_at: "2026-12-07T23:01:49Z"
---

# Notes on: Your Gold Eval Set Has Drifted and Its Pass Rate Is the Reason You Can't See It - TianPan.co

- Source: [[your-gold-eval-set-has-drifted-and-its-pass-rate-is-the-reason-you-can-t-see-it-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift>

## What it says

The article argues that a gold eval set is a dated calibration, not a ground truth, and that refreshing it on a calendar is the wrong fix. The right fix is a second, continuously rebuilt shadow eval set graded under the same rubrics, run in parallel with the gold set, so that disagreement between the two surfaces distribution drift before users do.

## Claims drawn from this source

- **A green gold pass rate can mask drift.** The passing example runs at 94% with the model bumped twice in a quarter, prompt edited eleven times and tool catalog grown by four, while satisfaction scores slide and a sales engineer forwards a transcript of a customer routed to a sunset workflow.
- **Refresh cadence is the wrong knob.** The right knob is a second instrument calibrated to a different time window so the disagreement between the two surfaces drift before users do.
- **A static gold set decays on a moving distribution.** The set guarantees consistency over time on the items in it, but not that the items still represent the workload; concept drift, behavioral evolution, prompt edits and model upgrades change the live distribution without changing the gold items.
- **Calendar refreshing keeps blind spots blind.** The team that refreshes is the same team that built the set, with the same biases, so refresh adds items adjacent to existing ones and the blind spots stay blind.
- **The gold set has two jobs in tension.** Regression detection wants the set stable across releases so pass-rate deltas stay meaningful, while distribution coverage wants the set to evolve; one artifact doing both jobs poorly produces over-stable or over-changing failure modes.
- **A shadow set is rebuilt from recent production traffic.** It is constructed from a stratified sample of recent production traffic on a continuous or near-continuous cadence, with fresh items every cycle and items aging out once they pass the cycle window.
- **A shadow set is not a gate.** It is graded by the same evaluators under the same rubrics and run in parallel with the gold set against every model and prompt change; passing does not authorize a release, and disagreeing with the gold set is the signal that something has shifted.
- **Uniform sampling hides tail slices.** Sample by cohort, query type, user segment or embedding cluster, with proportional or floor-based representation per slice, and audit the slice taxonomy quarterly; uniform sampling over-represents the most common use case.
