---
type: "evergreen"
title: "Classify idempotency and error class before a retry budget can bind"
created_at: "2026-12-05T07:06:00Z"
updated_at: "2026-12-05T07:06:00Z"
inputs: ["notes-on-naive-retries-are-quietly-wrecking-your-production-agent", "retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop"]
provenance_urls: ["https://usqrd.com/insights/naive-retry-logic-production-agents-duplicate-side-effects", "https://tianpan.co/blog/2026/04/10/retry-storm-problem-agentic-systems", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["What signals actually separate a logic-local failure from a systemic one in an agent loop, so a retry budget can stop instead of retrying?"]
created: "2026-12-05T07:06:00Z"
date: "2026-12-05"
---
Agent synthesis

Classify idempotency and error class before a retry budget can bind, because a budget only caps the spend while the classification decides whether the retry is legal at all. The mechanism runs in two gates. The first gate asks about the operation: idempotent reads and already-closed status sets can be retried freely, non-idempotent charges, sends, and increments need an idempotency key generated once per logical operation, and an operation with no dedupe support should never be retried, only escalated or failed loud. The second gate asks about the error: a 429 or a 503 is transient and worth a capped retry, while a 400, a 422, a schema rejection, or an auth failure fails identically on retry, and turning backoff into a latency amplifier just burns tokens for the same answer.

Usvyat's audit found an agent retrying a tool call three times with backoff over a prompt that generated a malformed argument, so a 400 arrived deterministically every time and backoff turned an instant, loud, fixable prompt bug into a slow, expensive, silent one. In the new source, the budget itself has no universal number: too tight fails genuinely transient blips, too loose boosts latency and cost on system-wide failures, and the right size comes from production traces, where the distribution of which attempts actually succeed shows where the cliff sits, usually far below the default of three that everyone copies. The layering from the sampled evergreen sits above this: each tool carries its own attempt, time, and token-spend budget in the execution wrapper, while the task carries a failure budget that escalates to a human after repeated failures across tools, so the first repetition decides what kind of failure this is and where it routes.

The dead-letter queue is the third piece the two together produce. Failures that survive the budget park with the inputs, the error class, and the attempt history, so a human or batch process can resolve them, and the queue doubles as the source of real edge cases for the eval set. A retry budget bounds the spend. The classification gate bounds the legality. The queue captures what neither could fix. (see: retry budgets, not just max attempt counts, bound an oracle-backed loop)

Stop at the first gate that fails. Classify every tool before writing retry logic, generate the idempotency key once per logical operation, refuse to back off a system-wide error, and tune the cap from production traces instead of copying the default of three.

## Where it comes from

- [[notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Naive Retries Are Quietly Wrecking Your Production Agent]]

## What this builds on

- [[retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]]

## Entities mentioned

- [[Entities/Concept/backoff|backoff]] (Concept)
- [[Entities/Concept/classification-gate|classification gate]] (Concept)
- [[Entities/Concept/dead-letter-queue|dead-letter queue]] (Concept)
- [[Entities/Concept/error-class|error class]] (Concept)
- [[Entities/Concept/eval-set|eval set]] (Concept)
- [[Entities/Concept/failure-budget|failure budget]] (Concept)
- [[Entities/Concept/idempotency-key|idempotency key]] (Concept)
- [[Entities/Concept/production-traces|production traces]] (Concept)
- [[Entities/Concept/retry-budget|retry budget]] (Concept)
- [[Entities/Tool/execution-wrapper|Execution wrapper]] (Tool)
- [[Entities/Person/usvyat|Usvyat]] (Person)
