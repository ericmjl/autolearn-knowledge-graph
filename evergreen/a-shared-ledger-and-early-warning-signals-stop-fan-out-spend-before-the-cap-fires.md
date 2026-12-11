---
type: "evergreen"
title: "A shared ledger and early warning signals stop fan-out spend before the cap fires"
created_at: "2026-12-11T04:09:39Z"
updated_at: "2026-12-11T04:09:39Z"
inputs: ["notes-on-ai-agent-api-cost-horror-story-2026-how-runaway-agents-burn-token-budgets", "atomic-reserve-before-spend-keeps-fan-out-agent-budgets-intact"]
provenance_urls: ["https://baeseokjae.github.io/posts/ai-agent-api-cost-horror-story-2026/", "https://www.ketankhairnar.com/deep-dives/production-agents/04_cost_control_token_budgets/", "https://lenvanderhof.com/en/blog/agent-runtime-budget/", "https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do token budgets interact with fan-out retries when the cap fires mid-run, and who should handle the partial-progress handoff?"]
---

# A shared ledger and early warning signals stop fan-out spend before the cap fires

Agent synthesis

A shared ledger and a machine-checkable early warning stop runaway fan-out spend before the cap fires. A per-agent budget lets a manager agent fan out across research, coding, QA and summarization sub-agents while each child tallies against its own counter, so the cohort burns through the budget while every local number looks healthy. A budget attached to the root workflow ID forces every child to spend against one ledger: when the researcher burns $2.35, the critic does not start, even though its own local budget is empty.

According to [[notes-on-ai-agent-api-cost-horror-story-2026-how-runaway-agents-burn-token-budgets|the cost source]], the failure unit moved from the request to the hour-long workflow, and the three repeatable failures are retry storms, context inflation and fan-out without accounting. The early warning is not total tokens but tokens per successful business event: a normal 9,000-token invoice suddenly costing 90,000 should page a human before the provider bill catches up. The accounting discipline underneath that warning comes from [[atomic-reserve-before-spend-keeps-fan-out-agent-budgets-intact|the reserve-before-spend evergreen]], which reserves tokens before the call and reconciles actual usage after the response.

The two mechanisms cover different moments. The early warning and the shared ledger catch the workflow before it spends; the atomic reservation keeps the spend honest once it starts. Provider budgets alone are worse than either, because they are soft thresholds that keep accepting requests after the limit, an outer fence rather than a kill switch. The stop signals come from [[notes-on-ai-agent-api-cost-horror-story-2026-how-runaway-agents-burn-token-budgets|the cost source]]: more than 8-12 turns for a normally 3-turn task, repeated equivalent tool calls after normalizing arguments, no new durable artifact after N turns, a token slope rising faster than expected, and fan-out beyond the configured branch factor. Start with a root-request ledger sized in dollars, check the warning map before each expensive step, and reserve-before-spend inside the ledger so every child spends against the same numbers.

## Where it comes from

- [[notes-on-ai-agent-api-cost-horror-story-2026-how-runaway-agents-burn-token-budgets|AI Agent API Cost Horror Story 2026: How Runaway Agents Burn Token Budgets]]

## What this builds on

- [[atomic-reserve-before-spend-keeps-fan-out-agent-budgets-intact|Atomic reserve-before-spend keeps fan-out agent budgets intact]]
