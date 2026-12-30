---
type: "source-note"
title: "Notes on: why Cohen's kappa drifts week to week (and what to do about it)"
raw: "why-cohen-s-kappa-drifts-week-to-week-and-what-to-do-about-it"
url: "https://dev.to/maya_andersson_dev/why-cohens-kappa-drifts-week-to-week-and-what-to-do-about-it-2alh"
created_at: "2026-12-30T20:01:19Z"
updated_at: "2026-12-30T20:01:19Z"
---

# Notes on: why Cohen's kappa drifts week to week (and what to do about it)

- Source: [[why-cohen-s-kappa-drifts-week-to-week-and-what-to-do-about-it]]
- Link: <https://dev.to/maya_andersson_dev/why-cohens-kappa-drifts-week-to-week-and-what-to-do-about-it-2alh>

## What it says

Coaching post on why Cohen's kappa moves week to week for an LLM-as-judge calibration set, arguing that marginal label distribution shifts, not labeller behavior, is usually the cause, then three practical fixes: a rolling time-stratified calibration window, per-class precision and recall next to kappa, and Wilson intervals for small sets.

## Claims drawn from this source

- **Kappa drift is usually a marginal-distribution effect.** Whether kappas moves week to week comes from Pe, the expected agreement by chance, which depends on the label mix in the calibration set; 70/25/5 versus 50/40/10 labels shift Pe while labellers do the same work.
- **Stratify the calibration set across time windows.** Sample the calibration set over a rolling 4-week window, stratified by time bucket, so one week's traffic pattern does not dominate Pe.
- **Report per-class precision and recall alongside kappa.** Kappa is a single summary number; per-class metrics show where labeller and judge disagreement actually sits.
- **Use Wilson intervals for small sets.** Under 100 traces, put Wilson confidence intervals around per-class precision instead of treating kappa as a point estimate; the normal approximation is not robust to small samples.
