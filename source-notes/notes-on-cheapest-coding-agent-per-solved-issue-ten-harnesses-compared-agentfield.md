---
type: "source-note"
title: "Notes on: Cheapest coding agent per solved issue: ten harnesses compared | AgentField"
raw: "cheapest-coding-agent-per-solved-issue-ten-harnesses-compared-agentfield"
url: "https://agentfield.ai/benchmarks/coding-agent-cost-per-solved-issue"
created_at: "2026-12-16T22:02:36Z"
updated_at: "2026-12-16T22:02:36Z"
---

# Notes on: Cheapest coding agent per solved issue: ten harnesses compared | AgentField

- Source: [[cheapest-coding-agent-per-solved-issue-ten-harnesses-compared-agentfield]]
- Link: <https://agentfield.ai/benchmarks/coding-agent-cost-per-solved-issue>

## What it says

AgentField Engineering compared ten coding-agent harnesses on the full DeepSWE set (113 tasks) with the same model, deepseek/deepseek-v4-flash-0731 through OpenRouter, using the official verifiers at 0b9fabb with a 3-hour limit per task. CodeAF in senior-dev mode spent $24.73 for 62 solved tasks (39.9 cents per solved task), the lowest of the ten; mini-swe-agent paid 76.9 cents (1.9x), Codex CLI 82.8 cents (2.1x), and Claude Code $1.36 each (3.4x). The page separates cost per task from cost per solved task and argues the latter is the number that prices actual working code, because a failed attempt still costs money.

## Claims drawn from this source

- **CodeAF in senior-dev mode was the cheapest harness per solved task at 39.9 cents.** On DeepSWE with ten harnesses on DeepSeek V4 Flash, CodeAF spent $24.73 for 62 solved tasks, 39.9 cents per solve, the lowest of the ten.
- **Cost per task and cost per solved task are different measures.** An agent that gives up early looks cheap per task while producing little working code; dividing total spend by tasks solved prices each success with the failures it took to get there.
- **The model price was the same for every harness in the comparison.** Every harness ran deepseek/deepseek-v4-flash-0731 through OpenRouter, so what differs is how many tokens an agent spends before reaching a correct patch and how often it reaches one.
- **Claude Code was 3.4x more expensive per solved task than CodeAF on the same model.** Claude Code solved 16 tasks for $21.72 ($1.36 each), against CodeAF's 39.9 cents, on the same model, so the comparison measures the harness, not Claude Code with Claude models.
- **The comparison used the full DeepSWE set with official verifiers and per-task 3-hour limits.** The official verifiers at 0b9fabb ran with 3 hours per task; each harness had its own OpenRouter key, so the bills do not mix.
