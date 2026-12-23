---
type: "source-note"
title: "Notes on: Human-Anchored Factuality Evaluation with Strategic Annotation"
raw: "human-anchored-factuality-evaluation-with-strategic-annotation"
url: "https://arxiv.org/html/2609.00494v1"
created_at: "2026-12-23T12:02:19Z"
updated_at: "2026-12-23T12:02:19Z"
---

# Notes on: Human-Anchored Factuality Evaluation with Strategic Annotation

- Source: [[human-anchored-factuality-evaluation-with-strategic-annotation]]
- Link: <https://arxiv.org/html/2609.00494v1>

## What it says

The authors frame reference-based factuality evaluation as a budgeted human-anchored inference problem: an LLM judge scores every item, a small selectively sampled subset receives human labels, and Active Statistical Inference combines both to recover the human-defined Factual Accuracy Rate with valid coverage. The policy design matters as much as the estimator: judge-human misalignment is structured, not uniformly random, so they introduce failure-space analysis (FSA) to derive signals from judge artifacts, evidence quality, task strata, and answer-rubric alignment, converting them into sampling probabilities. On an internal AutoFA system and the public RAGTruth benchmark, FSA-guided ASI improves effective sample size by 40.3% and 27.1% respectively over uniform sampling, while confidence-based sampling gains only 17.0% and 22.6%.

## Claims drawn from this source

- **Judge-predicted factuality is systematically biased.** On AutoFA the judge underestimates human FAR by 13.3 percentage points; on RAGTruth judge FAR is 55.6% versus a human FAR of 86.2%. Judge-predicted estimators have zero coverage on both datasets.
- **Judge disagreement is dominated by over-rejection.** On AutoFA, 90% of disagreements occur when the judge marks human-correct responses as false (43%) or unknown (46%), driven by evidence gaps and overly-strict verification. On RAGTruth, 94% of disagreements occur when the judge flags hallucinations humans do not annotate, mainly overly-literal grounding that penalizes valid paraphrases.
- **Residuals concentrate in observable strata.** Partial verification (at least one claim marked unknown) has 2.58x lift on AutoFA; time-sensitive queries 1.29x. On RAGTruth, low self-confidence has 2.24x lift and judge-flagged outputs 2.02x lift.
- **FSA-guided ASI beats uniform and confidence policies.** Aggregated across budgets, FSA ASI improves effective sample size by +40.3% on AutoFA and +27.1% on RAGTruth; uniform ASI gains +13.3% and +11.3%; confidence ASI gains +17.0% and +22.6%.
- **One well-chosen feature beats a feature set.** AutoFA ref-support-strength (Spearman 0.50 alone) outperforms the all-features model (+40.5% ESS vs +24.7%), and uniform mixing tau of 0.40 for AutoFA and 0.55 for RAGTruth stabilizes inverse-probability weights.
- **Uniform mixing and periodic recalibration are required in production.** A small uniformly sampled audit stream can test whether residuals remain concentrated where the policy predicts; if the relationship degrades it can increase uniform mixing, revert to Uniform ASI, and recalibrate with additional human annotation.
