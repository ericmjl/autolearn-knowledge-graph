---
type: "evergreen"
title: "Outer-loop budgets and inner-loop verifiers make long-horizon failure actionable"
created_at: "2026-12-06T19:08:47Z"
updated_at: "2026-12-06T19:08:47Z"
inputs: ["notes-on-building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work", "retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop"]
provenance_urls: ["https://martinuke0.github.io/posts/2026-09-01-building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work/", "https://tianpan.co/blog/2026/04/10/retry-storm-problem-agentic-systems", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["How do failure classes (logic-local, infrastructure-local, systemic) map onto real tool categories, and which ones deserve human handoff?"]
---

# Outer-loop budgets and inner-loop verifiers make long-horizon failure actionable

Agent synthesis

Long-horizon agents need layered control from two loops: an outer loop that owns the plan, memory, and stop conditions, and an inner loop that proves each step with a concrete verifier. That two-loop shape, not a larger context window or a bigger attempt cap, is what turns a long run into a resumable state machine.

The outer loop owns the plan as an artifact on disk, with ordering, dependencies, and acceptance criteria per step. A bounded scratchpad holds the current plan and last verified state, an append-only episodic log records what actually happened and is never summarized, and a keyed facts store survives restarts. Stop conditions watch budget, wall-clock, and the goal check. The inner loop runs one step as a tight think-act-verify cycle, returning a status, evidence, and a next hint. The two loops fail in different ways: the inner loop fails narrow and fast, a bad tool call, a malformed argument, a hallucinated path, while the outer loop fails slow and structural, a plan that no longer matches reality, a step counter that drifts from the plan, contradicting parallel branches.

According to [[retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|the sampled retry-budgets note]], layered budgets beat a single counter: each tool carries maximum attempts, maximum total time, and maximum token spend enforced by the execution wrapper, while the agent carries a task-level failure budget that escalates to a human after five tool failures across different tools or past a dollar-denominated breaker. According to [[notes-on-building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work|the pi-agent source]], the architecture that makes those budgets actionable pairs per-step token caps and per-run dollar caps with a graceful stop-and-handoff instead of an abrupt kill, a same-signature retry rule that stops the run after three identical calls and asks for human input, hard loop-trap detection via per-tool-call signatures, and a tool surface that stays small and coarse with destructive operations wrapped behind an undo path. Failure classification from the [[retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|retry-budgets note]] maps cleanly onto the two loops: logic-local failures land in the inner loop as fast narrow retries, while infrastructure-local and systemic failures escalate to the outer loop as structural events that decide whether another attempt can help at all.

The synthesis is that the budget and the architecture are the same control plane. A max-attempt counter cannot see tokens, elapsed time, or systemic failure; the two-loop design makes the failure observable and the handoff explicit at plan boundaries rather than mid-loop. Track step success rate, plan completion rate, cost per completed goal, wall-clock to completion, and human interventions per run, per task type. Write the plan to disk with acceptance criteria, keep failures classified, and stop on the first of attempt cap, token spend, time, or the same-signature rule, handing off with the exact state instead of killing the run.

## Where it comes from

- [[notes-on-building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work|Building a pi-agent for Long-Horizon Tasks: Patterns That Actually Work]]

## What this builds on

- [[retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]]
