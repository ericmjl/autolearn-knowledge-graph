---
type: "evergreen"
title: "Structured gate rejections turn production failures into calibrated eval cases"
created_at: "2026-12-20T11:11:52Z"
updated_at: "2026-12-20T11:11:52Z"
inputs: ["notes-on-madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the", "eval-suites-stay-honest-when-production-failures-feed-back-into-them", "full-fidelity-tracing-turns-production-failures-into-their-cause"]
provenance_urls: ["https://dev.to/srijith/madrigals-failures-as-eval-suites-pattern-and-how-flow-already-provides-the-infrastructure-2oid", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://galileo.ai/blog/calibrate-llm-judge-human-annotations"]
refutation_status: "untested"
answers_questions: ["How do confirmed production failures feed back into eval suites, and what triggers the update?"]
---

# Structured gate rejections turn production failures into calibrated eval cases

Agent synthesis

A validation gate, not a trace read, is what turns a production failure into a calibrated eval case with a grading rubric attached. In [[notes-on-madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the|the Flow source]], a rejection arrives as structured JSON: the failing rule or schema, the field name, the computed totals, and, when AI Judge is enabled, per-criterion verdicts with confidence scores and reasoning. Every rejected run becomes a new test case instead of a raw error log, so the suite grows from what actually went wrong in production rather than from what someone imagined might break.

That structure fills the gap the feedback loop leaves open. In [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|the eval-suites note]], the loop reads traces, promotes confirmed failures into regression cases beside their passing counterparts, and reruns judge calibration on every rubric or model change, yet it never specifies what the failing record should look like. In [[notes-on-madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the|the Flow source]], the deterministic layer is the instrument: schema and business-rule checks run before the LLM judge fires, so the failures where the answer is obvious are filtered out of the dataset before grading. Per-criterion verdicts add actionable signal, since a repeated payment-terms-clause failure points at one prompt or retrieval fix instead of one undifferentiated bad output. Human overrides carry a third signal: a person who accepts something the AI rejected shows that a criterion is wrong or too strict.

The trace and the gate answer different questions. In [[full-fidelity-tracing-turns-production-failures-into-their-cause|the full-fidelity tracing note]], the trace pinpoints where quality, latency, or behavior broke down and delivers the confirmation that a production failure needs. In [[notes-on-madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the|the Flow source]], the rejection is written down with rule ids and computed values, so failure patterns aggregate across thousands of runs, 'the agent fails the amount > 0 rule 3% of the time' becomes a dashboard line, and the rejection rate per gate can be tracked across sprint cycles. The trace shows the reasoning chain; the gate shows whether the output met requirements and why it did not. Traces and validation solve different problems, and the ideal setup pipes the structured rejection into the eval dataset's reasoning tests.

Define a gate with the schema and business rules the agent's output must satisfy, add AI Judge criteria for the qualitative checks that cannot be expressed as rules, export rejected runs with their failure reasons into the eval dataset, watch the override rate against the judge verdict, and let rejection webhooks feed the suite the moment a run fails (see: [[full-fidelity-tracing-turns-production-failures-into-their-cause|the trace delivers the confirmation a production failure needs]]).

## Where it comes from

- [[notes-on-madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the|Madrigal's "Failures as Eval Suites" Pattern and How Flow Already Provides the Infrastructure]]

## What this builds on

- [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]]
- [[full-fidelity-tracing-turns-production-failures-into-their-cause|Full-fidelity tracing turns production failures into their cause]]
