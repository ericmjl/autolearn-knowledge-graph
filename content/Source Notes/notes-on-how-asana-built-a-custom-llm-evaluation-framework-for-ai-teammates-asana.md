---
type: "source-note"
title: "Notes on: How Asana built a custom LLM evaluation framework for AI Teammates • Asana"
raw: "how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana"
url: "https://asana.com/inside-asana/custom-llm-evaluation-ai-teammates"
created_at: "2026-11-30T07:02:51Z"
updated_at: "2026-11-30T07:02:51Z"
created: "2026-11-30T07:02:51Z"
date: "2026-11-30"
---
- Archived full text: [[how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana|Full archived text, with credits]]
- Link: <https://asana.com/inside-asana/custom-llm-evaluation-ai-teammates>

## What it says

Asana builds custom, customer-feedback-driven benchmarks to choose models for each of up to seven distinct call types inside one agent execution, then grades with a four-stage pipeline (code-run evals, end-to-end benchmarks, roll-up analysis, internal dogfooding) that reports cost, latency, and correctness per call type. They also fix mistakes through prompts and context before holding a model accountable.

## Claims drawn from this source

- **A single AI Teammate execution fans out into up to seven distinct types of LLM calls.** Each call has its own prompt, job to be done and weighs the latency-cost-quality tradeoffs differently, so models are evaluated separately per execution type.
- **Model evaluation must cover a multidimensional tradeoff space, not a release page.** Latency (time to first token or tokens per second), cost per token (input or output, cache read or write), average tokens consumed (thinking or output), and response quality are all measured and compared; a model that excels at synthesizing a status report from dozens of tasks may be overkill and too slow for a simple knowledge lookup.
- **Code-run evals are the fast first line, covering a majority of use cases.** They create a sandbox, set up a specific scenario, call one component, and test the output with deterministic checks (did it create the right number of tasks?) and LLM-graded evaluations for non-deterministic results, producing summaries of cost, latency, and correctness.
- **End-to-end benchmarks run the full system multiple times and every result is verified by hand.** AI helps grade each output, but Asana verifies every result individually to build intuition for why a model made mistakes; execution history shows each action and the model's reasoning together.
- **Mistakes must be fixed with prompts and context before the model is held accountable.** Optimizations that worked for older models may not suit newer ones (some newer models are too eager to exceed scope), and provider defaults differ, so fair evaluation happens in tandem with prompt updates.
- **Benchmarks are built from customer feedback, user research, and dogfooding, not from vendor benchmarks.** Every written execution-level feedback piece is read by the team, AI Studio summarizes and categorizes feedback into themes, and beta user testing plus internal dogfooding shape four categories: instruction following, surfacing unknowns and crafting quality plans, project planning and management, and large context analysis.
- **Roll-up analysis and internal testing close the loop on model selection per call type.** Summaries of quality, cost, and latency tradeoffs per model configuration feed recommendations for which model to test in production for specific call types; internal dogfooding in real workflows surfaces bugs and edge cases that benchmarks alone cannot capture.
- **Benchmarks are living artifacts that must evolve with models, product, and use cases.** As models improve and the product evolves, benchmarks are made harder and rerun against previous models; the process is designed to be iterative and repeatable.

## Entities mentioned

- [[Entities/Concept/feedback|feedback]] (Concept)
- [[Entities/Method/code-run-evals|code-run evals]] (Method)
- [[Entities/Method/end-to-end-benchmarks|End-to-end benchmarks]] (Method)
- [[Entities/Method/four-stage-pipeline|four-stage pipeline]] (Method)
- [[Entities/Method/internal-dogfooding|internal dogfooding]] (Method)
- [[Entities/Method/roll-up-analysis|Roll-up analysis]] (Method)
- [[Entities/Tool/ai-studio|AI Studio]] (Tool)
- [[Entities/Tool/ai-teammates|AI Teammates]] (Tool)
- [[Entities/Metric/correctness|correctness]] (Metric)
- [[Entities/Metric/cost|cost]] (Metric)
- [[Entities/Metric/latency|latency]] (Metric)
- [[Entities/Organization/asana|Asana]] (Organization)
