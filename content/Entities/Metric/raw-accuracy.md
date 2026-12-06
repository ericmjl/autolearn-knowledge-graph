---
title: "raw accuracy"
---

Raw accuracy is the plain percent agreement between a judge and the labels; it flatters a judge when one label dominates.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-llm-judge-calibration-measure-correct-and-report-mlflow|Notes on: LLM Judge Calibration: Measure, Correct and Report \| MLflow]] — "Use chance-corrected agreement, not raw accuracy"
- [[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]] — "chance-corrected kappa, not raw accuracy, is needed"

## Relations

- contrasts with [[Entities/Metric/chance-corrected-agreement|chance-corrected agreement]] — "Use chance-corrected agreement, not raw accuracy" ([[Source Notes/notes-on-llm-judge-calibration-measure-correct-and-report-mlflow|Notes on: LLM Judge Calibration: Measure, Correct and Report \| MLflow]])
- contrasts with [[Entities/Metric/chance-corrected-kappa|chance-corrected kappa]] — "chance-corrected kappa, not raw accuracy, is needed because raw agreement flatters a judge that always says good on a 95%-good set" ([[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
