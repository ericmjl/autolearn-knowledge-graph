---
type: "source-note"
title: "Notes on: Naive Retries Are Quietly Wrecking Your Production Agent"
raw: "naive-retries-are-quietly-wrecking-your-production-agent"
url: "https://usqrd.com/insights/naive-retry-logic-production-agents-duplicate-side-effects"
created_at: "2026-12-05T07:03:11Z"
updated_at: "2026-12-05T07:03:11Z"
created: "2026-12-05T07:03:11Z"
date: "2026-12-05"
---
- Archived full text: [[naive-retries-are-quietly-wrecking-your-production-agent|Full archived text, with credits]]
- Link: <https://usqrd.com/insights/naive-retry-logic-production-agents-duplicate-side-effects>

## What it says

Daniel Usvyat argues that naive retry logic, a try/except with a loop and a sleep copied from flaky-HTTP answers, fails exactly where agents mutate state. Timeouts are ambiguous, and retry-without-classification turns one failed action into duplicate charges, duplicate emails, or repeated webhook fires. The article lays out a tool-level classification (idempotent versus non-idempotent), an error-class check that backs off on 429 and 503 but refuses to retry 400, 422, schema rejections, or auth failures, four responses to four failure classes (retry, reprompt, escalate, fail loud), and three day-one guardrails: idempotency keys per logical operation, retry budgets instead of loops, and a dead-letter queue for failures that survive the budget. The article ends with two problems it cannot solve cleanly: the ambiguous timeout on a service with no dedupe or status-check endpoint, and deciding the retry budget itself, which it tunes from production traces and finds is usually far lower than the default of three.

## Claims drawn from this source

- **A blind retry on a non-idempotent tool call duplicates the side effect.** An agent calls create_charge; the charge succeeds but the response times out on the way back; the retry wrapper sees a timeout, assumes failure, and calls create_charge again. Two charges, one confused customer. The blast radius is never the LLM, it is the tool call that mutated something real and got run again.
- **A timeout tells you the response did not arrive, not that the work did not happen.** Timeouts are ambiguous by nature. Naive retry logic collapses that ambiguity into 'it failed, try again', which is exactly the interpretation that causes duplicate side effects.
- **Tool classification comes before any retry logic.** Idempotent operations produce the same result no matter how many times you run them, and can be retried freely. Non-idempotent operations mutate state cumulatively and need an idempotency key, or they are genuinely unsafe to retry, and the policy for them is: do not, escalate or fail loud. Unsure tools are treated as non-idempotent until proven otherwise.
- **Backoff is the right tool for transient contention and the wrong tool for systemic failures.** A 429 or a 503 is retryable. A 400, a 422, a schema rejection, and an auth failure will fail identically on retry, so retrying is pure waste. In one audit, an agent retried a tool call three times with backoff over a prompt that generated a malformed argument; the 400 failed deterministically and backoff turned an instant, loud, fixable prompt bug into a slow, expensive, silent one.
- **Four responses match four failure classes.** Retry for transient errors on safe-to-repeat operations; reprompt for bad model output on healthy infrastructure, with its own bounded budget separate from retries; escalate for irreversible actions or repeated failures past a threshold; fail loud when none of the above will help, and emit the error rather than swallow it.
- **Idempotency keys are generated once per logical operation, not per attempt.** Keys are client-generated tokens the downstream service uses to dedupe, so a retry with the same key is a no-op that returns the original result. A fresh key on retry defeats the entire point.
- **Retry budgets replace retry loops.** Cap total attempts per operation and total retries per request, count reprompts separately, and stop when the budget is exhausted by escalating or failing, never by retrying into infinity.
- **Failures that survive the budget go to a dead-letter queue with full context.** Park the failure with the inputs, the error class, and the attempt history so a human or batch process can resolve it. The DLQ is also the best source of real edge cases for the eval set.
- **The retry budget has no universal number.** Set it too low and you fail on genuinely transient blips; set it too high and you boost latency and cost on systemic bugs. Tune it from production traces: the distribution of attempts in which tasks actually succeed shows where the cliff is, and it is usually far lower than the default of three that everyone copies.

## Entities mentioned

- [[Entities/Concept/backoff|backoff]] (Concept)
- [[Entities/Concept/blind-retry|blind retry]] (Concept)
- [[Entities/Concept/day-one-guardrails|day-one guardrails]] (Concept)
- [[Entities/Concept/dead-letter-queue|dead-letter queue]] (Concept)
- [[Entities/Concept/eval-set|eval set]] (Concept)
- [[Entities/Concept/idempotency-key|idempotency key]] (Concept)
- [[Entities/Concept/naive-retries|Naive retries]] (Concept)
- [[Entities/Concept/naive-retry-logic|naive retry logic]] (Concept)
- [[Entities/Concept/non-idempotent-operations|non-idempotent operations]] (Concept)
- [[Entities/Concept/production-traces|production traces]] (Concept)
- [[Entities/Concept/retry|Retry]] (Concept)
- [[Entities/Concept/retry-budget|retry budget]] (Concept)
- [[Entities/Concept/retry-loops|retry loops]] (Concept)
- [[Entities/Concept/systemic-failures|systemic failures]] (Concept)
- [[Entities/Concept/timeout|timeout]] (Concept)
- [[Entities/Concept/tool-classification|tool classification]] (Concept)
- [[Entities/Concept/transient-contention|transient contention]] (Concept)
- [[Entities/Method/error-class-check|error-class check]] (Method)
- [[Entities/Method/escalate|escalate]] (Method)
- [[Entities/Method/fail-loud|fail loud]] (Method)
- [[Entities/Method/tool-level-classification|tool-level classification]] (Method)
- [[Entities/Tool/downstream-service|downstream service]] (Tool)
- [[Entities/Organization/usqrd.com|usqrd.com]] (Organization)
- [[Entities/Person/daniel-usvyat|Daniel Usvyat]] (Person)
