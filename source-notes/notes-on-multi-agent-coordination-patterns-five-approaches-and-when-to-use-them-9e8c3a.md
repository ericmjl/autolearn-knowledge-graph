---
type: "source-note"
title: "Notes on: Multi-agent coordination patterns: Five approaches and when to use them"
raw: "multi-agent-coordination-patterns-five-approaches-and-when-to-use-them-9e8c3a"
url: "https://claude.com/resources/articles/multi-agent-coordination-patterns"
created_at: "2026-12-09T06:04:23Z"
updated_at: "2026-12-09T06:04:23Z"
---

# Notes on: Multi-agent coordination patterns: Five approaches and when to use them

- Source: [[multi-agent-coordination-patterns-five-approaches-and-when-to-use-them-9e8c3a]]
- Link: <https://claude.com/resources/articles/multi-agent-coordination-patterns>

## What it says

Anthropic's essay on the five multi-agent coordination patterns, their mechanics, their limits, and when to evolve from one to another. The orchestrator-subagent pattern puts one lead agent in charge of planning, delegation, and synthesis while each subagent runs in its own context window and returns distilled findings; the shared-state pattern removes the intermediary by letting agents coordinate through a persistent store that all can read and write. Both patterns carry named failure modes: the orchestrator becomes an information bottleneck that loses critical details in handoffs, and shared-state systems loop reactively without first-class termination conditions. The essay recommends starting with orchestrator-subagent for most use cases and evolving deliberately.

## Claims drawn from this source

- **Orchestrator-subagent isolates subagent context.** Each subagent operates in its own context window and returns distilled findings. Claude Code dispatches subagents in the background when the main agent needs to search a large codebase or investigate independent questions, so work continues while results stream back.
- **The orchestrator becomes an information bottleneck.** When a subagent discovers something relevant to another subagent's work, that information must travel back through the orchestrator. After several handoffs, critical details are often lost or summarized away.
- **Sequential subagent execution incurs token cost without speed benefit.** Unless explicitly parallelized, subagents run one after another, meaning the system incurs multi-agent token costs without the speed benefit.
- **Shared state removes the coordinator as a single point of failure.** Agents read and write a persistent store with no central coordinator; if any one agent stops, the others continue reading and writing. Findings go directly into the store, so agents build on each other's work without a coordinator routing information.
- **Shared-state systems need first-class termination conditions.** Reactive loops, where agent A writes a finding, agent B reads it and writes a follow-up, and agent A responds, keep burning tokens without converging. Systems that treat termination as an afterthought cycle indefinitely or stop arbitrarily when one agent's context fills; fixes are a time budget, a convergence threshold, or a designated agent deciding the store contains a sufficient answer.
- **Pattern choice follows structural questions.** Choose orchestrator-subagent for short, focused subtasks with clear outputs; agent teams for sustained, multi-step work; message bus for event-driven workflows that vary; shared state when collaborative agents need each other's findings in real time.
- **Production systems combine patterns.** A common hybrid uses orchestrator-subagent for the overall workflow with shared state for a collaboration-heavy subtask. These patterns are building blocks, not mutually exclusive choices.
- **Start simple, then evolve.** For most use cases, orchestrator-subagent handles the widest range of problems with the least coordination overhead. Observe where it struggles, then evolve toward other patterns as specific needs become clear.
