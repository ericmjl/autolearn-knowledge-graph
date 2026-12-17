---
type: "evergreen"
title: "Online Platt scaling tracks the calibration map as drift moves"
created_at: "2026-12-17T12:12:52Z"
updated_at: "2026-12-17T12:12:52Z"
inputs: ["notes-on-online-platt-scaling-with-calibeating", "tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores"]
provenance_urls: ["https://proceedings.mlr.press/v202/gupta23c.html", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How does calibration drift under distribution shift, and when does Platt scaling stop helping?"]
---

# Online Platt scaling tracks the calibration map as drift moves

Agent synthesis

Calibration decays as the data drifts, and a Platt scale fitted on stale scores silently misleads. Online Platt Scaling (OPS) replaces the frozen map with an online logistic regression that refits the Platt parameters as the sequence unfolds, so the probability map tracks the live drift instead of a frozen baseline. Where the best Platt model is itself miscalibrated, calibeating pushes the estimate toward a central fit; OPS+calibeating is guaranteed calibrated for adversarial outcome sequences (see: [[notes-on-online-platt-scaling-with-calibeating|online recalibration survives non-i.i.d. streams]]).

According to [[notes-on-online-platt-scaling-with-calibeating|the OPS source]], the adaptation is smooth between i.i.d. and non-i.i.d. settings and measured on synthetic and real-world datasets with and without drift, without hyperparameter tuning, and the same idea extends to beta scaling. According to [[tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|the threshold-tuning evergreen]], the static pass runs once at setup: minimum precision and recall, threshold tuning on saved scores, a calibration check, and Platt scaling applied only when calibration is poor.

That is the gap the static pass leaves open. A one-time fit assumes the data stays put; a frozen scale against a shifted stream returns confident, wrong numbers with no signal of the lie, so the tracker, not the formula, becomes the maintenance product. The static pass gives the first fit; the online refit keeps the map honest after it ships. Run the threshold tuning and the Platt fit at setup, ship the online refit alongside, and recheck calibration on drift alerts instead of the calendar.

## Where it comes from

- [[notes-on-online-platt-scaling-with-calibeating|Online Platt Scaling with Calibeating]]

## What this builds on

- [[tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]]
