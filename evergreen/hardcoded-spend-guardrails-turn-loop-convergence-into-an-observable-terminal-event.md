---
type: "evergreen"
title: "Hardcoded spend guardrails turn loop convergence into an observable terminal event"
created_at: "2026-12-26T02:09:49Z"
updated_at: "2026-12-26T02:09:49Z"
inputs: ["notes-on-agent-spend-guardrails-budgets-retries-and-loop-control", "loops-converge-only-on-re-represented-tasks-with-real-stop-conditions"]
provenance_urls: ["https://llmcfo.com/research/agent-spend-guardrails", "https://a16z.com/knowing-when-to-stop-the-art-of-making-a-loop-converge/", "https://blog.anthropic.com/building-effective-agents", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["How do budgeted-spend loops decide when returns plateau and stop, and where does progress-per-dollar visibility live?"]
---

# Hardcoded spend guardrails turn loop convergence into an observable terminal event

Agent synthesis

Hardcoded spend guardrails turn the loop's stop rule from a guess into an observable terminal event. In [[notes-on-agent-spend-guardrails-budgets-retries-and-loop-control|the spend-guardrails source]], a guardrail is a hardcoded, non-overrideable cap on the cost and complexity of one agent execution: max $0.50 per user request, max 10 model calls per task, at most two retries on transient failures. Per-request absolute ceilings ($0.25), step limits (max 8 steps per task), distinct retry budgets, an explicit escalation policy that lets larger models in only after cheap models exhaust their steps, and a per-workflow tool allowlist form the minimum checklist.

The cost problem is multiplication across a stacked path. One user task triggers planning, tool selection, web retrieval, function calls, retries, and synthesis; a small per-step cost compounds into a silent $5 multi-step loop. Failure modes cluster into five: retry storms, tool loops that re-call the same tool with tweaked parameters, escalation chains, session sprawl as context grows into every decision, and no budget ceiling at all. [[loops-converge-only-on-re-represented-tasks-with-real-stop-conditions|The convergence note]] frames this as the same pressure on the stopping rule: returns are logarithmic, doubling samples once moved web-agent success from 38.8% to 43.2% and then buy almost nothing.

The mechanism differs in where the plateau lives. [[loops-converge-only-on-re-represented-tasks-with-real-stop-conditions|The convergence note]] watches progress-per-dollar over a run, where one tested run spent $1.40 to take a score from 26 to 89 and then burned $2.84 for zero points. [[notes-on-agent-spend-guardrails-budgets-retries-and-loop-control|The spend-guardrails source]] makes plateau observable as an event: the tasks-terminated-by-budget-or-loop-limit metric is zero only when guardrails are too loose, and the escalation rate and actual-cost-vs-budgeted-cost tell the operator whether the cap is doing work. Together they say the stop rule belongs in infrastructure, not in taste: a cap makes the loop terminate at a known point, while the terminal-outcome metrics make the termination visible and tunable. Guardrails do not replace progress-per-dollar metering; they anchor it to a hard ceiling.

Set a per-request absolute budget and an iteration limit before the loop runs. Measure tasks terminated by budget or loop limits, escalation rate, and actual cost against the budgeted estimate over time. Watch the estimate itself: OpenAI cache-read tokens discount about 50% and Anthropic about 90%, so the cost formula must match reality. Treat a zero-termination rate as an alarm, not a success.

## Where it comes from

- [[notes-on-agent-spend-guardrails-budgets-retries-and-loop-control|Agent spend guardrails: budgets, retries, and loop control]]

## What this builds on

- [[loops-converge-only-on-re-represented-tasks-with-real-stop-conditions|Loops converge only on re-represented tasks with real stop conditions]]
