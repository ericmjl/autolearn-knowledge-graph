---
type: "source-note"
title: "Notes on: Building a pi-agent for Long-Horizon Tasks: Patterns That Actually Work"
raw: "building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work"
url: "https://martinuke0.github.io/posts/2026-09-01-building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work/"
created_at: "2026-12-06T19:04:20Z"
updated_at: "2026-12-06T19:04:20Z"
---

# Notes on: Building a pi-agent for Long-Horizon Tasks: Patterns That Actually Work

- Source: [[building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work]]
- Link: <https://martinuke0.github.io/posts/2026-09-01-building-a-pi-agent-for-long-horizon-tasks-patterns-that-actually-work/>

## What it says

The author argues that a long-horizon agent succeeds as a state-management system, not as a reasoning feat. The fix is a two-loop split: an outer loop that owns the plan, persistent memory, and stop conditions, and an inner loop that runs one step as a tight think-act-verify cycle. The plan lives on disk with a schema and acceptance criteria, memory splits into three stores, every inner loop ends with a concrete verifier, the tool surface stays small and coarse, and a few cheap signals (step success rate, plan completion rate, cost per completed goal, wall-clock, interventions) tell the team which task types the agent is good at.

## Claims drawn from this source

- **Split the inner and outer loops because their failure modes differ.** The inner loop fails in narrow, fast ways (a bad tool call, a malformed argument, a hallucinated file path); the outer loop fails in slow, structural ways (the plan no longer matches reality, the agent is on step 47 of a 12-step plan, two parallel branches contradict each other).
- **Every inner loop ends with a concrete verifier.** Schema verifiers catch the wrong tool with the right intent, behavioral verifiers check that the world actually changed, and goal verifiers run only at the end of the plan against the original user goal.
- **The plan is an artifact, not a thought.** A schema-checked file with ordering, dependencies, and acceptance criteria lets an interrupted run resume, and gives the outer loop a cheap progress signal: the count of completed versus pending steps stops moving when the agent is stuck.
- **Memory is three stores, not one vector store.** A bounded scratchpad holds the current plan and last verified state, an append-only episodic log is never summarized, and a keyed facts store survives restarts and checkpoints after every successful inner loop.
- **Hard limits and a graceful handoff bound the blast radius.** Per-step token caps and per-run dollar caps stop a loop trap from burning through a weekly budget, and the agent hands off instead of dying abruptly; a same-signature retry rule stops the agent after three identical tool calls and asks for human input.
- **Curate the tool surface aggressively.** With 50 tools the model spends a meaningful fraction of its reasoning budget choosing between them, so the pattern is a small core set of coarse-grained tools plus a domain-specific set mounted only when the outer loop enters that plan phase, with destructive operations wrapped behind an undo path.
- **Loop traps, goal drift, and phantom progress recur and each has a counter.** Loop traps get per-tool-call signatures in the episodic log and a hard stop rule; goal drift gets a periodic re-read of the goal and plan with an explicit alignment check; context collapse gets a per-step output budget; phantom progress gets specific verifiers (17 named tests, not 'tests pass').
- **Step success rate, plan completion rate, and cost per completed goal are the metrics that matter.** Measure per task type, including wall-clock to completion and human interventions per run, so the team can know which task types the agent is actually good at and route accordingly.
