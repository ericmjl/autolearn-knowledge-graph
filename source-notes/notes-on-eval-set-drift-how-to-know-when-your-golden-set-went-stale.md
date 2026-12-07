---
type: "source-note"
title: "Notes on: Eval Set Drift: How to Know When Your Golden Set Went Stale"
raw: "eval-set-drift-how-to-know-when-your-golden-set-went-stale"
url: "https://dev.to/gabrielanhaia/eval-set-drift-how-to-know-when-your-golden-set-went-stale-p8m"
created_at: "2026-12-07T19:02:19Z"
updated_at: "2026-12-07T19:02:19Z"
---

# Notes on: Eval Set Drift: How to Know When Your Golden Set Went Stale

- Source: [[eval-set-drift-how-to-know-when-your-golden-set-went-stale]]
- Link: <https://dev.to/gabrielanhaia/eval-set-drift-how-to-know-when-your-golden-set-went-stale-p8m>

## What it says

The source argues that a golden eval set quietly stops resembling production traffic, and that the failure is invisible: pass rates stay green while the workload behind them drifts. It names three kinds of drift (domain, distribution, feature) and gives a concrete fix built on Maximum Mean Discrepancy over sentence embeddings, with per-slice detection, a monthly append-only refresh protocol, and a versioned baseline that is run alongside the current set.

## Claims drawn from this source

- **Golden eval sets go stale three ways.** Domain shift moves the product surface, distribution shift changes the traffic mix, and feature drift changes the embedding or chunking features the inputs were scored against. The first kind tends to be noticed; the second and third are dangerous because pass rates stay flat.
- **MMD on embeddings is the drift detector.** Maximum Mean Discrepancy compares two distributions of sentence embeddings without assuming either is Gaussian. The squared statistic is zero when the two samples come from the same distribution and grows as they differ.
- **p < 0.05 with a non-trivial MMD means the eval set is no longer a fair sample.** A permutation test on MMD² gives a p-value; below 0.05 with a non-trivial MMD², the golden set and production are statistically distinguishable. The sample run reported MMD² 0.0382 and p = 0.005 over 500 eval and 1,200 production queries.
- **Thresholds must be set against the noise floor.** Run the detector on two random splits of the golden set to get the noise floor, then treat drift as interesting only when production-versus-eval is 3-5x that floor, not when it crosses an arbitrary 0.01 threshold.
- **Global drift hides which slice moved.** A single global MMD² does not say what changed, so the detector should run per intent slice, with at least 30 eval and 30 production samples per slice, and only the drifted slices get refreshed.
- **Refresh monthly, appending rather than replacing.** Sample 500-2000 production queries from the last 30 days; for each slice with MMD² above 3x the noise floor and p < 0.05, sample 30-50 new queries and write expected outputs; append the new rows to the golden set instead of swapping them out.
- **Keep both current and historical baselines.** Version the eval set and run every release against the current month's set and the set from six months ago, so the current number shows today's traffic and the old number shows regression against the original validation baseline.
- **Rewrite slices when the old expectations are wrong.** Rewrite a slice when domain shift makes the old expected outputs incorrect (not merely unrepresentative), when the model family changed, or when the slice's MMD has crept for three consecutive months. Keep the archived slice and re-run it quarterly as a regression canary.
