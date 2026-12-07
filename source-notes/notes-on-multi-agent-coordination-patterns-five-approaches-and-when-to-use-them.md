---
type: "source-note"
title: "Notes on: Multi-agent coordination patterns: Five approaches and when to use them"
raw: "multi-agent-coordination-patterns-five-approaches-and-when-to-use-them"
url: "https://claude.com/blog/multi-agent-coordination-patterns"
created_at: "2026-12-07T03:03:42Z"
updated_at: "2026-12-07T03:03:42Z"
---

# Notes on: Multi-agent coordination patterns: Five approaches and when to use them

- Source: [[multi-agent-coordination-patterns-five-approaches-and-when-to-use-them]]
- Link: <https://claude.com/blog/multi-agent-coordination-patterns>

## What it says

Anthropic maps five multi-agent coordination patterns, the mechanics and failure mode of each, and a heuristic for choosing between them: start with the pattern that could work, watch where it struggles, and evolve. Generator-verifier checks a generator's output against explicit criteria; orchestrator-subagent delegates bounded subtasks to a lead that synthesizes; agent teams keep workers persistent across assignments; message bus routes events publish/subscribe-style; shared state lets agents coordinate through a persistent store. The post stresses that the orchestrator becomes an information bottleneck, that teams fail by picking sophisticated-looking patterns over patterns that fit, and that shared-state loops need first-class termination conditions.

## Claims drawn from this source

- **Teams choose coordination patterns on sounding sophisticated, not on fit, and should start with the simplest pattern that could work.** The authors write that teams choose patterns based on what sounds sophisticated rather than what fits the problem, and recommend starting with the simplest pattern that could work, watching where it struggles, and evolving from there.
- **Generator-verifier loops need explicit, non-rubber-stamp criteria and a max iteration limit.** The verifier must check against defined criteria; a verifier told only to check whether output is good will rubber-stamp the generator's output. If the generator cannot address the verifier's feedback, the loop oscillates without converging, so a maximum iteration limit with a fallback strategy is required.
- **Orchestrator-subagent wins on clear decomposition but becomes an information bottleneck.** The lead plans, delegates work to subagents with minimal interdependence, and synthesizes results. After several handoffs, critical details are often lost or summarized away, because anything a subagent discovers relevant to another subagent's work must travel back through the orchestrator.
- **Agent teams win on sustained, independent work but need hard task partitioning and completion detection.** Teammates claim tasks from a shared queue and accumulate context across assignments, improving performance. Teammates cannot easily share intermediate findings, so conflicting outputs are possible; coordinators must also handle partial completion (one teammate at two minutes, another at twenty).
- **Message bus suits event-driven pipelines but fails silently on bad routing and is harder to trace.** Agents publish and subscribe to events through a router; new agents with new capabilities can start receiving relevant work without rewiring. If the router misclassifies or drops an event, the system fails silently, handling nothing but never crashing.
- **Shared state removes the coordinator but needs first-class termination conditions.** Agents coordinate through a shared store rather than a central broker, and work ends when a time limit, a convergence threshold (no new findings for N cycles), or a designated agent's determination of a sufficient answer is met. Without this, reactive loops burn tokens; the authors call termination a behavioral problem.
- **Orchestrator-subagent is the recommended default for most use cases, with hybrids built from these building blocks.** The authors recommend starting with orchestrator-subagent, which handles the widest range of problems with the least coordination overhead, and note common hybrids such as orchestrator-subagent for the overall workflow with shared state for a collaboration-heavy subtask.
