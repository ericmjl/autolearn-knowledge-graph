---
type: "evergreen"
title: "Severity-tiered alerts and multi-window confirmation stop drift alarm fatigue"
created_at: "2026-12-11T20:15:30Z"
updated_at: "2026-12-11T20:15:30Z"
inputs: ["notes-on-drift-detection-covariate-drift-cost-a-fraud-model-dearly", "production-drift-detection-inverts-the-eval-budget"]
provenance_urls: ["https://thecodeforge.io/ml-ai/model-monitoring-drift-detection/", "https://madhavrao.in/garden/drift-is-the-production-eval.html", "https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How do you size KS-test and control-chart thresholds without drowning in alarms, and what triggers a rollback vs a threshold change?"]
---

# Severity-tiered alerts and multi-window confirmation stop drift alarm fatigue

Agent synthesis

Drift alerts stop drowning a team when they grade severity instead of firing a binary page: INFO for PSI from 0.1 to 0.2, WARNING from 0.2 to 0.3, and CRITICAL above 0.3, with the alert held across at least two consecutive windows before any page fires. The window comes first, the bands come second, and the confirmation count comes last. According to [[notes-on-drift-detection-covariate-drift-cost-a-fraud-model-dearly|the new drift source]], most alert fatigue comes from testing on too-small windows, so the choice of window sets the sensitivity: a daily window pages on noise, while a window sized to the time scale of the failure pages on the thing that matters. PSI carries the binned or categorical features, the KS test carries the continuous features with higher sensitivity to location shifts, and KL divergence stays for directionality when the sign of change matters.

According to [[production-drift-detection-inverts-the-eval-budget|the budget-inversion note]], online monitoring is the primary eval, with the offline suite gating the deploy. The tiered bands turn that watch into a decision rule instead of a page feed. INFO never pages; it logs. WARNING triggers investigation, not retraining. Only CRITICAL plus two or more consecutive windows plus a recent-holdout validation releases the retraining job, which draws on the latest thirty days of production data and must validate before it deploys. That is the rollback distinction: a rollback fires on a severity confirmed across windows and proven on a holdout, while a threshold change is calibration done on review, never a reaction to a single page. Binary yes/no drift is the mistake named in [[notes-on-drift-detection-covariate-drift-cost-a-fraud-model-dearly|the new drift source]]: an alarm with no severity cannot tell you whether to watch, to investigate, or to roll back.

A CRITICAL alert that never re-confirms is a window problem, not a model problem. Start with the window, then the bands, then the confirmation count, and keep every rollback gated on a recent-holdout check that shows the retrain generalized. Offline suites still own the gate before the merge; the graded alert system owns the hours after the deploy.

## Where it comes from

- [[notes-on-drift-detection-covariate-drift-cost-a-fraud-model-dearly|Drift Detection — Covariate Drift Cost a Fraud Model Dearly]]

## What this builds on

- [[production-drift-detection-inverts-the-eval-budget|Production drift detection inverts the eval budget]]
