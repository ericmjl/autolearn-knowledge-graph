---
type: "source-note"
title: "Notes on: GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress"
raw: "github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt"
url: "https://github.com/paradime-io/dbt-llm-evals"
created_at: "2026-12-04T16:02:48Z"
updated_at: "2026-12-04T16:02:48Z"
created: "2026-12-04T16:02:48Z"
date: "2026-12-04"
---
- Archived full text: [[github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt|Full archived text, with credits]]
- Link: <https://github.com/paradime-io/dbt-llm-evals>

## What it says

dbt-llm-evals is a warehouse-native dbt package that evaluates LLM outputs inside the data warehouse with an LLM-as-a-Judge framework and drift monitoring. It auto-creates baselines (default 100 samples), versions them, and alerts on score drift using a stddev threshold over a recent lookback window, all with zero external API calls.

## Claims drawn from this source

- **dbt-llm-evals runs LLM evaluation inside the data warehouse.** The package evaluates AI-generated content directly in dbt projects using warehouse-native AI functions (Snowflake Cortex, BigQuery Vertex AI, Databricks AI Functions) with no external API calls or data egress.
- **It scores outputs with an LLM-as-a-Judge against baseline examples.** A judge model receives the original prompt, input data, and AI-generated output, compares against baseline examples of good outputs, and scores across criteria such as accuracy, relevance, tone, completeness and consistency on a 1-10 scale with detailed reasoning.
- **Baselines are created automatically and versioned.** On the first run with llm_evals enabled, the package detects no baseline exists and automatically creates one with 100 sample outputs (configurable); newer versions deactivate the old baseline (v1.0 becomes is_active: false), create the new one, and maintain full version history for auditing.
- **Drift alerts use a stddev threshold over a lookback window.** Drift detection is a built-in model queried for WARNING and ALERT drift_status, configured via llm_evals_drift_stddev_threshold (default 2) and llm_evals_drift_lookback_days (default 7).
- **Pass and warning thresholds gate quality.** The default llm_evals_pass_threshold is 7 (score >= 7 is pass) and llm_evals_warn_threshold is 5 (score 5-6 is warning), with model-level overrides and critical models able to sample 100% of outputs.
- **Sampling and batch size control cost.** Default llm_evals_sampling_rate is 0.1 (10% of outputs), adjustable per model (0.01 = 1% for cost control, 1.0 = 100% for critical models), with llm_evals_batch_size: 100 available to reduce cost.

## Entities mentioned

- [[Entities/Concept/baseline-examples|baseline examples]] (Concept)
- [[Entities/Concept/drift-monitoring|drift monitoring]] (Concept)
- [[Entities/Concept/llm_evals_pass_threshold|llm_evals_pass_threshold]] (Concept)
- [[Entities/Concept/llm_evals_sampling_rate|llm_evals_sampling_rate]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/bigquery-vertex-ai|BigQuery Vertex AI]] (Tool)
- [[Entities/Tool/databricks-ai-functions|Databricks AI Functions]] (Tool)
- [[Entities/Tool/dbt-llm-evals|dbt-llm-evals]] (Tool)
- [[Entities/Tool/snowflake-cortex|Snowflake Cortex]] (Tool)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
