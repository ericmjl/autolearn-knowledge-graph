---
type: "evergreen"
title: "Rate-of-change detection and staged response tiers catch quiet metric erosion"
created_at: "2026-12-18T06:13:51Z"
updated_at: "2026-12-18T06:13:51Z"
inputs: ["notes-on-when-kpis-quietly-erode-metric-drift-detection-patterns-and-investigator-recipes", "severity-tiered-alerts-and-multi-window-confirmation-stop-drift-alarm-fatigue"]
provenance_urls: ["https://glasaly.com/blog/when-kpis-quietly-erode-metric-drift-detection-patterns", "https://thecodeforge.io/ml-ai/model-monitoring-drift-detection/", "https://madhavrao.in/garden/drift-is-the-production-eval.html", "https://iris-eval.com/blog/self-calibrating-eval", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How do you pick the confirmation window length and severity bands so that drift alerts neither page on noise nor miss real drift?"]
---

# Rate-of-change detection and staged response tiers catch quiet metric erosion

Agent synthesis

Quiet metric erosion survives every week-over-week check, so detection must measure the rate of change in a rolling baseline rather than a single comparison. According to [[notes-on-when-kpis-quietly-erode-metric-drift-detection-patterns-and-investigator-recipes|the Glasaly drift source]], overlapping windows (days 1-30 baseline, days 8-37, days 15-44) yield a coefficient of variation per window, with CV under 5% stable, 5-10% worth watching, and over 10% worth investigating, and the weighted baseline ((last 7 days x 0.4) + (days 8-30 x 0.3) + (days 31-90 x 0.2) + (same period last year x 0.1)) keeps recent data heavy without losing the seasonal anchor.

Three more mechanisms sit on top of that math: correlation confirmation (conversion rising alongside average order value, or support tickets alongside customer satisfaction, means real signal; a single metric drifting alone means data quality checks first), per-day alert frequency governance, and a four-phase investigator checklist. A logistics company that cut its daily alerts from 47 to 6 with progressive thresholds (first breach logs internally, second notifies the team lead, third escalates to the operations manager) dropped false positives 85% while catching the same number of real issues. Three consecutive periods outside the inner 1-sigma band (68% of values) often predict drift before it becomes critical, and the checklist fixes the order: data integrity in 5 minutes (missing records, collection completeness), segment decomposition in 10 minutes, external-factor correlation in 10 minutes, distribution analysis in 5 minutes.

[[severity-tiered-alerts-and-multi-window-confirmation-stop-drift-alarm-fatigue|The sampled note]] covers severity bands and multi-window confirmation; the detection math and governance here keep those bands honest. Read together, a CRITICAL page is only actionable when it follows a rate-of-change trajectory, a correlation check, and a holdout validation (see: [[severity-tiered-alerts-and-multi-window-confirmation-stop-drift-alarm-fatigue|severity-tiered alerts and multi-window confirmation]]). Start by computing CV per rolling window for the highest-volume KPI, alert on three consecutive inner-band breaches, and govern the page frequency with progressive thresholds.

## Where it comes from

- [[notes-on-when-kpis-quietly-erode-metric-drift-detection-patterns-and-investigator-recipes|When KPIs quietly erode: metric-drift detection patterns and investigator recipes]]

## What this builds on

- [[severity-tiered-alerts-and-multi-window-confirmation-stop-drift-alarm-fatigue|Severity-tiered alerts and multi-window confirmation stop drift alarm fatigue]]
