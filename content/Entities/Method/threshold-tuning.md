---
title: "threshold tuning"
---

Threshold tuning is a method for setting decision thresholds against real traces and outcomes; it cuts a frozen score and survives rare failures only when the calibration set oversamples them.

**Type:** Method  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Source Notes/notes-on-autorefine-auto-calibrating-code-judges-from-workflow-outcomesthanks-these-authors|Notes on: AutoRefine: Auto-Calibrating Code Judges from Workflow OutcomesThanks: *These authors contributed equally to this work]] — "beyond what threshold tuning achieves"
- [[Evergreen Notes/recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]] — "A recalibrated judge survives the rare-failure problem that threshold tuning cannot"
- [[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]] — "Threshold tuning survives rare failures only when the calibration set oversamples them"
- [[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]] — "threshold tuning against real traces"

## Relations

- depends on [[Entities/Dataset/calibration-set|calibration set]] — "Threshold tuning survives rare failures only when the calibration set oversamples them" ([[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]])
- improved on by [[Entities/Concept/recalibrated-judge|Recalibrated judge]] — "A recalibrated judge survives the rare-failure problem that threshold tuning cannot" ([[Evergreen Notes/recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]])
- improved on by [[Entities/Concept/rubric-judge|rubric judge]] — "calibration raised the rubric judge from pi 0.36 to 0.60, beyond what threshold tuning achieves" ([[Source Notes/notes-on-autorefine-auto-calibrating-code-judges-from-workflow-outcomesthanks-these-authors|Notes on: AutoRefine: Auto-Calibrating Code Judges from Workflow OutcomesThanks: *These authors contributed equally to this work]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
