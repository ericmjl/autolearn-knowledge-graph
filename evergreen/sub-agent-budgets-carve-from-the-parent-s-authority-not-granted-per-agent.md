---
type: "evergreen"
title: "Sub-agent budgets carve from the parent's authority, not granted per agent"
created_at: "2026-12-12T04:13:36Z"
updated_at: "2026-12-12T04:13:36Z"
inputs: ["notes-on-agent-swarm-cost-control-hierarchical-budgets-for-agents", "runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling"]
provenance_urls: ["https://satgate.io/blog/agent-swarms-cost-governance", "https://lenvanderhof.com/en/blog/agent-runtime-budget/", "https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should a per-task budget ceiling be enforced when a task delegates to sub-agents that each run their own model and their own context?"]
---

# Sub-agent budgets carve from the parent's authority, not granted per agent

Agent synthesis

Per-task budget ceilings only hold when every sub-agent draw is carved out of the parent's authority, not granted side by side. One ceiling per task, drawn from by every retry, every fallback and every sub-agent, comes from [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|the budget-ceiling note]]. In [[notes-on-agent-swarm-cost-control-hierarchical-budgets-for-agents|the swarm source]], a coordinator spawning 5 sub-agents, each making 100 calls, each spawning 3 more specialists, turns one request into 2,000+ paid calls.

The mechanism is a delegation tree with scoped tokens. The coordinator holds the total budget, and each handoff carves a narrower allowance out of it: a research agent might get 100 credits against /api/search, a test agent 50 against /api/code/test, and the whole tree cannot exceed the parent's 500. Scope narrows at every level and never widens, so a research agent cannot call code execution tools. Revoking the coordinator's token denies governed requests across the tree at the policy check, with no need to track down individual agents.

The three existing controls each fail at this boundary. Provider-level per-agent keys do not share a ceiling and make key management combinatorial. Framework trackers observe spend after the call and cover only agents built with that framework. Rate limits count 100 req/min per agent and 800 req/min across the tree, and requests per minute is not dollars per minute. Enforcement at the gateway, the HTTP/MCP layer, works cross-framework and blocks costly calls before they execute.

Put the ceiling at the delegation edge rather than the API key or the framework: mint one parent token with a total budget, carve each sub-agent a narrower allowance with a narrower scope at handoff, and let one parent revocation kill the whole tree. (see: [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|runtime budget caps, not self-prediction]])

## Where it comes from

- [[notes-on-agent-swarm-cost-control-hierarchical-budgets-for-agents|Agent Swarm Cost Control: Hierarchical Budgets for Agents]]

## What this builds on

- [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]]
