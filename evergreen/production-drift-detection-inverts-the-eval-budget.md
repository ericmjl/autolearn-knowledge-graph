---
type: "evergreen"
title: "Production drift detection inverts the eval budget"
created_at: "2026-12-08T05:09:15Z"
updated_at: "2026-12-08T05:09:15Z"
inputs: ["notes-on-drift-detection-is-the-production-eval-offline-suites-only-catch-what-you-predicted", "static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human", "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces"]
provenance_urls: ["https://madhavrao.in/garden/drift-is-the-production-eval.html", "https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How quickly can a system tell whether an eval failure is a real quality regression or a stale threshold?"]
---

# Production drift detection inverts the eval budget

Agent synthesis

Production drift detection inverts the eval budget: online monitoring is the primary eval, and the frozen offline suite is the supporting cast that gates what you predicted. Production systems rot along axes nobody predicted: prompt distribution drift as users change what they ask, response quality and hallucination drift as context accumulates and corpora age, and provider-side drift where behavior shifts behind an unchanged model ID, so an otherwise green suite misses a real regression.

The mechanism is statistical process control, according to [[notes-on-drift-detection-is-the-production-eval-offline-suites-only-catch-what-you-predicted|the drift-detection source]]. Rolling task-success and quality scores go on control charts, Shewhart for step changes and CUSUM or EWMA for the slow drifts that individual-point alarms miss. Input distributions get compared against baselines with KS tests, window sizes and thresholds get calibrated deliberately because the tradeoff between sensitivity and alarm fatigue is the whole point, and the analysis gets sliced, because "accuracy is flat overall" is compatible with "we broke everything for one customer segment". Sampled LLM-as-judge scoring, shadow mode for a new prompt or model, canary rollouts with metric gates, and automated rollback make the eval a control system running on the same clock as the failure.

According to [[static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human|the threshold note]], static thresholds decay silently in live traffic and self-calibration recommends adjustments for a human to approve; the statistical engine behind that recommendation, and the reason the approval stays human, comes from [[notes-on-drift-detection-is-the-production-eval-offline-suites-only-catch-what-you-predicted|the drift-detection source]]: an online judge is itself a model, noisy and biased toward fluency, and drifting with the system it watches. The same source keeps the offline suite in its one job, the pre-merge regression gate, because no drift alarm tells you the answer is wrong the way a curated test case does. According to [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|the judge-drift note]], per-query token counts, relevance scores per retrieved chunk, and p95 latency are the early warnings, because cost and efficiency drift often precedes quality drift. The synthesis is a budget shift with an approval gate: spend on online detection, hold the offline suite as the gate, and calibrate judge scores against human labels on a schedule.

Re-baseline thresholds from rolling distributions, keep a human approval gate on every change, and check one slice of traffic before trusting a flat aggregate.

## Where it comes from

- [[notes-on-drift-detection-is-the-production-eval-offline-suites-only-catch-what-you-predicted|Drift detection is the production eval — offline suites only catch what you predicted]]

## What this builds on

- [[static-eval-thresholds-decay-self-calibrating-eval-recommends-adjustments-for-human|Static eval thresholds decay; self-calibrating eval recommends adjustments for human approval]]
- [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]
