---
title: "Analyzing AI Model Behavior in Production"
type: "raw-source"
url: "https://scorable.ai/post/analyzing-ai-model-behavior-in-production"
author: "Scorable, Ari Heljakka"
publication: "Scorable"
published: "2026-01-20"
archived: "2026-12-03T12:01:26Z"
created: "2026-12-03T12:01:26Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Scorable, Ari Heljakka  
> **Title:** Analyzing AI Model Behavior in Production  
> **Published in:** Scorable  
> **Date:** 2026-01-20  
> **Original:** <https://scorable.ai/post/analyzing-ai-model-behavior-in-production>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-analyzing-ai-model-behavior-in-production|Source note]]
Themes: [[Evals and agent quality]], [[Loop engineering]]
Why it was archived: What production-traffic signals should trigger a fresh human-labeled re-calibration sample for a judge, and how large should that sample be?

## Archived text

Updated: 2026-01-20 By: Ari Heljakka

Short answer

Analyzing AI model behavior in production is the discipline of treating model outputs as a continuous signal: instrumented at the trace level, decomposed into independent dimensions (correctness, faithfulness, latency, tool-call accuracy, refusal rate), scored on calibrated evaluators against versioned datasets, and monitored for drift as a first-class operational concern. The goal is not a leaderboard score; it is an evidence trail that ties every behavior change to a model version, prompt version, judge version, and dataset version, so regressions are reproducible and decisions are auditable.

Key facts

- Definition: A continuous practice of measuring how a deployed model behaves across multiple dimensions, with calibrated evaluators and versioned artifacts.
- When to use: Any deployed LLM system whose behavior must be tracked beyond uptime and cost metrics; especially anything with frequent prompt changes, model swaps, or high-stakes outputs.
- Limitations: Analysis is bounded by the dimensions you decided to measure; uninstrumented behavior is invisible. Drift detection depends on calibration discipline.
- Example: A team monitors faithfulness, tool-call accuracy, refusal rate, and latency at the dimension level; week-over-week drift alerts trigger root-cause analysis before users notice.

Key takeaways

- Behavior is not a single number. Decompose it into orthogonal dimensions and score each separately.
- The unit of analysis is a versioned tuple: model, prompt, judge, dataset, rubric. Without all five, results are unreproducible.
- Drift on any dimension is a first-class signal, not a metric to glance at quarterly.
- Production traces are inputs to evaluation, not just inputs to dashboards. Sampling them feeds the calibration loop.
- The analysis pipeline is infrastructure, not a side project. Treat it like any other CI/CD-gated system.

Definition

Analyzing AI model behavior in production is the structured practice of measuring, attributing, and reasoning about how a deployed model performs on the dimensions that matter to your task. It differs from raw observability in three ways.

- Decomposition. Behavior breaks into independent dimensions (faithfulness, tool-call accuracy, refusal correctness, latency, cost). Each scores separately so regressions on one are not masked by gains on another.
- Calibration. Every automated scorer is calibrated against human-labeled ground truth on a versioned probe set. Agreement against humans is itself a metric.
- Reproducibility. Every result is tied to the exact model version, prompt version, judge version, dataset version, and rubric version that produced it. Without that tuple, the result is unreproducible.

The output of analysis is not a dashboard; it is an evidence trail that supports decisions (deploy, roll back, recalibrate, revise the rubric).

When this matters

Analyzing behavior at this level of discipline earns its keep in several common situations.

- Frequent prompt or model changes. Every iteration introduces silent regressions. Without per-dimension analysis tied to versioned artifacts, regressions reach users before postmortems reach engineers.
- Multi-model or multi-provider deployments. Behavior comparison across models requires a substrate that is identical across runs; ad-hoc analysis cannot deliver that.
- High-stakes outputs. Healthcare, legal, financial, and consumer-visible content cannot ship on aggregate metrics alone. Per-dimension scoring with calibrated judges is the minimum bar.
- Agent systems with tool use. Span-level analysis (which tool, what arguments, did the result feed the next step correctly) catches failures the request-level view misses.
- Long-tail production traffic. Static benchmarks miss the long tail by construction. Only continuous analysis of live traffic catches edge cases that emerge after deployment.

How it works

A defensible production analysis pipeline has five components.

Component 1: Trace-level instrumentation

Every interaction emits a trace with enough detail to reconstruct what the model saw and what it produced. Useful traces include:

- Inputs, outputs, system prompt, retrieved documents, tool schemas.
- Intermediate reasoning steps, tool calls (with arguments), and tool results.
- Latency at the span level, token counts, cost.
- Model version, prompt version, feature flags, session and user identifiers (with appropriate access controls).

A standard tracing format (OpenTelemetry GenAI semantic conventions or compatible) is what makes the data portable across analysis tools. Traces are the substrate; everything else reads from them.

Component 2: Dimensional decomposition

Choose the independent dimensions that matter for your task. Common ones include:

- Faithfulness. Outputs trace back to source documents (for RAG) or tool results (for agents).
- Format compliance. Outputs parse as the expected schema; required fields present; banned phrases absent.
- Tool-call accuracy. Right tool, right arguments, result acted on.
- Refusal correctness. Refusals happen on the right inputs and not on the wrong ones; refusal-rate asymmetry is bounded.
- Tone and style. On-brand voice, no off-tone outputs.
- Latency. End-to-end and at the span level; p95 and p99.
- Cost. Per call, per user, per feature.

Each dimension is scored independently; double-counting (the same failure showing up in two dimensions) is the most common modeling error. Decompose first; aggregate later.

Component 3: Calibrated evaluators per dimension

Each dimension has at least one evaluator. Two implementations are common:

