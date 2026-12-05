---
title: "Cohen's kappa"
---

Cohen's kappa is a chance-corrected agreement metric used to score judge reliability, reported alongside exact match and used for trust and rubric-revision thresholds.

**Type:** Metric  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]] — "Cohen's kappa tracked and alerted against a 0.6 bar"
- [[Evergreen Notes/claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]] — "chance-correct with Cohen's kappa"
- [[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]] — "On MT-Bench, the gap between raw agreement and Cohen's kappa runs 33.8 to 41.3 percentage points"
- [[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] — "report Cohen's kappa or Krippendorff's alpha alongside exact match"

## Relations

- contrasts with [[Entities/Metric/raw-agreement|Raw agreement]] — "the gap between raw agreement and Cohen's kappa runs 33.8 to 41.3 percentage points" ([[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]])
- part of [[Entities/Method/minimum-viable-validation-protocol|Minimum Viable Validation Protocol]] — "The recommended Minimum Viable Validation Protocol: chance-correct, swap positions, replicate, cross-validate, audit the paradox. Before deploying a judge: report Cohen's kappa or Krippendorff's alpha alongside exact match" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- contrasts with [[Entities/Metric/gwet-s-ac2|Gwet's AC2]] — "Agreement should use Gwet's AC2 or Spearman and Kendall rank correlations, not Cohen's kappa or Krippendorff's alpha" ([[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]])
- measures [[Entities/Method/monthly-calibration-run|monthly calibration run]] — "a monthly calibration run over a 200-to-500-trace human gold-set, Cohen's kappa tracked and alerted against a 0.6 bar" ([[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
