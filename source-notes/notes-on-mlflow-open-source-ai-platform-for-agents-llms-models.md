---
type: "source-note"
title: "Notes on: MLflow — Open Source AI Platform for Agents, LLMs & Models"
raw: "mlflow-open-source-ai-platform-for-agents-llms-models"
url: "https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/traces/"
created_at: "2026-12-26T08:02:26Z"
updated_at: "2026-12-26T08:02:26Z"
---

# Notes on: MLflow — Open Source AI Platform for Agents, LLMs & Models

- Source: [[mlflow-open-source-ai-platform-for-agents-llms-models]]
- Link: <https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/traces/>

## What it says

MLflow documents how to evaluate production traces: traces capture the complete execution flow of an LLM application, so scoring them catches step-level failures that output-only checks miss. The workflow annotates traces with ground truth, searches and retrieves them with filters, defines built-in or custom scorers, and runs mlflow.genai.evaluate on the trace collection, with results logged as a new MLflow run and inspectable per trace in the UI. The same trick works for offline evaluation: traces can be generated once and reused across multiple evaluation runs to cut computation and LLM costs.

## Claims drawn from this source

- **Traces are the core data of MLflow.** Traces capture the complete execution flow of LLM applications, and evaluating traces is a powerful way to understand performance and get insights for quality improvement.
- **Trace evaluation reuses traces across runs.** Instead of running prediction on every evaluation run, traces can be generated at once and re-used for multiple evaluation runs, to reduce the computation and LLM costs.
- **The evaluation workflow has four phases.** Annotate traces with ground truth (optional), search and retrieve traces with filters for time range, experiment, or trace status, define scorers, and run evaluation and analyze results in the MLflow UI.
- **Scorers judge behavior, not just the final output.** Scorers have access to the complete MLflow traces, including spans, attributes, and outputs, so the agent's behavior can be evaluated precisely, such as the tool call trajectory, sub-agent routing, and retrieved document recall.
- **built-in scorers cover common criteria.** The docs show RetrievalGroundedness (output grounded in retrieved data), RelevanceToQuery (output relevant to the request), and Guidelines (custom LLM-judged criteria), with the default judge model openai:/gpt-4.1-mini and a model parameter to override it.
- **mlflow.genai.evaluate scores traces without a predict_fn.** The function automatically extracts inputs, outputs, and intermediate information from trace objects and uses them for scoring, so a predict_fn is not needed.
- **Ground truth is recorded via Assessments or APIs.** Annotate a trace in the MLflow UI via the Assessments button, or with mlflow.log_expectation() and mlflow.log_feedback(), and record end-user feedback from production with mlflow.log_feedback().
- **Results log as a new run with per-trace drilldown.** The MLflow UI creates a new Run and logs evaluation results; clicking each row opens the trace with the detailed score and rationale.
