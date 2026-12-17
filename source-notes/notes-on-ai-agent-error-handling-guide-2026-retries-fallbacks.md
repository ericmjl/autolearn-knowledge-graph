---
type: "source-note"
title: "Notes on: AI Agent Error Handling Guide 2026: Retries & Fallbacks"
raw: "ai-agent-error-handling-guide-2026-retries-fallbacks"
url: "https://www.misar.blog/@synor/articles/ai-agent-error-handling"
created_at: "2026-12-17T08:02:47Z"
updated_at: "2026-12-17T08:02:47Z"
---

# Notes on: AI Agent Error Handling Guide 2026: Retries & Fallbacks

- Source: [[ai-agent-error-handling-guide-2026-retries-fallbacks]]
- Link: <https://www.misar.blog/@synor/articles/ai-agent-error-handling>

## What it says

The guide lays out four defense layers for production agents: retries with exponential backoff and jitter for transient errors (429s, 500s, 529s), nested per-step and per-task timeouts, fallback chains from primary model to backup to human, and hard loop guards with iteration and dollar caps. It frames every LLM/tool call as a network call that will fail (roughly 1-3% transient error rate), notes that a 20-step agent at 98% per-step success completes cleanly only about 67% of the time, and distinguishes transient from permanent errors: retrying a 401 or a 400 ten times just delays the alert. The source also gives concrete retry numbers (1s base, 60s cap, full jitter, 4-5 attempts for LLM calls, 2-3 for tools), the idempotency rule for side-effecting tools, a 50%-error-over-30-seconds circuit breaker, and schema validation with capped repair loops.

## Claims drawn from this source

- **Transient vs permanent errors decide whether a retry is legal.** Retries cover 429s, 500s, and 529s; permanent errors (400, 401, 413) should never be retried, since they fail identically every time and only delay alerting.
- **Retry pattern: exponential backoff with full jitter.** Base delay 1 second, cap at 60 seconds, 4-5 max retries for LLM calls, 2-3 for tools, and honor the Retry-After header when present. Full jitter avoids thundering-herd re-triggering of the rate limit.
- **Failure probability compounds across steps.** A 20-step agent at 98% per-step success completes cleanly only about 67% of the time (0.98^20); at 40 steps, about 45%.
- **Idempotency governs whether tool retries are safe.** Classify every tool as idempotent (read-only, retry-safe) or non-idempotent (side effects). Non-idempotent tools get idempotency keys (Stripe-style dedupe); without support, route ambiguous timeouts to a human or reconciliation job instead of auto-retrying.
- **Timeouts nest: per-step and per-task.** Per-step timeouts run 30-120 seconds, inside a per-task wall-clock budget (10-30 minutes). The task budget is a wall clock, not a sum; when it expires, emit a checkpoint (what was done, what remains) so the task can resume.
- **Circuit breakers handle systemic failures.** Track rolling error rate per provider/tool; past a threshold (commonly 50% errors over 30 seconds), open the breaker and cool down 30-60 seconds before probing with a single test request.
- **Loop guards cap iterations, duplicates, and cost.** Max 15-25 tool-call turns for most tasks, duplicate-action detection (same tool + same args 2-3 times forces re-plan), and a per-task dollar cost cap ($0.50-$5 for most interactive tasks).
- **Schema validation plus capped repair loops.** Validate structured outputs (Zod/Pydantic), repair on failure at 2-3 attempts max (~85% success on attempt one, ~95% cumulative by attempt two), and keep semantic checks (database ID existence) in the own validation layer since structured-output modes do not guarantee semantics.
