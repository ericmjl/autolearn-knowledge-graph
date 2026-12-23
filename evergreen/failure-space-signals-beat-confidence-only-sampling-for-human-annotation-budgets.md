---
type: "evergreen"
title: "Failure-space signals beat confidence-only sampling for human annotation budgets"
created_at: "2026-12-23T12:08:30Z"
updated_at: "2026-12-23T12:08:30Z"
inputs: ["notes-on-human-anchored-factuality-evaluation-with-strategic-annotation", "strategic-sampling-blends-random-uncertainty-and-failure-queues"]
provenance_urls: ["https://arxiv.org/html/2609.00494v1", "https://thingsithinkithink.blog/posts/2025/01-23-llm-evals-lesson-7-interfaces-for-human-review/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How does a weekly human-review budget of ~100 traces interact with automatic re-generation of the sampling batch daily, and what happens when judge disagreement exceeds the budget?"]
---

# Failure-space signals beat confidence-only sampling for human annotation budgets

Agent synthesis

Spending a tight human-review budget on low-confidence traces alone wastes labels on confident-but-wrong judge verdicts. In [[notes-on-human-anchored-factuality-evaluation-with-strategic-annotation|the FSA source]], failure-space analysis converts four signal families (judge-output artifacts, evidence and reference quality, task and input strata, answer-rubric alignment) into a residual-risk score, and Active Statistical Inference turns that score into inclusion probabilities, with uniform mixing of tau 0.40 on AutoFA and tau 0.55 on RAGTruth, to concentrate labels where the judge is likely to disagree with humans. Reported effective-sample-size gains reach 40.3% on AutoFA and 27.1% on RAGTruth, against 17.0% and 22.6% for confidence-only ASI and 13.3% and 11.3% for uniform ASI; on AutoFA, one feature (ref-support-strength) beats the all-features model (+40.5% vs +24.7% ESS), partial-verification records carry a 2.58x lift against 1.29x for time-sensitive queries, and on RAGTruth low self-confidence lands at 2.24x. Judge-predicted factual accuracy is biased below the human target (AutoFA 13.3 points low, RAGTruth judge at 55.6% versus human 86.2%), so only the human-corrected ASI estimate carries near-nominal coverage. The budget decision stays operational: a small uniformly sampled audit stream tests whether residuals remain concentrated where the policy predicts, and when that breaks, mixing rises or the policy reverts to uniform while recalibration labels are collected (see: [[strategic-sampling-blends-random-uncertainty-and-failure-queues|strategic sampling blends random, uncertainty, and failure queues]]). Spend labels on residual risk, not on confidence alone; refresh the policy when the audit stream trips; keep the uniform stream regardless.

## Where it comes from

- [[notes-on-human-anchored-factuality-evaluation-with-strategic-annotation|Human-Anchored Factuality Evaluation with Strategic Annotation]]

## What this builds on

- [[strategic-sampling-blends-random-uncertainty-and-failure-queues|Strategic sampling blends random, uncertainty, and failure queues]]
