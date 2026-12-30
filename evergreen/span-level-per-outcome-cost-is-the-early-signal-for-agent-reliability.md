---
type: "evergreen"
title: "Span-level per-outcome cost is the early signal for agent reliability"
created_at: "2026-12-30T13:05:54Z"
updated_at: "2026-12-30T13:05:54Z"
inputs: ["notes-on-how-to-measure-agentic-workflow-costs-beyond-token-pricing", "agentic-workflows-trade-latency-and-cost-for-performance", "agentic-spend-is-engineered-not-priced-by-the-token"]
provenance_urls: ["https://prefactor.tech/blog/cost-measurement-for-agentic-workflows-versus-token-pricing-models", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans"]
refutation_status: "untested"
answers_questions: ["How does a team decide whether an agentic workflow is paying for itself in latency and tokens, and what signals trigger a stall?"]
---

# Span-level per-outcome cost is the early signal for agent reliability

Agent synthesis

Span-level per-outcome cost is the early signal for agent reliability: cost drift arrives before quality drift, so per-outcome cost, iteration efficiency, and model routing accuracy are the three metrics that matter once spans are in place.

Each discrete agent action produces a span with its own token count, model identifier, latency, and behavior label, the instrumentation layer OpenTelemetry was designed for. In [[notes-on-how-to-measure-agentic-workflow-costs-beyond-token-pricing|the Prefactor source]], a degrading agent retries more, escalates more, and consumes more tokens per outcome, so a quality score without a cost dimension misses the feedback loop. Token prices fell 67% year-on-year between Q1 2025 and Q1 2026 (from $18.40 to $6.07 per million tokens) while 73% of enterprises overshot budgets over the same period, the structural case for span-level attribution over aggregate billing.

[[agentic-workflows-trade-latency-and-cost-for-performance|The latency-and-cost evergreen]] frames the trade as a one-time exchange of latency and tokens for better performance. The span-level evidence shows the trade repeats on every run. A customer support agent resolving a single ticket calls the model six to ten times, and each iteration compounds because the full conversation history rides in every subsequent prompt. Iteration efficiency, the ratio of task-completing runs to total runs weighted by token cost, is the ratio to watch: a 75% three-step pass rate against a 25% six-step retry tail gives a predictable cost curve, while a drift in that ratio is the surprise. Klarna's agent handled 2.3 million conversations in November 2025, taking resolution time from 11 minutes to under 2; Morgan Stanley's DevGen.AI processed 9 million lines of legacy code by January 2026, saving 280,000 developer hours; Salesforce's Agentforce delivered 2.4 billion agentic work units by February 2026, with 1 million employee conversations a year at 75% resolution saving over 500,000 hours; General Mills assesses more than 5,000 daily shipments and realizes $20 million in savings. Routing drift sits in the same blind spot: a task category meant for a small model that hits a large model 30% of the time costs measurable dollars with no visible quality change, and aggregate billing cannot surface it.

Start with span-level tracing on one agent type before optimizing anything, measure per-outcome cost for two to four weeks, and compare it against the planning depth and iteration count distributions in that window (see: [[agentic-spend-is-engineered-not-priced-by-the-token|agentic spend is engineered, not priced by the token]]).

## Where it comes from

- [[notes-on-how-to-measure-agentic-workflow-costs-beyond-token-pricing|How to measure agentic workflow costs beyond token pricing]]

## What this builds on

- [[agentic-workflows-trade-latency-and-cost-for-performance|Agentic workflows trade latency and cost for performance]]
- [[agentic-spend-is-engineered-not-priced-by-the-token|Agentic spend is engineered, not priced by the token]]
