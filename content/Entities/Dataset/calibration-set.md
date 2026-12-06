---
title: "calibration set"
---

A calibration set is a frozen, human-labeled dataset used to validate and recalibrate an LLM-as-judge; its size depends on the label marginals.

**Type:** Dataset  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]] — "a drift loop that keeps the calibration set frozen and versioned"
- [[Evergreen Notes/judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]] — "Keep the calibration set frozen and versioned"
- [[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]] — "the team pulled the calibration set, relabeled 40 examples under the current rubric, and reran"
- [[Source Notes/notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Notes on: Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]] — "the human-labeled calibration set for an LLM-as-judge does not have a fixed size"
- [[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]] — "go back into the calibration set"
- [[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]] — "assemble a frozen human-labeled calibration set"
- [[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]] — "The judge's sensitivity q1 and specificity q0 are estimated from a calibration set where both the human label and the LLM judgment are observable"
- [[Source Notes/notes-on-llm-judge-calibration-measure-correct-and-report-mlflow|Notes on: LLM Judge Calibration: Measure, Correct and Report \| MLflow]] — "a deliberately built human-labeled calibration set"
- [[Source Notes/notes-on-llm-judge-groundedness-evaluation-calibration-protocol|Notes on: LLM Judge Groundedness Evaluation Calibration Protocol]] — "The calibration set should preserve naturally occurring cases and add one controlled answer-causal contradiction while retaining the original evidence."
- [[Source Notes/notes-on-your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite|Notes on: Your LLM Judge Is Untested Software. Gate It Like the Rest of the Suite.]] — "The author prescribes a calibration set of agent transcripts labeled with the same rubric CI will use"
- [[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]] — "only when the calibration set oversamples them"

## Relations

- part of [[Entities/Method/mvvp|MVVP]] — "The MLflow article lays out a minimum viable validation protocol (MVVP) for LLM judges: assemble a frozen human-labeled calibration set" ([[Source Notes/notes-on-fix-llm-judge-consistency-for-engineers-mvvp-mlflow-mlflow|Notes on: Fix LLM Judge Consistency for Engineers: MVVP + MLflow \| MLflow]])
- depended on by [[Entities/Concept/corrected-estimator|corrected estimator]] — "The judge's sensitivity q1 and specificity q0 are estimated from a calibration set where both the human label and the LLM judgment are observable; with the true values known, the corrected estimator is unbiased" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- depended on by [[Entities/Metric/sensitivity-q1|sensitivity q1]] — "The judge's sensitivity q1 and specificity q0 are estimated from a calibration set where both the human label and the LLM judgment are observable" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- depended on by [[Entities/Metric/specificity-q0|specificity q0]] — "The judge's sensitivity q1 and specificity q0 are estimated from a calibration set where both the human label and the LLM judgment are observable" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- depended on by [[Entities/Method/threshold-tuning|threshold tuning]] — "Threshold tuning survives rare failures only when the calibration set oversamples them" ([[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]])
- has part [[Entities/Concept/human-reviewer-corrections|human reviewer corrections]] — "Human reviewer corrections ('the eval said this was fine, it was not fine') go back into the calibration set" ([[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
