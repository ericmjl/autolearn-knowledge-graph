---
type: "source-note"
title: "Notes on: Conformal prediction silently breaks under drift - and how to make it hold"
raw: "conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold"
url: "https://dev.to/whatsonyourmind/conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold-466g"
created_at: "2027-01-01T05:01:52Z"
updated_at: "2027-01-01T05:01:52Z"
---

# Notes on: Conformal prediction silently breaks under drift - and how to make it hold

- Source: [[conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold]]
- Link: <https://dev.to/whatsonyourmind/conformal-prediction-silently-breaks-under-drift-and-how-to-make-it-hold-466g>

## What it says

The article argues that split-conformal gives a marginal coverage guarantee only under exchangeability, and that in a drifting stream the frozen quantile silently goes stale, so intervals that look calibrated quietly cover too little. It presents a fix that combines a rolling calibration window (to track the current score scale) with Adaptive Conformal Inference (Gibbs and Candes 2021) (to keep realized coverage at target without any exchangeability assumption); together they hold coverage at the 90% target even deep into drift.

## Claims drawn from this source

- **Frozen split-conformal silently degrades under drift.** Target 90% intervals on residuals whose spread grows over time, calibrated on a 500-wide initial window, reach 58% coverage overall and only 35% in the last quarter of a 4000-step series, with no error flagged.
- **Drift kills coverage through two channels.** The score scale goes stale (a frozen quantile is too small once residuals grow) and the miscoverage rate itself wanders away from alpha, needing different fixes.
- **ACI is a thermostat for coverage.** Gibbs and Candes 2021 treat the target miscoverage as a control variable and nudge alpha up when coverage is too high and down when too low; a miss pushes the next quantile higher. It gives a long-run coverage guarantee with no exchangeability assumption.
- **ACI needs a rolling window to reach its ceiling.** Adapting only the level cannot cover once residuals exceed the largest score ever seen, even at alpha near zero; rolling the calibration pool to the most recent W points tracks the new scale. Together they hold 0.900 coverage where the static method collapsed to 0.35.
- **Score choice controls marginal vs conditional coverage.** Using |y - yhat| gives marginal coverage with constant-width bands; heteroscedastic noise benefits from a normalized score |y - yhat| / sigma_hat(x) or Conformalized Quantile Regression.
- **Realized coverage is a cheap but noisy drift signal.** Rolling empirical coverage drifting away from 1 - alpha is a model-agnostic detector, but a Bernoulli mean: a 90% estimate over a 100-point window has about plus-or-minus 3-point sampling wobble, so trigger on sustained deviation rather than one short window.
- **Gamma tunes tracking speed.** Larger gamma tracks drift faster at the cost of jumpier interval widths and smaller gamma lags smoothly; 0.01 to 0.05 is a sane starting range tuned against the realized coverage trace.
