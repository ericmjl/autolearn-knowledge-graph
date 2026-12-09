---
type: "source-note"
title: "Notes on: Building agents: When to fold subagents into your main agent loop"
raw: "building-agents-when-to-fold-subagents-into-your-main-agent-loop"
url: "https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop"
created_at: "2026-12-09T02:02:14Z"
updated_at: "2026-12-09T02:02:14Z"
---

# Notes on: Building agents: When to fold subagents into your main agent loop

- Source: [[building-agents-when-to-fold-subagents-into-your-main-agent-loop]]
- Link: <https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop>

## What it says

Anthropic's Applied AI team argues that in many enterprise deployments, subagents should be folded into a single main agent loop with progressively disclosed context and tools, because a single agent with skills frequently beats both the one-prompt-for-everything design and the subagent design on quality, often at lower cost and latency. Subagents remain the right choice for verification, parallel work, and modular permissioning; the article also gives a staged migration path, from shared end-to-end evals to merging chained specialists to calling kept subagents as tools.

## Claims drawn from this source

- **Subagents remain effective at verification, parallel work, and modular permissioning.** Subagents, defined as agents with their own context window, tools, and instructions orchestrated by a coordinator, are effective at verification, parallel work, and modular permissioning.
- **A single agent with skills often beats orchestrated subagents on quality.** Across several enterprise deployments, a single agent with skills frequently outperformed both the one-prompt-for-everything design and the subagent design on quality, often at a lower cost and latency per task.
- **Subagent-per-team architecture mirrors the org chart and adds latency.** Enterprise deployments that give each team its own subagent produce hundreds of overlapping subagents with no enforced standards and no owner; one customer measured roughly a 2x faster runtime with a single agent loop instead of its orchestrator.
- **Progressive disclosure keeps shared context in one window.** Skills hold ordering and domain procedure in the main context window, so an agent that has seen each earlier step's result can connect them and produce richer outputs with fewer lossy handoffs; tool search loads tool descriptions only when needed.
- **Models more capable in a single loop make more foldable pieces.** Starting with Opus 4.5, models became capable of managing far more in a single loop than teams expected, and recent models narrate progress and check their work as they go, making some harness elements redundant.
- **Migration uses a small end-to-end eval, then one-at-a-time folding.** A central team builds an end-to-end eval set of even 10 golden examples, folds subagents that chain on each other's output or touch the same data into one domain agent, and keeps a subagent only if the folded version scores worse.
- **Tool choice degrades past 30-50 definitions.** Tool definitions should be grouped by user intent rather than one per API, because once a system prompt carries more than 30-50 tool definitions, tool choice tends to degrade.
