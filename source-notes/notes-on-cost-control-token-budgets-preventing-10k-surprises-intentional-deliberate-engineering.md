---
type: "source-note"
title: "Notes on: Cost Control & Token Budgets - Preventing $10K Surprises | Intentional / Deliberate / Engineering"
raw: "cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering"
url: "https://www.ketankhairnar.com/deep-dives/production-agents/04_cost_control_token_budgets/"
created_at: "2026-12-10T19:03:53Z"
updated_at: "2026-12-10T19:03:53Z"
---

# Notes on: Cost Control & Token Budgets - Preventing $10K Surprises | Intentional / Deliberate / Engineering

- Source: [[cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering]]
- Link: <https://www.ketankhairnar.com/deep-dives/production-agents/04_cost_control_token_budgets/>

## What it says

This essay covers cost control for production agents: token budgets, circuit breakers, model routing, cost tracking and max-step limits. Agents cost more than chains because they loop, accumulate context and retry, so a single task can run roughly 50x the price of a simple RAG query. The author traces every $10K bill back to one of three causes: an unbounded loop, a missing dedup key, or the wrong model for the task. Cost control is about making the bill predictable, not about being cheap.

## Claims drawn from this source

- **Agents are structurally more expensive than chains.** A simple RAG query costs about $0.01 while a comparable agent research task costs about $0.50, roughly 50x more. Loop count, context size and retry rate drive the cost, not the per-call price.
- **Every task needs a token budget with graceful shutdown.** Budget sizing guidelines range from 5,000 tokens for simple Q&A to 50,000 for document analysis, 100,000 for research tasks, 150,000 for code generation and 500,000 for complex workflows. Budgets start conservative and grow based on actual usage.
- **Parallel sub-agents break naïve budgets.** A coordinator fanning out workers that each check budget.remaining > N before committing lets all workers spend simultaneously, shattering the cap before any of them update the counter. The fix is atomic reserve-before-spend, via INCRBY against Redis or a durable execution framework's state, with rollback if the reservation would breach the cap.
- **Budgets cap spend and circuit breakers cap time.** An agent stuck in a fast loop can exhaust a generous budget in seconds. Loop detection works via max iterations, same-action repeats, progress tracking and wall-clock limits. You need both.
- **Model routing is the highest-leverage cost lever.** If 60% of tasks fit the small tier, the small tier saves about 90% on those tasks. Small models (Haiku/Mini-class) cover formatting, classification and simple Q&A; flagship models reserve for hard reasoning, code and long-horizon planning.
- **Pricing must be injected, never hardcoded.** Pricing tables go stale within a quarter. Production code should load pricing from a billing-API source of truth at startup and refresh hourly, never pin numbers into client code. There is no skip case for this rule.
- **Track five cost dimensions, alert on two.** Per-request, per-user, per-task-type, per-model and per-feature cost attribution provide the detail; per-request and per-user alerts are the load-bearing axes. Per-model and per-task-type tracking validate routing effectiveness.
- **Max-step limits are the catastrophic-stop; budgets are the proportional-stop.** Hard max-step and max-tool-call ceilings prevent catastrophic runaway while token budgets stop gradual overspend. force_completion should summarize partial progress, never return nothing.