- Deterministic checks. Schema validation, regex, length, banned phrases, latency thresholds. Fast, reproducible, cheap. Run on 100 percent of traffic.
- LLM-as-judge scorers. Versioned judges with a rubric per dimension, calibrated against a human-labeled probe set. Run on a sampled fraction of traffic, biased toward anomalies.

Each evaluator outputs a normalized score (0 to 1) so dimensions compose into a scorecard. Each evaluator has its own version and a current agreement metric against humans (Matthews correlation for binary judgments, rank correlation for graded ones). A defensible threshold: do not let an evaluator drive an alert until its agreement crosses Matthews 0.6 or rank correlation 0.7.

Component 4: Drift detection on every dimension

The most actionable signal in production is week-over-week drift on a calibrated dimension. Track three drift types:

- Score drift. The average or distribution of a dimension's score moves over time. Investigate model updates, prompt changes, or distribution shifts in user behavior.
- Slice drift. A specific slice (a customer segment, a query type, a language) regresses while the aggregate stays flat. Decompose alerts by slice.
- Calibration drift. Agreement between the judge and humans on the calibration set decays. Triggers immediate recalibration; do not trust the dimension's scores until agreement is back above threshold.

Wire alerts to the on-call rotation. A drift alert without an owner is a metric without consequence.

Component 5: Versioned analysis records

Every analysis run records the exact tuple it scored under: model version, prompt version, judge version, dataset version, rubric version, timestamp. This is what makes the analysis reproducible.

When a regression appears, the tuple is what supports root-cause analysis. Did the model update? The prompt? The judge? The rubric? Without the tuple, every regression is a guess.

The records also feed downstream work: the rubric refresh schedule, the dataset expansion plan, the judge recalibration cycle.

Example

A team running a customer support assistant analyzes behavior across four dimensions: faithfulness, tool-call accuracy, refusal correctness, and tone.

Instrumentation. Every conversation emits OpenTelemetry spans. The trace captures inputs, system prompt, tool schemas, tool calls and results, and outputs. Volume: 18,000 conversations per day.

Evaluators. Deterministic schema check on 100 percent of traffic. Three LLM judges (faithfulness, tool-call, refusal) on 20 percent sampled traffic, biased toward anomalies. One tone judge on 5 percent traffic. All four judges have 80-example calibration sets; current agreement is Matthews 0.72, 0.68, 0.74, and 0.61 respectively.

Drift tracking. Weekly aggregation per dimension, per top-five customer slices, per top-five query categories. Calibration agreement is recomputed weekly against fresh labels.

Alert event. Faithfulness drops from 0.94 to 0.89 week-over-week on the largest customer slice. Investigation: a prompt change deployed three days earlier added a new instruction that the model interprets as encouragement to elaborate beyond the source. The tuple (model v5.2, prompt v7.3, judge v2.1, dataset v3, rubric v2) makes the regression reproducible in CI. The prompt is rolled back; faithfulness returns to 0.93 within a day.

Calibration event. Tone judge agreement decays from 0.61 to 0.52 after an upstream judge-model update. The team pulls the calibration set, relabels 40 examples under the current rubric, and reruns; agreement is 0.66. The judge resumes driving alerts.

The pipeline runs continuously. Every regression is a tuple change, every calibration shift is a tracked event, every dimension has an owner.

Limitations

- Uninstrumented behavior is invisible. The pipeline can only analyze what the traces capture. Coverage gaps (missing spans, dropped sessions, redacted fields) leave failure modes undetectable.
- Dimensional decomposition is a modeling choice. The right dimensions depend on the task; the wrong dimensions hide regressions that fall between them. Revisit the decomposition periodically.
- Judge drift is constant. Every upstream model update is a calibration event. Tracking agreement is not optional; it is a core operational metric.
- Per-evaluation cost scales with volume. Sampling, anomaly bias, and tiered evaluators (cheap deterministic checks first, judges only on what passes) keep cost bounded; running every judge on every trace usually does not.
- Privacy and access control. Traces contain user data. Sample with consent, redact PII before analysis, and apply the same access controls to analysis records that you apply to production data.

Evidence and sources

- OpenTelemetry GenAI semantic conventions for LLM tracing. opentelemetry.io
- BIG-bench: a collaborative benchmark for evaluating LLM capabilities. github.com/google/BIG-bench
- HELM: a holistic framework for evaluating language models. crfm.stanford.edu/helm

FAQ

How is this different from LLM observability? Observability answers "what happened" (traces, latency, cost, errors). Analysis answers "is the behavior correct, and how is it changing." The two compose: observability is the trace layer, analysis is the evaluator and drift-detection layer on top.

How many dimensions should I track? Three to seven is the usual range. Fewer leaves regressions hidden; more produces alert fatigue. Decompose by what fails differently in production; combine dimensions that always fail together.

How often should I refresh calibration sets? Whenever the underlying judge model changes, whenever the rubric changes, and on a fixed cadence (monthly is common). Calibration is a continuous maintenance cost; treat it as scheduled work.

Can I run analysis on a sampled fraction of traffic? Yes, for cost reasons. Bias the sample toward anomalies (user re-submissions, low judge scores, escalations) rather than uniform random; you get more signal per evaluated trace. Deterministic checks can usually run on 100 percent of traffic at near-zero cost.

What is the right alert threshold for drift? Depends on the dimension's typical week-over-week variance. A common heuristic: alert when the dimension moves by more than two standard deviations from the trailing 8-week mean, or when calibration agreement drops by more than 0.05.

Does the team need to build this from scratch? Often no; many of the components (tracing, anomaly sampling, calibrated judges, drift detection) are available as managed components. The discipline is in how they compose; the implementation can be assembled.
