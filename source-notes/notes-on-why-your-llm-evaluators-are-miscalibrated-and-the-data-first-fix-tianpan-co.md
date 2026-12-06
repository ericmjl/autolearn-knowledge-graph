---
type: "source-note"
title: "Notes on: Why Your LLM Evaluators Are Miscalibrated — and the Data-First Fix - TianPan.co"
raw: "why-your-llm-evaluators-are-miscalibrated-and-the-data-first-fix-tianpan-co"
url: "https://tianpan.co/blog/2026/02/18/llm-evaluator-calibration-data-first-approach"
created_at: "2026-12-06T15:04:44Z"
updated_at: "2026-12-06T15:04:44Z"
---

# Notes on: Why Your LLM Evaluators Are Miscalibrated — and the Data-First Fix - TianPan.co

- Source: [[why-your-llm-evaluators-are-miscalibrated-and-the-data-first-fix-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/02/18/llm-evaluator-calibration-data-first-approach>

## What it says

The author argues that most teams build LLM evaluators in the wrong order: they write criteria first and read the data second, which produces an evaluator that grades what the team imagined the model does, not what it actually does. The fix is a data-first workflow: label 20-50 real model outputs pass or fail with no rubric, derive criteria from the observed failure modes, then validate against a held-out test set before trusting the evaluator unsupervised. Binary labels outperform multi-point scales for most production cases, small ensembles of specialized evaluators beat one general judge, and eval infrastructure (versioned datasets, re-validation on model change, agreement monitoring) needs continuous investment rather than one-time setup.

## Claims drawn from this source

- **Labeled data comes before evaluation criteria.** The data-first workflow starts with 20 to 50 real model outputs labeled pass or fail with no rubric, just gut judgment. The patterns that emerge after labeling become the foundation of the criteria.
- **Criteria-first evaluation mispredicts the model.** Criteria defined in isolation are either too abstract to apply consistently or too narrow to miss categories of failure that were never visible at definition time, and they reflect what the team wants the model to do rather than what it actually does.
- **A high raw agreement score hides the failure modes that matter.** Agreement of 75% means nothing without knowing which 25% the evaluator gets wrong; LLM evaluators fail systematically on ambiguous outputs, borderline hallucinations, and responses that are technically correct but practically useless.
- **Binary labels outperform multi-point scales.** Most of a reviewer's cognitive effort on a 5- or 7-point scale lands on the boundary between adjacent ratings, reducing throughput and introducing inconsistency; pass/fail labels eliminate that boundary problem and an F1 on binary predictions is more actionable than inter-rater correlation on a Likert scale.
- **Held-out validation catches dev-set overfitting.** Split the labeled dataset into a development set and a held-out test set, run the evaluator against dev, track precision, recall, F1 and Cohen's kappa, then validate against the test set once, cold. Even a 20-sample dev set can overfit the dev distribution, and the test set surfaces a different subset.
- **Specialized evaluators beat one general judge.** Decompose evaluation into independent dimensions such as factual accuracy, format compliance, and tone appropriateness, and run one fast, cheap evaluator per dimension (gpt-4o-mini or claude-3-haiku). When an evaluator fails, the failing dimension is known, and a single component can be replaced or retrained without disrupting the rest.
- **Eval infrastructure needs continuous investment.** Version the labeled datasets, add a new eval case from every production incident, re-validate the evaluator whenever the underlying model changes, and monitor agreement between human reviewers and the evaluator over time.
