---
type: "source-note"
title: "Notes on: The LLM Judge Is a Versioned Dependency, Not Neutral Infrastructure - TianPan.co"
raw: "the-llm-judge-is-a-versioned-dependency-not-neutral-infrastructure-tianpan-co"
url: "https://tianpan.co/blog/2026/05/17/llm-judge-versioned-dependency-eval-history"
created_at: "2026-12-08T12:01:34Z"
updated_at: "2026-12-08T12:01:34Z"
---

# Notes on: The LLM Judge Is a Versioned Dependency, Not Neutral Infrastructure - TianPan.co

- Source: [[the-llm-judge-is-a-versioned-dependency-not-neutral-infrastructure-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/05/17/llm-judge-versioned-dependency-eval-history>

## What it says

The author argues that an LLM judge is a versioned dependency, not neutral infrastructure. When the judge model, snapshot, decoding parameters, or rubric prompt change, historical scores become incomparable to new ones, and the eval dashboard silently mixes currencies. The article prescribes four practices: pin the judge version per suite and record the pin alongside every score, keep a frozen anchor set of outputs spanning the quality range, run a judge-migration protocol that re-scores the anchor set with both rulers and uses the measured mapping as an exchange rate, and make every migration visible on the dashboard as a vertical line with a changelog entry. It adds that even pinned judges drift: per-instance variance under trivial perturbations and a ground-truth mapping that shifts as the input distribution changes, so calibration is a recurring cadence of re-running the judge against a human-labeled set, not a one-time launch check.

## Claims drawn from this source

- **An LLM judge must be pinned per eval suite, with model, snapshot ID, decoding parameters and rubric prompt recorded alongside every score.** The judge model, its exact snapshot ID, its decoding parameters, and the rubric prompt are all part of the instrument. A score with no recorded judge identity is an unlabeled data point and cannot be safely compared with anything.
- **A frozen anchor set of fifty to a few hundred stable outputs spans the full quality range and works as the eval equivalent of a calibration weight.** Maintain a small, stable set of outputs -- fifty to a few hundred -- that you never change, spanning the full quality range from clearly-bad to clearly-excellent.
- **Judge changes need a migration protocol, not a swap.** Re-score the entire frozen anchor set with both the old judge and the new one. The two score vectors give a measured mapping between the rulers, a way to restate old scores into the new scale or to honestly declare some comparisons must be re-baselined.
- **Every judge change gets a visible seam on the dashboard.** Each migration gets a changelog entry with date, old version, new version and anchor-set delta, and the dashboard draws a vertical line at the change, like a stock chart marking a split.
- **Even a pinned judge has measurement noise.** State-of-the-art judges show large per-instance score variance under trivial prompt perturbations -- reordering rubric items, renaming the score field, swapping candidate presentation order. In pairwise comparisons, simply swapping presentation order can move accuracy by more than ten points.
- **Calibration is a recurring cadence against human labels, not a launch checklist.** On a fixed cadence, re-run the judge against a human-labeled calibration set and measure agreement. If agreement decays, the judge needs re-grounding: sharper rubric anchors, few-shot examples for each score level, or bias corrections for verbosity and self-preference effects. A pinned judge is a stable instrument, not a calibrated one.
