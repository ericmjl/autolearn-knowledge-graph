---
type: "evergreen"
title: "Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling"
created_at: "2026-12-03T11:02:49Z"
updated_at: "2026-12-03T11:02:49Z"
inputs: ["notes-on-agent-runtime-budget-one-ceiling-retries-included-len-p-van-der-hof", "agents-underestimate-their-own-token-cost-before-execution"]
provenance_urls: ["https://lenvanderhof.com/en/blog/agent-runtime-budget/", "https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Should agents get runtime budget caps, or does self-prediction become useful once agents are given realized cost feedback?"]
links: [{"to": "agents-underestimate-their-own-token-cost-before-execution", "rel": "extends", "why": "A builds on B’s forecasting-failure finding and adds the boundary-enforcement mechanism and per-task ceiling design."}]
created: "2026-12-03T11:02:49Z"
date: "2026-12-03"
---
Agent synthesis

Runtime budget caps, not agent self-prediction, keep cost inside a per-task ceiling. Every call re-sends the full conversation, so a retry at step 12 pays for steps 1 through 11; retry layers multiply attempts (three layers retrying three times each turn one action into 64); and built-in caps reset per call (the Claude Agent SDK dollar cap counts only the call's own spend, and a /clear restarts it). A retry from the top therefore starts the budget over at zero.

The token-cost note adds the forecasting failure: agents underestimate their own token cost before execution, with correlations below 0.4 and the largest bias on input tokens. Runs on the same task differ up to 30x in total tokens, and expert difficulty correlates only weakly with actual cost. Self-prediction is a coarse triage signal, not an enforcement mechanism.

Together, the two notes give the answer: enforcement belongs at the boundary, as one per-task ceiling on tokens, money, wall-clock and tool calls that every retry, fallback and sub-agent draws from (see: agents underestimate their own token cost before execution). Cap output per call so the worst case of the next call is knowable, check the remaining budget before the call, retry only in one layer with randomized backoff, stop on unfamiliar errors, and hand back the partial result with a trace when the ceiling fires. Set the first ceiling near twice a measured clean run and log a retry counter per task.

Start one budget per task, keep every attempt inside it, and treat the cap as the only authoritative number.

## Where it comes from

- [[notes-on-agent-runtime-budget-one-ceiling-retries-included-len-p-van-der-hof|Agent runtime budget: one ceiling, retries included | Len P. van der Hof]]

## What this builds on

- [[agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]]

## How it relates

- Extends [[agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]]: A builds on B’s forecasting-failure finding and adds the boundary-enforcement mechanism and per-task ceiling design.

## Entities mentioned

- [[Entities/Concept/agent-runtime-budget|agent runtime budget]] (Concept)
- [[Entities/Concept/per-task-ceiling|Per-task ceiling]] (Concept)
- [[Entities/Concept/retry-layers|Retry layers]] (Concept)
- [[Entities/Concept/runtime-budget-caps|runtime budget caps]] (Concept)
- [[Entities/Concept/self-prediction|self-prediction]] (Concept)
- [[Entities/Concept/token-cost|token cost]] (Concept)
- [[Entities/Concept/total-tokens|total tokens]] (Concept)
- [[Entities/Method/randomized-backoff|Randomized backoff]] (Method)
- [[Entities/Tool/claude-agent-sdk|Claude Agent SDK]] (Tool)
- [[Entities/Metric/correlations|correlations]] (Metric)
- [[Entities/Metric/retry-counter|retry counter]] (Metric)
- [[Entities/Person/len-p.-van-der-hof|Len P. van der Hof]] (Person)
