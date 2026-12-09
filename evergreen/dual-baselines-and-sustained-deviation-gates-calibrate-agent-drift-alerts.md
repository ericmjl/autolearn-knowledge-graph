---
type: "evergreen"
title: "Dual baselines and sustained-deviation gates calibrate agent drift alerts"
created_at: "2026-12-09T09:09:09Z"
updated_at: "2026-12-09T09:09:09Z"
inputs: ["notes-on-drift-detection-for-ai-agents-catching-behavioral-shifts-before-users-do", "production-drift-detection-inverts-the-eval-budget"]
provenance_urls: ["https://turingpulse.ai/blog/drift-detection-ai-agents", "https://madhavrao.in/garden/drift-is-the-production-eval.html", "https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How do you calibrate control-chart window sizes and thresholds when traffic is non-stationary and the baseline itself drifts?"]
---

# Dual baselines and sustained-deviation gates calibrate agent drift alerts

Agent synthesis

Drift calibration starts with the baseline, not the chart. [[production-drift-detection-inverts-the-eval-budget|The sampled drift note]] puts the statistical engine first: rolling scores on control charts, KS tests against baselines, and window sizes and thresholds calibrated deliberately. According to [[notes-on-drift-detection-for-ai-agents-catching-behavioral-shifts-before-users-do|the new source]], the same problem needs two baselines that fail in opposite directions.

According to [[notes-on-drift-detection-for-ai-agents-catching-behavioral-shifts-before-users-do|the new source]], the fixed baseline is a regression detector: run the agent against a verified-known-good input set, update the baseline only after a deliberate improvement verifies, and recalibrate every quarter. The rolling baseline is the anomaly detector: use the last 7 to 14 days, or 3 to 5 days when traffic is high enough to accumulate significant samples quickly. Fixed baselines catch every change, including intentional improvement, so teams that cannot manage the false-positive volume stop running them. Rolling baselines adapt to deliberate change, but a 1% weekly degradation slips through every weekly snapshot: after three months performance has degraded 12% while each individual week looks clean.

Alerting uses the same two clocks. Set the initial threshold at 2 standard deviations from the baseline mean, and require sustained deviation, for example KL divergence above threshold for three consecutive measurement windows, before an alert fires. Tune thresholds quarterly against alert-to-incident ratios, with at least 30% of alerts carrying an investigation past dismissal. A drift response playbook turns the alert into action: triage against the deployment log, classify the drift as model, data, behavioral, or configuration, assess severity, investigate root cause, remediate, and update the baseline. Automated remediation stays a mitigation, not a resolution, for example routing to a fallback tool when one tool's error rate exceeds 15% over a 30-minute window.

The synthesis is a cadence, not a config: detect, classify, mitigate, review weekly, and recalibrate quarterly. Start with three metrics: tool-selection distribution tracked as categorical KL divergence weekly, median tokens per task on a control chart daily, and output similarity against a fixed eval set weekly. A person or rotation owns the pipeline, a 30-minute weekly review classifies each shift as intentional, investigated, or unresolved, and quarterly recalibration refreshes the fixed eval set, adjusts thresholds, and archives stale baselines.

## Where it comes from

- [[notes-on-drift-detection-for-ai-agents-catching-behavioral-shifts-before-users-do|Drift Detection for AI Agents: Catching Behavioral Shifts Before Users Do]]

## What this builds on

- [[production-drift-detection-inverts-the-eval-budget|Production drift detection inverts the eval budget]]
