---
type: "source-note"
title: "Notes on: Agent Swarm Cost Control: Hierarchical Budgets for Agents"
raw: "agent-swarm-cost-control-hierarchical-budgets-for-agents"
url: "https://satgate.io/blog/agent-swarms-cost-governance"
created_at: "2026-12-12T04:04:13Z"
updated_at: "2026-12-12T04:04:13Z"
---

# Notes on: Agent Swarm Cost Control: Hierarchical Budgets for Agents

- Source: [[agent-swarm-cost-control-hierarchical-budgets-for-agents]]
- Link: <https://satgate.io/blog/agent-swarms-cost-governance>

## What it says

SatGate's 2026 article argues that a single-agent cost model breaks down for swarms: a coordinator spawning sub-agents multiplies paid API calls across the tree, and the three existing controls, provider API-key spend caps per agent, application/framework-level token tracking, and rate limiting, all fail at the delegation boundary. The fix the article prescribes is hierarchical spending controls at the infrastructure layer: the coordinator holds a total budget, each delegation carves a narrower budget and scope out of it, and the whole tree cannot exceed the parent's authority. Enforcement lives at a gateway (HTTP/MCP layer), cross-framework, before the call goes through, with cascade revocation for a rogue coordinator and scope narrowing that each level can only reduce, never widen.

## Claims drawn from this source

- **A coordinator spawning sub-agents multiplies paid API calls.** A coordinator that spawns 5 sub-agents, each making 100 calls, each spawning 3 more specialists, turns one request into 2,000+ calls.
- **Provider per-agent API keys fail at the delegation boundary.** Giving each agent its own API key with a spending limit means each sub-agent needs its own key, key management becomes combinatorial, and sub-agent limits are not carved out of a parent ceiling.
- **Application-level cost tracking is per-framework and happens after the call.** Framework tracking, like LangChain callbacks or CrewAI usage tracking, covers only agents built with that framework, and application-level tracking happens after the request rather than before it.
- **Rate limiting does not understand delegation trees.** If a coordinator is rate-limited to 100 req/min, but its sub-agents each get their own 100 req/min, total swarm throughput is 800 req/min, and requests per minute is not dollars per minute.
- **Hierarchical budgets carve each helper's budget out of its parent's.** The coordinator gets a total budget; on each delegation, the carved-out allowance is narrower, and the whole swarm cannot spend more than the parent had.
- **Token revocation cascades to the whole tree.** If a coordinator goes rogue, revoking its token denies governed requests from agents in the delegation tree at policy check, without tracking down individual agents.
- **Delegation scope can only narrow, never widen.** A research agent should not call code execution tools; delegation tokens carry scope restrictions, and each level can only narrow the scope, never widen it.
- **Gateway-level enforcement blocks costly calls before they execute.** Because enforcement happens at the gateway (HTTP/MCP layer), it works regardless of which framework spawned the agent, and it rejects requests before spend begins.
