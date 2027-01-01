---
type: "evergreen"
title: "Production trace sampling serves risk, not volume"
created_at: "2027-01-01T17:05:43Z"
updated_at: "2027-01-01T17:05:43Z"
inputs: ["notes-on-your-trace-sample-is-probably-hiding-the-incident-you-need", "agent-observability-is-a-lifecycle-not-a-dashboard"]
provenance_urls: ["https://qabattle.com/blog/production-agent-trace-evaluation-sampling", "https://mlflow.org/articles/agent-observability-patterns/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How should a production agent team decide which layers of observability (traces, evals, sampling) to build first, and what happens when the dashboard looks healthy while the agent answers wrong?"]
---

# Production trace sampling serves risk, not volume

Agent synthesis

Production trace sampling serves risk, not volume. A uniform sample answers what ordinary traffic looks like while release risk hides in rare tools, long conversations, handoffs, retries, guardrail blocks and new workflow versions, so the sample can look statistically tidy while erasing every case the QA team cares about. The mechanism splits sampling into three separate decisions: capture decides whether the trace exists, payload policy decides whether model and tool inputs and outputs are stored, and evaluation selection decides which available traces get graded. A grading filter cannot recover a run whose tracing was disabled, so those three decisions get made before the run starts.

According to [[notes-on-your-trace-sample-is-probably-hiding-the-incident-you-need|the new source]], the sampling rule needs an independent request log as a population ledger, recording a safe request ID, timestamp, workflow version, route, experiment cohort and coarse outcome, because the only count coming from the tracing system makes disabled or dropped traces invisible by definition. Deterministic bucketing gives reproducibility: hash a stable nonsecret identifier into a fixed range and include a configured portion of it, instead of relying on process-local randomness. Strata go around behaviors, not endpoints: tool choice, handoff path, conversation length band, retry state, guardrail result and deployment cohort, with matched successful examples retained in each critical failure stratum. Two architectures hold up: capture safe trace structure broadly with trace_include_sensitive_data=False and select the stratified grading set from it, or head-sample capture at higher volume and accept that some incidents will be limited to request logs.

Traces, evaluations and strategic sampling are the three layers in [[agent-observability-is-a-lifecycle-not-a-dashboard|the lifecycle note]]. Below that split sits a decision layer: what gets captured, what gets stored, what gets graded, and what the ledger says was eligible. A trace says what happened, an evaluation says whether it was good, and the ledger plus selection record say whether the sample can answer the incident question at all. When a dashboard reports healthy while an agent answers wrong, the sampler is the first suspect: the sample may simply not contain the failing path.

The audit is the honesty gate. Compare the population distribution and the selected distribution by route, workflow version, tool path and outcome, not by the overall sampling rate, and watch the timeline separately: a sample can match the day's route totals while missing an outage window. Separate export delay from join failure with three checkpoints: the population record, the exporter-side evidence and the evaluation manifest. Split the audit by policy version and deployment instance class, because aggregated counts hide partial rollout skew. Keep matched controls and provenance separate from probability samples, and report "no coverage" instead of converting missing evidence into a pass.

Keep the population ledger, policy version, inclusion decision, payload mode and grading selection together, and state the cost of every improvement next to the risk it buys down.

## Where it comes from

- [[notes-on-your-trace-sample-is-probably-hiding-the-incident-you-need|Your trace sample is probably hiding the incident you need]]

## What this builds on

- [[agent-observability-is-a-lifecycle-not-a-dashboard|Agent observability is a lifecycle, not a dashboard]]
