---
type: "source-note"
title: "Notes on: Neo — Autonomous ML Engineer"
raw: "neo-autonomous-ml-engineer"
url: "https://heyneo.com/blog/assert-drift"
created_at: "2026-12-25T21:06:12Z"
updated_at: "2026-12-25T21:06:12Z"
---

# Notes on: Neo — Autonomous ML Engineer

- Source: [[neo-autonomous-ml-engineer]]
- Link: <https://heyneo.com/blog/assert-drift>

## What it says

The fetched page is Neo's homepage, not the AssertDrift drift-detection article the URL names: it is the Neo promotional page for an autonomous ML-engineer platform, dated 2026-10-30, whose central mechanism is a closed-loop optimizer (an optimizer LLM writes prompts and reads failure summaries, a target LLM runs batches against synthetic data, and a JSON ledger tracks every iteration until scores converge) wrapped in an async benchmarking platform that evaluates OpenAI, Anthropic, Google, and other models across 150+ real-world tasks. The page also carries a permanent-shutdown notice for 2026-10-30 and a 4-step workflow (describe the task, add context, let Neo run for days producing versioned artifacts, then steer and test it out), plus benchmark claims: 34.2% for a #1 score on MLEBench in Aug 2025, 75 competitions entered, and 10x faster ML development. It does not document judge drift re-audit triggers or CI behavioral-snapshot diffing.

## Claims drawn from this source

- **Neo runs 100s of experiments and auto-selects the best model.** Neo uses multi-step reasoning with its extensive knowledge base and GPU sandbox to perform iterative ML experimentation, running 100s of experiments and automatically selecting the best model.
- **Neo claims 34.2% #1 on MLEBench in Aug 2025, 75 competitions, 10x faster ML development.** 34.2% is the #1 score on MLEBench in Aug 2025; 75 competitions entered; #1 vs RD-Agent and AIDE on MLE-bench; 10x faster ML development as of August 2025.
- **The four-step workflow: describe, context, run for days, steer.** Describe the task in natural language, add context for Neo to fit the plan to the hardware and conventions, let Neo run for days to write code, run long experiments, evaluate, and hand back versioned artifacts, then steer or test it out.
- **Async benchmarking across 150+ real-world tasks.** Neo is an async LLM benchmarking platform evaluating models from OpenAI, Anthropic, Google, and more across 150+ real-world tasks covering coding, reasoning, structured output, and long-context retrieval.
- **Closed-loop optimizer with JSON ledger.** The closed-loop system has an optimizer LLM that writes prompts and reads failure summaries, a target LLM that runs batches against synthetic data, and a JSON ledger that tracks every iteration until scores converge.
- **Replay, sweeps, failure-mode hardening, staging promotion.** After an iteration, replay on real scenarios, ask for sweeps, harden failure modes, and promote the winning run to staging when ready.
- **Platform shutdown notice 2026-10-30.** The landing page warns that Neo will permanently shut down on October 30, 2026, at 11:59 PM PDT, with subscription billing stopped.
