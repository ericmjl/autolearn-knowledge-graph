---
type: "evergreen"
title: "Window horizons and a frozen baseline govern production drift gates"
created_at: "2026-12-31T00:05:20Z"
updated_at: "2026-12-31T00:05:20Z"
inputs: ["notes-on-building-a-knowledge-base-drift-monitoring-pipeline-for-production-ai-agents-armalo", "dual-baselines-and-sustained-deviation-gates-calibrate-agent-drift-alerts", "drift-detection-turns-launch-day-judge-honesty-into-a-continuous-statistical-gate"]
provenance_urls: ["https://armalo.ai/blog/knowledge-base-drift-monitoring-pipeline", "https://turingpulse.ai/blog/drift-detection-ai-agents", "https://madhavrao.in/garden/drift-is-the-production-eval.html", "https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://mbrenndoerfer.com/writing/quality-monitoring-drift-detection-regression-alerts-llm", "https://scorable.ai/post/llm-metrics-how-to-interpret-results", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4"]
refutation_status: "untested"
answers_questions: ["How should window size and baseline width be set for KS, CUSUM, and PSI checks on judge drift in production?"]
---

# Window horizons and a frozen baseline govern production drift gates

Agent synthesis

Window size and baseline width govern what a drift gate can see. Features aggregate at three horizons (1-hour for sudden shifts, 24-hour for daily patterns, 7-day for gradual drift), each window measured against a baseline built from the first 7-14 days of deployment.

In [[notes-on-building-a-knowledge-base-drift-monitoring-pipeline-for-production-ai-agents-armalo|the drift-pipeline source]], the baseline is stored in a versioned time-series database and replaced, not patched, when the agent's configuration changes. Frozen absolute comparisons run in parallel with the adaptive baseline (EWMA, half-life 7-14 days) so that gradual drift absorbed into the rolling baseline still surfaces: divergence from the three-month frozen baseline that the adaptive baseline hides is itself a drift signal.

In [[dual-baselines-and-sustained-deviation-gates-calibrate-agent-drift-alerts|the dual-baseline note]], the fixed baseline catches every change while the rolling 7-14 day baseline lets a 1% weekly degradation slip through, compounding to 12% in three months. In [[drift-detection-turns-launch-day-judge-honesty-into-a-continuous-statistical-gate|the launch-day note]], launch-day judge honesty becomes a continuous gate of KS, CUSUM, and PSI rather than a calendar re-score. The mechanics beneath both live in [[notes-on-building-a-knowledge-base-drift-monitoring-pipeline-for-production-ai-agents-armalo|the drift-pipeline source]]: decorrelation of autocorrelated samples (subsample every k-th event), Bonferroni correction across feature dimensions, PSI in 10 equal-frequency bins with domain-specific thresholds, CUSUM allowance at half the in-control standard deviation with a 4-5x-sigma decision threshold, and multi-signal confirmation before any high-severity alert.

Thresholds that worked at launch go stale. ROC analysis against historical user-impacting events, run after 30-60 days of operation, trades false positives against false negatives and favors low false-negative rates. False-positive rates above 40% in any 7-day window trigger recalibration.

Deploy the three horizons with the frozen three-month baseline beside the adaptive one, confirm high-severity alerts with at least two signals, and re-tune thresholds against historical events every 30-60 days.

## Where it comes from

- [[notes-on-building-a-knowledge-base-drift-monitoring-pipeline-for-production-ai-agents-armalo|Building a Knowledge Base Drift Monitoring Pipeline for Production AI Agents — Armalo]]

## What this builds on

- [[dual-baselines-and-sustained-deviation-gates-calibrate-agent-drift-alerts|Dual baselines and sustained-deviation gates calibrate agent drift alerts]]
- [[drift-detection-turns-launch-day-judge-honesty-into-a-continuous-statistical-gate|Drift detection turns launch-day judge honesty into a continuous statistical gate]]
