---
type: "evergreen"
title: "Production trace evaluation catches step-level failures behind correct answers"
created_at: "2026-12-26T08:09:49Z"
updated_at: "2026-12-26T08:09:49Z"
inputs: ["notes-on-mlflow-open-source-ai-platform-for-agents-llms-models", "trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs"]
provenance_urls: ["https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/traces/", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Can trace-level evaluation be applied cheaply on production traces, or does it require dedicated tooling?"]
---

# Production trace evaluation catches step-level failures behind correct answers

Agent synthesis

Production trace evaluation catches step-level failures behind correct answers and doubles as cheap offline evaluation. According to [[notes-on-mlflow-open-source-ai-platform-for-agents-llms-models|the MLflow source]], a scorer reads the complete trace, including spans, attributes, and outputs, so a judge can score the tool-call trajectory, sub-agent routing, and retrieved-document recall rather than the final answer alone. Traces can be generated once and re-used across multiple evaluation runs, which cuts computation and LLM costs.

In [[trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs|the trace-level evaluation note]], the last turn is judged against the whole history, because a fabricated prior turn composes into a plausible final answer. In the same note, trajectory evaluation asks whether the right tools were selected and whether the conversation achieved the goal, and it pays off when step order or selection matters.

The production workflow, per [[notes-on-mlflow-open-source-ai-platform-for-agents-llms-models|the MLflow source]], annotates traces with ground truth, searches and retrieves them with time-range and experiment filters, defines built-in or custom scorers, and runs mlflow.genai.evaluate so results log as a new run with per-trace scores and rationales. Generate the trace collection once, re-use it across evaluation runs, and keep the weekly review loop tied to the new run's per-trace drilldowns instead of re-running the app on every check.

## Where it comes from

- [[notes-on-mlflow-open-source-ai-platform-for-agents-llms-models|MLflow — Open Source AI Platform for Agents, LLMs & Models]]

## What this builds on

- [[trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs|Trace-level evaluation is the only check that catches lucky-correct agent runs]]
