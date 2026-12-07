---
type: "source-note"
title: "Notes on: When Your Evals Disagree: A Signal Hierarchy for the Week the Numbers Contradict Each Other - TianPan.co"
raw: "when-your-evals-disagree-a-signal-hierarchy-for-the-week-the-numbers-contradict-each"
url: "https://tianpan.co/blog/2026/04/27/evals-disagree-signal-hierarchy-triage"
created_at: "2026-12-07T11:01:59Z"
updated_at: "2026-12-07T11:01:59Z"
---

# Notes on: When Your Evals Disagree: A Signal Hierarchy for the Week the Numbers Contradict Each Other - TianPan.co

- Source: [[when-your-evals-disagree-a-signal-hierarchy-for-the-week-the-numbers-contradict-each]]
- Link: <https://tianpan.co/blog/2026/04/27/evals-disagree-signal-hierarchy-triage>

## What it says

The article explains why four evaluation signals (LLM-judge golden set, human-rater panel, A/B on conversion, thumbs-up telemetry) routinely disagree with each other and gives the discipline that makes disagreement diagnostic instead of political: a written signal hierarchy, a frozen calibration slice, monthly human re-grading of a sample of judge verdicts, pre-registered A/B design, and a named owner for reconciliation. The author argues that no single number should win silently; each signal answers a different question on a different cadence against a different population, and the team needs written rules for when each is allowed to overrule the others.

## Claims drawn from this source

- **Different eval signals answer different questions on different cadences against different populations, so their disagreement is information, not a measurement bug.** The LLM-judge golden set measures improvement on a frozen hand-curated distribution; the human panel measures whether humans see a difference on a weekly production sample; the A/B test measures downstream business impact on real users; thumbs-up telemetry surfaces failures and abuse faster than any other signal. Treating them as interchangeable produces the standoff.
- **The judge is the inner loop and must never override a human or A/B signal in the opposite direction.** A +8% lift on the judge against a flat human panel is the most common signature of judge drift, not improvement. The judge's job is to decide which prompt variants are worth running a more expensive eval on.
- **A frozen calibration slice is the defense against silent judge drift.** Hold one slice of the eval set frozen for at least two quarters, never add to it or tune against it, re-score it with the judge on every model upgrade, judge prompt change, rubric change, or few-shot example change, and track the delta as a first-class metric next to headline scores. If the judge's score on the frozen slice moves while the human scores stay fixed, the judge has drifted and every comparative metric depending on it is contaminated.
- **Monthly re-grading of a sample of judge verdicts is the drift signal.** Sample 5-10% of judge verdicts on live traffic every month and have humans re-grade them. Track human-judge agreement over time; a downward trend means the judge is broken, the task has shifted, or the rubric has aged out, and all three require intervention rather than shipping the next prompt.
- **The human-rater panel is the calibration anchor, not ground truth for what users want.** Humans are slow, expensive, and high-variance but they detect that the judge has drifted, the rubric has aged out, or the task has shifted. They rate in a controlled context that real sessions do not share, so the panel is not the ground truth for user preference.
- **An A/B test must be pre-registered and powered before it can count as ground truth.** Pre-register the metric, the cohort, and the minimum-detectable-effect before the test runs; power the test for the effect size actually expected; match run length to the metric's response time. An underpowered or post-hoc-designed A/B is loud noise, not evidence.
- **Signal disagreements need a named owner with a written escalation path.** The hierarchy is the contract enforced by a named role such as the AI platform lead or a head of evals. It is approved by all four owning teams before any disagreement happens, reviewed quarterly, and escalates unresolved disagreements to a structured post-mortem whose output is a hierarchy revision.
- **A multi-signal eval system is a maintained property of evaluation infrastructure, not of the model or the prompt.** It needs explicit contracts, written-down hierarchies, calibration anchors, drift detection, owned escalation paths, and a periodic review cadence, the same discipline applied to any other production system.
