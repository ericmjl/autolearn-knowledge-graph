---
type: "source-note"
title: "Notes on: Neo — Autonomous ML Engineer"
raw: "neo-autonomous-ml-engineer-c73a59"
url: "https://heyneo.com/blog/agent-memory-compressor"
created_at: "2026-12-28T08:02:57Z"
updated_at: "2026-12-28T08:02:57Z"
---

# Notes on: Neo — Autonomous ML Engineer

- Source: [[neo-autonomous-ml-engineer-c73a59]]
- Link: <https://heyneo.com/blog/agent-memory-compressor>

## What it says

Neo is an autonomous ML engineer that uses multi-step reasoning with a knowledge base and GPU sandbox to run hundreds of experiments and automatically select the best model. The page reports a 34.2% score on MLEBench in Aug 2025, ranked #1 against RD-Agent and AIDE, with 10x faster ML development and 75 competitions entered. It also describes a 4-step workflow (describe the task, add context, run for days, steer and promote), a closed-loop system in which an optimizer LLM writes prompts and reads failure summaries while a target LLM runs batches against synthetic data, and a JSON ledger that tracks every iteration until scores converge. The platform carries a permanent shutdown notice effective October 30, 2026.

## Claims drawn from this source

- **Neo runs hundreds of experiments and picks the best model automatically.** Neo uses multi-step reasoning with its extensive knowledge base and GPU sandbox to perform iterative ML experimentation, running 100s of experiments and automatically selecting the best model.
- **Neo holds the #1 MLEBench score with 10x faster ML development.** 34.2%, #1 Score on MLEBench in Aug 2025, #1 vs RD-Agent & AIDE on MLE-bench, 10x Faster ML development, as of August 2025, with 75 competitions entered.
- **Neo's 4-step workflow covers task description, context, long runs, and steering.** Every use case breaks into the same 4-step workflow: describe the task in natural language, add context (repo, data, connectors, constraints), let NEO run for days while it writes code and produces versioned artifacts, then steer it or test it out with replays, sweeps, and hardening before promoting the winning run to staging.
- **A closed-loop optimizer uses failure summaries and a JSON ledger to drive prompt iteration.** Neo describes an optimizer LLM that writes prompts and reads failure summaries, a target LLM that runs batches against synthetic data, and a JSON ledger that tracks every iteration until scores converge.
- **Neo evaluates models across 150+ real-world tasks.** An async LLM benchmarking platform that evaluates models from OpenAI, Anthropic, Google, and more across 150+ real-world tasks covering coding, reasoning, structured output, and long-context retrieval.
- **Neo shuts down permanently on October 30, 2026.** The page carries a platform shutdown notice: Neo will permanently shut down on October 30, 2026 at 11:59 PM PDT, subscription billing has stopped, and users can continue using existing credits until then.
