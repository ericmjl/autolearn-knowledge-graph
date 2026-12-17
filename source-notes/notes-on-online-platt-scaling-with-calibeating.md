---
type: "source-note"
title: "Notes on: Online Platt Scaling with Calibeating"
raw: "online-platt-scaling-with-calibeating"
url: "https://proceedings.mlr.press/v202/gupta23c.html"
created_at: "2026-12-17T12:02:40Z"
updated_at: "2026-12-17T12:02:40Z"
---

# Notes on: Online Platt Scaling with Calibeating

- Source: [[online-platt-scaling-with-calibeating]]
- Link: <https://proceedings.mlr.press/v202/gupta23c.html>

## What it says

The capture is abstract-level: the PMLR page for the ICML 2023 paper by Chirag Gupta and Aaditya Ramdas. The abstract presents Online Platt Scaling (OPS), an online post-hoc calibration method that combines Platt scaling with online logistic regression. OPS smoothly adapts between i.i.d. and non-i.i.d. settings with distribution drift. Where the best Platt scaling model is itself miscalibrated, the method is enhanced with calibeating. The resulting OPS+calibeating is guaranteed to be calibrated for adversarial outcome sequences, and the authors report empirical gains on synthetic and real-world datasets with and without distribution drifts, without hyperparameter tuning. The OPS ideas are also extended to the beta scaling method. No body prose or numbers beyond the abstract were captured, so no examples or quantitative results are attributed.

## Claims drawn from this source

- **OPS combines Platt scaling with online logistic regression.** The abstract presents Online Platt Scaling (OPS) as an online post-hoc calibration method combining the Platt scaling technique with online logistic regression.
- **OPS smoothly adapts between i.i.d. and non-i.i.d. settings with distribution drift.** The authors demonstrate that OPS smoothly adapts between i.i.d. and non-i.i.d. settings with distribution drift.
- **Calibeating hardens OPS when the best Platt model is itself miscalibrated.** In scenarios where the best Platt scaling model is itself miscalibrated, OPS is enhanced by incorporating a recently developed technique called calibeating to make it more robust.
- **OPS+calibeating is guaranteed calibrated for adversarial outcome sequences.** The authors state that the resulting OPS+calibeating method is guaranteed to be calibrated for adversarial outcome sequences.
- **OPS+calibeating works on synthetic and real-world datasets with and without drift, without hyperparameter tuning.** The authors empirically show it is effective on a range of synthetic and real-world datasets, with and without distribution drifts, achieving superior performance without hyperparameter tuning.
- **The OPS ideas extend to beta scaling.** The authors finally extend all OPS ideas to the beta scaling method.
