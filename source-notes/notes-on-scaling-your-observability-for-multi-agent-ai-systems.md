---
type: "source-note"
title: "Notes on: Scaling your observability for multi-agent AI systems"
raw: "scaling-your-observability-for-multi-agent-ai-systems"
url: "https://blog.sentry.io/scaling-observability-for-multi-agent-ai-systems/"
created_at: "2026-12-31T02:02:40Z"
updated_at: "2026-12-31T02:02:40Z"
---

# Notes on: Scaling your observability for multi-agent AI systems

- Source: [[scaling-your-observability-for-multi-agent-ai-systems]]
- Link: <https://blog.sentry.io/scaling-observability-for-multi-agent-ai-systems/>

## What it says

A Sentry article on observability for multi-agent systems explains why traditional tracing breaks down when agents orchestrate agents. A single user action can trigger a planner agent, three tool-call agents, a validation agent, and a write agent, and errors often do not surface as exceptions: a bad output from a sub-agent can propagate as context corruption while the orchestrator thinks it succeeded. The article describes the primitives that work: trace continuity across every agent handoff (the trace ID follows the task through the chain), per-agent span attribution (latency, token usage, model version, prompt hash, and output signal per agent, not rolled up), failure-mode differentiation (timeout, bad tool output, context overflow, model refusal, downstream hallucination are separate problems), task-level cost and token attribution by transaction, user, and feature, and nested span trees showing agent relationships. Sentry auto-instruments major frameworks in Python and Node, captures prompt/response content by default (recordInputs and recordOutputs both default to true), and manual instrumentation takes about 10 lines per span type using gen_ai.* span conventions; Seer can surface likely degradation sources in a five-agent trace. The practical starting point: instrument the orchestrator first, with the top-level task as a transaction and each agent call as a child span.

## Claims drawn from this source

- **Trace continuity follows the task across every agent handoff.** The trace ID needs to follow the task through every agent invocation, not restart at each boundary, so you can see the full tree: who called what, in what order, with what inputs and outputs.
- **Per-agent span attribution beats top-level latency rollups.** Latency, token usage, model version, prompt hash, and output signal should be attributable to each agent individually. Knowing an orchestrator took 4.2 seconds says almost nothing; knowing it waited 3.8 seconds on a retrieval sub-agent returning low-confidence results says where to go.
- **Failure modes need differentiated handling, not lumped into 'AI errors'.** Agent timeout, bad tool call output, context window overflow, model refusal, and hallucination downstream of a technically valid response are completely different problems with completely different fixes. Grouping them as 'AI errors' is operationally useless.
- **Cost attribution happens per transaction, user, and feature, not at end-of-month.** A task that spawned six agents and consumed 40K tokens is different from one that consumed 4K, and that needs to be visible at query time broken down per transaction, per user, and per feature.
- **Sentry auto-instruments agents in Python and Node.** For supported frameworks (OpenAI, Anthropic, Google GenAI, LangChain, LangGraph, Pydantic AI, OpenAI Agents SDK, Vercel AI SDK), install the SDK and enable tracing; manual instrumentation takes about 10 lines of code per span type using gen_ai.* span conventions such as gen_ai.invoke_agent, gen_ai.execute_tool, and gen_ai.request.
- **Prompt and response content are captured by default.** All AI integrations capture prompt and response content by default because recordInputs and recordOutputs both default to true; teams with sensitive prompts or responses should set both to false before production.
- **Instrument the orchestrator first and let partial visibility stand in for full.** Get the top-level task as a transaction with each agent call as a child span. Even partial visibility is better than none when triaging a production degradation at 2am.
