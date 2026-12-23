---
type: "evergreen"
title: "A shared ceiling leaks unless each sub-agent thread tracks its own spend"
created_at: "2026-12-23T15:11:07Z"
updated_at: "2026-12-23T15:11:07Z"
inputs: ["notes-on-context-window-economics-and-budgeting-engineersofai-technical-education-for-ai-engineers", "runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling"]
provenance_urls: ["https://engineersofai.com/docs/agentic-ai/context-engineering/context-window-economics-and-budgeting", "https://lenvanderhof.com/en/blog/agent-runtime-budget/", "https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["When a sub-agent delegates to other agents sharing one per-task budget ceiling, does the ceiling actually hold, or does retrying in one layer leak cost past it?"]
---

# A shared ceiling leaks unless each sub-agent thread tracks its own spend

Agent synthesis

A shared per-task ceiling does not hold on its own once a coordinator delegates, because sub-agent spend never reaches the coordinator's own usage field. In [[notes-on-context-window-economics-and-budgeting-engineersofai-technical-education-for-ai-engineers|the EngineersOfAI lesson]], a coordinator spawning three subagents with 15-20 tool calls each spends four context windows, not one, and a dashboard summing only the coordinator's usage understates the session cost by several multiples. The new mechanism is per-thread tracking: one budget tracker per active thread, rolled up into a session total, so the visible spend matches the real spend.

The mechanism is invisibility plus lineage. A subagent's context, cache lineage and cost profile are all its own, and caches are scoped per model, so a subagent on a cheaper model pays the full write cost on its first call as if it were a brand-new session even when the coordinator holds a warm cache of its own (see: [[notes-on-context-window-economics-and-budgeting-engineersofai-technical-education-for-ai-engineers|per-thread ledgers turn a shared ceiling into an authoritative contract]]). The subagent's result, not its raw transcript, should cross the boundary back: a 40,000-token working context should become a few hundred to a few thousand tokens of synthesized findings, or the coordinator's context balloons with content it could have avoided seeing.

Together with [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|the budget-ceiling note]], the boundary and the measurement point one way: the ceiling is the authoritative contract, and per-thread ledgers are the instrument that proves the contract holds. Segment cache hit rate by model version and tool-set version, budget each thread separately, and keep the subagent's result lean on the way back.

## Where it comes from

- [[notes-on-context-window-economics-and-budgeting-engineersofai-technical-education-for-ai-engineers|Context Window Economics and Budgeting | EngineersOfAI - Technical Education for AI Engineers]]

## What this builds on

- [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]]
