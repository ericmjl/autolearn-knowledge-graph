---
type: "source-note"
title: "Notes on: Agent Circuit Breakers: Why Step Budgets Are Fuses, Not Breakers - TianPan.co"
raw: "agent-circuit-breakers-why-step-budgets-are-fuses-not-breakers-tianpan-co"
url: "https://tianpan.co/blog/2026/05/13/agent-circuit-breakers-step-budgets-are-fuses-not-breakers"
created_at: "2026-12-27T13:02:28Z"
updated_at: "2026-12-27T13:02:28Z"
---

# Notes on: Agent Circuit Breakers: Why Step Budgets Are Fuses, Not Breakers - TianPan.co

- Source: [[agent-circuit-breakers-why-step-budgets-are-fuses-not-breakers-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/05/13/agent-circuit-breakers-step-budgets-are-fuses-not-breakers>

## What it says

The article argues that step-count budgets are fuses, not circuit breakers: they blow after damage is done, while real breakers trip proactively via semantic loop detection, progress signals, token-velocity ceilings, tool-call distribution alarms, and halt-with-handoff.

## Claims drawn from this source

- **Step budgets are fuses, not breakers.** A step budget answers exactly one question, whether the agent did too many things, and it answers at the worst possible time, after the cost is sunk and the rate limit is hit.
- **Semantic loop detection catches the repeat before the bill.** Hash each tool call with normalized arguments in a ring buffer and trip when the same call recurs above threshold; normalize arguments (sorted keys, trimmed whitespace, type-coerced primitives) so cosmetic variation does not dodge detection. Distinguish stuck-tool loops from two-tool oscillation loops.
- **Two-tier escalation beats hard kill.** On a trip, inject a corrective system message and give the agent one more step to adapt; terminate only if the loop persists. The common case is brief stuckness, which a hard kill worsens.
- **Progress signals force the planner to declare a win condition.** Require the planner every N steps to fill in claims_so_far, next_subgoal, estimated_remaining_steps; a robust signal is a state vector that monotonically decreases in some direction, not a binary answer at the end.
- **Token-velocity ceilings price the loop per minute.** A budget says a run costs at most X; a velocity ceiling says a run cannot cost more than X per minute and finds the anomaly within a minute. For a 10-cent normal agent, 5 dollars per minute is anomalous regardless of budget.
- **Tool-call distribution alarms read the mix, not the count.** Compare the distribution of tool calls within a run against the baseline histogram (sliding-window chi-squared-style test); a burst of read_file with no web_search stays within step budget but is a canary for a qualitatively different run.
- **Halt-with-handoff beats termination.** Open the circuit, freeze the state, and route partial context to a human reviewer or specialist agent; the handoff preserves the work, acknowledges the difficulty, and produces a labeled eval example, and it makes the trip honest because the cost is visible inside the team.
- **The production pattern is a layered breaker stack.** A step budget as the absolute fail-safe, semantic loop detection with two-tier escalation, a progress signal, a token-velocity ceiling, a tool-call distribution alarm as canary, and halt-with-handoff as the trip path.
