---
type: "evergreen"
title: "Atomic reserve-before-spend keeps fan-out agent budgets intact"
created_at: "2026-12-10T19:11:46Z"
updated_at: "2026-12-10T19:11:46Z"
inputs: ["notes-on-cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering", "runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling", "agents-underestimate-their-own-token-cost-before-execution"]
provenance_urls: ["https://www.ketankhairnar.com/deep-dives/production-agents/04_cost_control_token_budgets/", "https://lenvanderhof.com/en/blog/agent-runtime-budget/", "https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What concrete per-task budget-cap mechanisms do production agent frameworks implement, and do any SDKs enforce them automatically?"]
---

# Atomic reserve-before-spend keeps fan-out agent budgets intact

Agent synthesis

A per-task token budget holds only when the accounting is atomic. A coordinator that fans out parallel sub-agents, each checking the same shared counter before spending, shatters the cap before any worker writes back. Reserve tokens before the call, roll back the reservation if the cap would breach, and reconcile actual usage after the response.

The boundary ceiling comes from [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|the budget-cap evergreen]]: one per-task ceiling on tokens, money, wall-clock and tool calls, with every retry, fallback and sub-agent drawing from it. The atomic mechanism underneath that boundary comes from [[notes-on-cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering|the source note]]: a single counter in Redis or a durable execution framework's state, the rule that reserve before you spend, and a variance check after the response, where large variance signals a token-counting bug. Sizing comes from [[notes-on-cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering|the source note]]: roughly 5,000 tokens for simple Q&A, 50,000 for document analysis, 100,000 for research tasks, 150,000 for code generation and 500,000 for complex workflows.

The boundary ceiling and the atomic counter answer different questions. The ceiling says whether cost control is enforced at all. The atomic counter says whether it survives a fan-out burst. A boundary cap without atomic accounting loses to a fan-out storm. An atomic counter without a ceiling still spends unboundedly on a single call. An agent that reads a stale number and spends anyway is the failure mode that neither the boundary nor the counter catches alone.

Budgets cap spend and circuit breakers cap time and repetition. According to [[notes-on-cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering|the source note]], an agent stuck in a fast loop can burn a generous budget in seconds, which is why max iterations, same-action repeats, progress tracking and wall-clock limits sit next to the token cap. Max-step limits are the catastrophic-stop, token budgets are the proportional-stop. Together they turn an unbounded liability into a predictable line item (see: [[agents-underestimate-their-own-token-cost-before-execution|agents underestimate their own token cost before execution]]).

According to [[notes-on-cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering|the source note]], alert on rate-of-change rather than absolute spend: hourly cost above three times the average fires the investigation, not the daily hard stop alone. Define the ceiling at the boundary, make the counter atomic across fan-out, size the budget to the task class, and let the stop path hand back partial progress when the cap fires.

## Where it comes from

- [[notes-on-cost-control-token-budgets-preventing-10k-surprises-intentional-deliberate-engineering|Cost Control & Token Budgets - Preventing $10K Surprises | Intentional / Deliberate / Engineering]]

## What this builds on

- [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]]
- [[agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]]
