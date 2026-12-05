---
title: "Cohen's kappa"
---

Cohen's kappa is a chance-corrected agreement metric used to calibrate and validate LLM judges, tracked against a threshold (around 0.6) rather than raw agreement.

**Type:** Metric  
**Mentioned in:** 9 notes

## Notes that mention it

- [[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]] — "Cohen's kappa tracked and alerted against a 0.6 bar"
- [[Evergreen Notes/claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]] — "chance-correct with Cohen's kappa"
- [[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]] — "On MT-Bench, the gap between raw agreement and Cohen's kappa runs 33.8 to 41.3 percentage points"
- [[Source Notes/notes-on-how-to-evaluate-an-ai-agent-before-production|Notes on: How to evaluate an AI agent before production]] — "Calibrate the judge with Cohen's kappa, not raw agreement."
- [[Source Notes/notes-on-llm-judge-calibration-measure-correct-and-report-mlflow|Notes on: LLM Judge Calibration: Measure, Correct and Report \| MLflow]] — "Cohen's kappa for two raters and Fleiss' kappa for three or more"
- [[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]] — "a monthly calibration cadence with Cohen's kappa"
- [[Source Notes/notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]] — "Cohen's Kappa and Krippendorff's Alpha misbehave in the skewed score distributions typical of production evals; Gwet's AC2 is more robust to that skew."
- [[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] — "report Cohen's kappa or Krippendorff's alpha alongside exact match"
- [[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]] — "The judge must be calibrated with Cohen's kappa against human labels"

## Relations

- contrasts with [[Entities/Metric/raw-agreement|Raw agreement]] — "the gap between raw agreement and Cohen's kappa runs 33.8 to 41.3 percentage points" ([[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]])
- part of [[Entities/Method/minimum-viable-validation-protocol|Minimum Viable Validation Protocol]] — "The recommended Minimum Viable Validation Protocol: chance-correct, swap positions, replicate, cross-validate, audit the paradox. Before deploying a judge: report Cohen's kappa or Krippendorff's alpha alongside exact match" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- contrasts with [[Entities/Metric/gwet-s-ac2|Gwet's AC2]] — "Agreement should use Gwet's AC2 or Spearman and Kendall rank correlations, not Cohen's kappa or Krippendorff's alpha" ([[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]])
- improved on by [[Entities/Metric/gwet-s-ac2|Gwet's AC2]] — "Cohen's Kappa and Krippendorff's Alpha misbehave in the skewed score distributions typical of production evals; Gwet's AC2 is more robust to that skew." ([[Source Notes/notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|Notes on: LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]])
- measures [[Entities/Concept/judge|judge]] — "The judge must be calibrated with Cohen's kappa against human labels" ([[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]])
- measures [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "running LLM-as-judge in production. A judge is not durable instrumentation: it needs a human-labeled gold-set, a monthly calibration cadence with Cohen's kappa" ([[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]])
- measures [[Entities/Method/monthly-calibration-run|monthly calibration run]] — "a monthly calibration run over a 200-to-500-trace human gold-set, Cohen's kappa tracked and alerted against a 0.6 bar" ([[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
