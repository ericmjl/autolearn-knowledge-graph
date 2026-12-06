---
title: "Platt scaling"
---

Platt scaling is a calibration technique used to calibrate predicted failure probabilities when calibration is poor; it can lose Brier while improving rule F1.

**Type:** Method  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]] — "calibration of predicted failure probabilities via Platt scaling"
- [[Source Notes/notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|Notes on: TASR: Training-Free Adaptive Stopping for Iterative Retrieval]] — "while Platt scaling loses Brier (0.197) yet wins rule F1 by 0.41"
- [[Evergreen Notes/static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human|Static eval thresholds decay; self-calibrating eval recommends adjustments for human approval]] — "the starting bar is set offline: minimum precision and recall requirements, stratified cross-validation, calibration checks, and Platt scaling only when calibration is poor"
- [[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]] — "calibration checks, and Platt scaling when calibration is poor"
- [[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]] — "apply Platt scaling only if calibration is poor"

## Relations

- contrasts with [[Entities/Method/isotonic|isotonic]] — "Global isotonic wins Brier (0.192 vs 0.195) but loses rule F1 by 1.1, while Platt scaling loses Brier (0.197) yet wins rule F1 by 0.41" ([[Source Notes/notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|Notes on: TASR: Training-Free Adaptive Stopping for Iterative Retrieval]])
- depends on [[Entities/Concept/calibration|calibration]] — "apply Platt scaling only if calibration is poor" ([[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]])
- part of [[Entities/Concept/starting-bar|starting bar]] — "the starting bar is set offline: minimum precision and recall requirements, stratified cross-validation, calibration checks, and Platt scaling only when calibration is poor" ([[Evergreen Notes/static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human|Static eval thresholds decay; self-calibrating eval recommends adjustments for human approval]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
