---
type: "source-note"
title: "Notes on: How to measure agentic workflow costs beyond token pricing"
raw: "how-to-measure-agentic-workflow-costs-beyond-token-pricing"
url: "https://prefactor.tech/blog/cost-measurement-for-agentic-workflows-versus-token-pricing-models"
created_at: "2026-12-30T13:01:50Z"
updated_at: "2026-12-30T13:01:50Z"
---

# Notes on: How to measure agentic workflow costs beyond token pricing

- Source: [[how-to-measure-agentic-workflow-costs-beyond-token-pricing]]
- Link: <https://prefactor.tech/blog/cost-measurement-for-agentic-workflows-versus-token-pricing-models>

## What it says

Matt Doughty argues that raw token pricing misses the cost drivers of agentic workflows: iteration count, model switching, planning horizon, and tool call overhead. Production cases show the same pattern, and the way to control spend is span-level instrumentation that attributes cost to behavior rather than raw consumption.

## Claims drawn from this source

- **Token prices fell 67% YoY while budgets still grew.** Token prices dropped 67% year-on-year between Q1 2025 and Q1 2026 (from $18.40 to $6.07 per million tokens), yet 73% of enterprises still exceeded their AI budgets over the same period.
- **An agent makes dozens of inference calls per task.** A single user querying a model once produces one inference call; an agent completing the same task may produce dozens, including planning steps, tool calls, self-correction loops, sub-agent delegations, and a final synthesis pass. Gartner predicts AI inference costs per agentic workflow will increase more than fivefold through 2028.
- **Iteration count drives cost per outcome.** A customer support agent resolving a single ticket might call the model six to ten times (context check, draft, tone validation, policy compliance, retry after a failed API call), and the full conversation history is included in every subsequent prompt. Cost per ticket is more direct than cost per token, and iteration count is the lever with the most direct effect on it.
- **Model routing drift hides cost increases.** Multi-agent orchestrators route planning tasks to a large frontier model and execution tasks to a cheaper one; a classifier that routes too many tasks to the expensive model or a fallback that triggers more often inflates costs without any visible quality change. LLM gateways record which model handled each call but not which task type triggered the switch.
- **Planning horizon is a prompt configuration choice.** Agents that plan over longer horizons (ten steps instead of three) consume more planning tokens and produce more downstream calls; planning depth is often a prompt configuration choice, not a model constraint, and is adjustable without any model change.
- **Tool call overhead compounds per run.** Every tool call adds tokens: the tool schema, arguments, and response. A RAG agent retrieving five document chunks per step across ten steps may add tens of thousands of tokens per run that appear nowhere in the task description.
- **Span-level instrumentation attributes cost to behavior.** Each discrete agent action (planning call, tool invocation, sub-agent delegation, retry) should produce a span with its own token count, model identifier, latency, and behavior label, the instrumentation layer OpenTelemetry was designed for. Prefactor wraps the SDK so each span carries the behavior label alongside the token count, making cost attribution a filter rather than a forensic reconstruction.
- **Three metrics: per-outcome cost, iteration efficiency, routing accuracy.** Per-outcome cost is total tokens across all spans for a completed task divided by successful outcomes; iteration efficiency is the ratio of task-completing runs to total runs weighted by token cost; model routing accuracy measures whether routing logic sends tasks to the designed model. Cost drift and quality drift often appear together, so cost metrics serve as an early signal for reliability problems.
- **Production cases scale the same mechanics.** Klarna's agent handled 2.3 million conversations in November 2025 (resolution time from 11 minutes to under 2). Morgan Stanley's DevGen.AI processed 9 million lines of legacy code by January 2026, saving 280,000 developer hours. Salesforce's Agentforce delivered 2.4 billion agentic work units by February 2026, with 1 million employee conversations per year at 75% resolution saving over 500,000 employee hours. General Mills assesses more than 5,000 daily shipments and realizes $20 million in savings.
- **Start with span-level tracing, not optimization.** Attach span-level tracing before trying to optimize anything; without labeled spans, cost data and quality data stay separate and neither tells you which agent behavior to change. Start with one agent type, measure per-outcome cost for two to four weeks, and compare it against the planning depth and iteration count distributions in that window.
