---
type: "evergreen"
title: "Agents underestimate their own token cost before execution"
created_at: "2026-11-26T12:02:05Z"
updated_at: "2026-11-26T12:02:05Z"
inputs: ["notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic", "agentic-workflows-trade-latency-and-cost-for-performance"]
provenance_urls: ["https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams measure and forecast token cost fluctuation for agentic workflows over time?"]
links: [{"to": "agentic-workflows-trade-latency-and-cost-for-performance", "rel": "extends", "why": "Note A builds on Note B's cost-side framing by adding a new measurement mechanism and scope: pre-execution estimates fail, costs are stochastic, and runtime caps are needed."}]
created: "2026-11-26T12:02:05Z"
date: "2026-11-26"
---
Agent synthesis

Agents systematically underestimate their own token cost before execution, so the latency-and-cost trade in agentic workflows is an unseen budget, not a planned exchange. The mechanism is self-prediction: the executing agent inspects the task, its tools, and its environment, then reports a token estimate. Empirically those estimates carry weak-to-moderate correlations with realized usage (max 0.39 for Sonnet 4.5 output tokens) and lean systematically low, with the bias worst exactly where agents spend most, on input tokens that balloon across rounds.

The agentic-workflows-trade-latency-and-cost-for-performance note frames the cost side as a real, rising burden against fixed human costs. The new measurement study adds the forecasting failure mode: runs on the same task differ up to 30x in total tokens, the most expensive run doubles the cheapest one, and overspending clusters in high-cost, low-accuracy runs with repeated file-view and modify actions. GPT-5 and GPT-5.2 stay near the efficient region (mild failure-subset increase), while Kimi-K2 and Claude Sonnet-4.5 burn over 1.5 million more tokens on the same tasks, even on tasks every model solves. Human labels do not close the gap: expert difficulty correlates only weakly with actual token cost (Kendall tau_b 0.32), and 6.7% of under-15-minute tasks cost more than the average hour-plus task.

Together, the notes show that the cost side of agentic workflows is not a one-time, knowable number; it is a wide, stochastic distribution that agents and humans both mis-read. The practical takeaway is to treat pre-execution estimates as a coarse triage signal for early budget alerts, not a precise invoice, and to enforce runtime budget caps rather than trust self-reports (see: agentic workflows trade latency and cost for performance).

## Where it comes from

- [[notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]]

## What this builds on

- [[agentic-workflows-trade-latency-and-cost-for-performance|Agentic workflows trade latency and cost for performance]]

## How it relates

- Extends [[agentic-workflows-trade-latency-and-cost-for-performance|Agentic workflows trade latency and cost for performance]]: Note A builds on Note B's cost-side framing by adding a new measurement mechanism and scope: pre-execution estimates fail, costs are stochastic, and runtime caps are needed.

## Referenced by

- Extended by [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]]: A builds on B’s forecasting-failure finding and adds the boundary-enforcement mechanism and per-task ceiling design.

## Entities mentioned

- [[Entities/Concept/agentic-workflows|agentic workflows]] (Concept)
- [[Entities/Concept/forecasting-failure-mode|forecasting failure mode]] (Concept)
- [[Entities/Concept/pre-execution-estimates|pre-execution estimates]] (Concept)
- [[Entities/Concept/runtime-budget-caps|runtime budget caps]] (Concept)
- [[Entities/Concept/self-prediction|self-prediction]] (Concept)
- [[Entities/Concept/token-cost|token cost]] (Concept)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/gpt-5|GPT-5]] (Tool)
- [[Entities/Tool/kimi-k2|Kimi-K2]] (Tool)
- [[Entities/Tool/sonnet-4.5|Sonnet 4.5]] (Tool)
- [[Entities/Metric/kendall-tau_b|Kendall tau_b]] (Metric)
- [[Entities/Paper/how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic-coding-tasks|How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]] (Paper)
