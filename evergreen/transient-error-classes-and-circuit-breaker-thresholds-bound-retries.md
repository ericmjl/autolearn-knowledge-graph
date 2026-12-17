---
type: "evergreen"
title: "Transient-error classes and circuit-breaker thresholds bound retries"
created_at: "2026-12-17T08:11:52Z"
updated_at: "2026-12-17T08:11:52Z"
inputs: ["notes-on-ai-agent-error-handling-guide-2026-retries-fallbacks", "classify-idempotency-and-error-class-before-a-retry-budget-can-bind"]
provenance_urls: ["https://www.misar.blog/@synor/articles/ai-agent-error-handling", "https://usqrd.com/insights/naive-retry-logic-production-agents-duplicate-side-effects", "https://tianpan.co/blog/2026/04/10/retry-storm-problem-agentic-systems", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["What error-class taxonomy and thresholds govern whether a retry is legal and when a 429 or 503 deserves a capped retry?"]
---

# Transient-error classes and circuit-breaker thresholds bound retries

Agent synthesis

Transient-error classes and circuit-breaker thresholds decide whether a retry is legal and bound its cost. According to [[notes-on-ai-agent-error-handling-guide-2026-retries-fallbacks|the error-handling guide]], failures split into transient classes (429, 500, 529) and permanent classes (400, 401, 413): retrying a permanent error ten times only delays the alert, while a transient error deserves backoff with full jitter, a 1-second base, a 60-second cap, 4-5 attempts for LLM calls, and 2-3 for tools, honoring the Retry-After header when present. A circuit breaker adds a second brake: track the rolling error rate per provider, open at 50% errors over 30 seconds, and cool down 30-60 seconds before a single probe request, because retrying every call five times through a 529 outage makes the outage worse.

The mechanism is compounding probability. According to [[notes-on-ai-agent-error-handling-guide-2026-retries-fallbacks|the error-handling guide]], a 20-step agent at 98% per-step success completes cleanly only about 67% of the time (0.98^20) and about 45% at 40 steps, so an unbudgeted chain of small failures collapses long-horizon work before any retry logic can react. In [[classify-idempotency-and-error-class-before-a-retry-budget-can-bind|the classify-before-budget evergreen]], the same logic runs at the classification layer: idempotency and error class decide whether a retry is legal at all, while the budget caps the spend only after the classification passes.

In [[notes-on-ai-agent-error-handling-guide-2026-retries-fallbacks|the error-handling guide]], the numbers that [[classify-idempotency-and-error-class-before-a-retry-budget-can-bind|the classify-before-budget evergreen]] leaves open are: full jitter with a 1s base and 60s cap, 4-5 attempts for LLM calls and 2-3 for tools, a 50%-over-30-seconds breaker, and loop-guard ceilings of 15-25 tool-call turns, dollar caps of $0.50-$5, and duplicate-action detection at 2-3 identical calls. The dead-letter queue in [[classify-idempotency-and-error-class-before-a-retry-budget-can-bind|the classify-before-budget evergreen]] catches what survives the classification gate, the budget gate, and the circuit breaker. Prefer the classification-first order when a budget binds: a budget that binds a permanent error is legal spend on a deterministic failure.

## Where it comes from

- [[notes-on-ai-agent-error-handling-guide-2026-retries-fallbacks|AI Agent Error Handling Guide 2026: Retries & Fallbacks]]

## What this builds on

- [[classify-idempotency-and-error-class-before-a-retry-budget-can-bind|Classify idempotency and error class before a retry budget can bind]]
