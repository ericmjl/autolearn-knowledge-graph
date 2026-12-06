---
title: "calibration"
---

Calibration is the check and adjustment of an evaluator, judge, or decision model so its outputs match human labels or reality; it is rerun when the rubric, judge model, harness, mappings, or agent behavior changes.

**Type:** Concept  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "Calibration is the precondition, not a nice-to-have."
- [[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]] — "calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes"
- [[Evergreen Notes/ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]] — "calibration (rerun the same judgment 2-3 times; standard deviation above 0.5 on a 1-5 scale flags unreliable inputs)"
- [[Source Notes/notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow|Notes on: Continuous LLM Evaluation: A Practical Guide for Production Teams \| MLflow]] — "LLM judges need calibration against human labels before being trusted."
- [[Source Notes/notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Notes on: Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) \| Composo Blog]] — "absorb human corrections back into calibration"
- [[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]] — "calibration of predicted failure probabilities via Platt scaling"
- [[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]] — "The catch is calibration: a cascade only works if the cheap judge's errors cluster at middling confidence and not at high confidence."
- [[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]] — "Calibration is the ongoing process of checking your automated judge against that human-scored sample"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)"
- [[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]] — "Calibration against a versioned human-labeled set"
- [[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]] — "Calibration is a separate axis from F1"

## Relations

- contrasts with [[Entities/Metric/f1|F1]] — "Calibration is a separate axis from F1" ([[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]])
- depends on [[Entities/Concept/agent-behavior|agent behavior]] — "calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes" ([[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]])
- depends on [[Entities/Dataset/human-scored-sample|human-scored sample]] — "Calibration is the ongoing process of checking your automated judge against that human-scored sample" ([[Source Notes/notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Notes on: Who Watches the Judge? Calibrating LLM-as-a-Judge]])
- evaluated on [[Entities/Dataset/versioned-human-labeled-set|Versioned human-labeled set]] — "Calibration against a versioned human-labeled set, with false accepts and false rejects tracked separately, is the counterweight." ([[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]])
- measured by [[Entities/Metric/false-accepts|False accepts]] — "Calibration against a versioned human-labeled set, with false accepts and false rejects tracked separately, is the counterweight." ([[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]])
- measured by [[Entities/Metric/false-rejects|False rejects]] — "Calibration against a versioned human-labeled set, with false accepts and false rejects tracked separately, is the counterweight." ([[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]])
- measured by [[Entities/Metric/standard-deviation|Standard deviation]] — "calibration (rerun the same judgment 2-3 times; standard deviation above 0.5 on a 1-5 scale flags unreliable inputs)" ([[Evergreen Notes/ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]])
- part of [[Entities/Method/refresh-cycle|refresh cycle]] — "a repeatable refresh cycle (freeze a window, generate candidates, deduplicate, stratified labeling, re-run calibration, publish a new immutable version)" ([[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]])
- depended on by [[Entities/Method/cascade|cascade]] — "The catch is calibration: a cascade only works if the cheap judge's errors cluster at middling confidence and not at high confidence." ([[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]])
- depended on by [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "LLM judges need calibration against human labels before being trusted." ([[Source Notes/notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow|Notes on: Continuous LLM Evaluation: A Practical Guide for Production Teams \| MLflow]])
- depended on by [[Entities/Method/platt-scaling|Platt scaling]] — "apply Platt scaling only if calibration is poor" ([[Evergreen Notes/tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
