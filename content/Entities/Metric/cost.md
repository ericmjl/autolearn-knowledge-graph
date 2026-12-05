---
title: "cost"
---

Cost is the expense measure used to compare models, routing and evals, reported per call, per 1,000 profiles, per 10,000 checks or per million answers.

**Type:** Metric  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|Eval-driven model routing keeps agents on the cost-accuracy frontier]] — "which lowers accuracy while raising cost"
- [[Source Notes/notes-on-ai-agents-that-matter-kapoor-stroebl-siegel-nadgir-narayanan|Notes on: AI Agents That Matter (Kapoor, Stroebl, Siegel, Nadgir, Narayanan)]] — "Joint cost-accuracy optimization reduces cost."
- [[Source Notes/notes-on-how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana|Notes on: How Asana built a custom LLM evaluation framework for AI Teammates • Asana]] — "reports cost, latency, and correctness per call type"
- [[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]] — "~4.5x cost of Perplexity"
- [[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]] — "for a downstream builder using an API, dollar cost relative to accuracy is the construct that matters"

## Relations

- measures [[Entities/Method/four-stage-pipeline|four-stage pipeline]] — "then grades with a four-stage pipeline (code-run evals, end-to-end benchmarks, roll-up analysis, internal dogfooding) that reports cost, latency, and correctness per call type" ([[Source Notes/notes-on-how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana|Notes on: How Asana built a custom LLM evaluation framework for AI Teammates • Asana]])
- measures [[Entities/Tool/gpt-4|GPT-4]] — "On the HumanEval coding benchmark, LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93" ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- measures [[Entities/Method/lats|LATS]] — "LATS (tree-search) scored 88.0% at a total cost of $134.50 per run" ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- measures [[Entities/Tool/openai-decisions|OpenAI Decisions]] — "finding OpenAI Decisions highest F1 at ~4.5x cost of Perplexity" ([[Source Notes/notes-on-how-to-use-decision-models-for-evals-hamel-s-blog|Notes on: How To Use Decision Models for Evals – Hamel’s Blog]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
