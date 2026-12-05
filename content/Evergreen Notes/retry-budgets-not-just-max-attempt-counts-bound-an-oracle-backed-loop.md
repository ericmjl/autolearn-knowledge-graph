---
type: "evergreen"
title: "Retry budgets, not just max attempt counts, bound an oracle-backed loop"
created_at: "2026-12-05T06:05:59Z"
updated_at: "2026-12-05T06:05:59Z"
inputs: ["notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token", "self-verifying-agents-need-fast-oracle-backed-loops-not-just-stronger-models"]
provenance_urls: ["https://tianpan.co/blog/2026/04/10/retry-storm-problem-agentic-systems", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["How does an agent choose the max attempt count or give-up condition when the oracle keeps failing?"]
created: "2026-12-05T06:05:59Z"
date: "2026-12-05"
---
Agent synthesis

Retry budgets, not just max attempt counts, bound an oracle-backed loop, because a single counter cannot see the token spend, elapsed time, or systemic failure behind repeated misses. The mechanism is layered budgets enforced outside the model: each tool carries its own budget of maximum attempts, maximum total time, and maximum token spend, enforced in the execution wrapper, while the agent carries a task-level failure budget that escalates to a human or degrades gracefully after five tool failures across different tools or after retry spend passes a dollar-denominated breaker.

According to the retry-storm source note, the reason for the layering is cost amplification. A tool call that fails on attempt one re-sends the whole conversation context, prompt, prior messages, and tool call history, and uncontrolled loops produce 200x the cost of a single successful execution, which is why a payment agent hitting a flaky endpoint can burn $2 to save a $0.01 run. Per the sampled self-verifying agents note, the Kong flake-fixer loop is the same shape in concrete form: the orchestrator spawns fresh flake-fixers until the rerun streak is clean or a max attempt count is hit, then opens a PR for human review. That single cap is the weak point. It sees neither the tokens each fixer accumulated nor the cause-and-scope split that tells you whether another attempt can help at all.

The stop condition has three parts. The attempt cap comes from the sampled loop and stays one dimension of the budget. The wrapper owns the budget and returns a structured error rather than asking the model to stop. Failure classification drives the give-up: logic-local failures, like a malformed parameter, get at most two capped attempts, infrastructure-local failures get exponential backoff with jitter inside a small budget, systemic infrastructure failures get circuit breakers and fallback, and systemic logic failures are terminal and hand off to a human. The sampled loop's fresh-context-per-attempt discipline still applies, so each fixer carries fresh context while the budget persists across attempts and does not reset. (see: self-verifying agents need fast, oracle-backed loops, not just stronger models)

Start with one check the agent can run in a subsecond loop, allocate the failure budget up front, keep the check stable or streaked, and stop on the first of attempt cap, token spend, or time. Then hand off with the exact state, the cause, and the choice needed.

## Where it comes from

- [[notes-on-the-retry-storm-problem-in-agentic-systems-why-every-failed-tool-call-burns-your-token|The Retry Storm Problem in Agentic Systems: Why Every Failed Tool Call Burns Your Token Budget - TianPan.co]]

## What this builds on

- [[self-verifying-agents-need-fast-oracle-backed-loops-not-just-stronger-models|Self-verifying agents need fast, oracle-backed loops, not just stronger models]]

## Entities mentioned

- [[Entities/Concept/cost-amplification|Cost amplification]] (Concept)
- [[Entities/Concept/failure-classification|Failure classification]] (Concept)
- [[Entities/Concept/layered-budgets|Layered budgets]] (Concept)
- [[Entities/Concept/max-attempt-count|Max attempt count]] (Concept)
- [[Entities/Concept/oracle-backed-loop|Oracle-backed loop]] (Concept)
- [[Entities/Concept/retry-budget|retry budget]] (Concept)
- [[Entities/Concept/retry-storm-problem|Retry Storm Problem]] (Concept)
- [[Entities/Concept/self-verifying-agents|self-verifying agents]] (Concept)
- [[Entities/Method/exponential-backoff-with-jitter|Exponential backoff with jitter]] (Method)
- [[Entities/Method/fresh-context-per-attempt-discipline|Fresh-context-per-attempt discipline]] (Method)
- [[Entities/Method/kong-flake-fixer-loop|Kong flake-fixer loop]] (Method)
- [[Entities/Tool/execution-wrapper|Execution wrapper]] (Tool)
