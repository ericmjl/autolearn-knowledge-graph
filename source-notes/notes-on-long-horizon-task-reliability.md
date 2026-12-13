---
type: "source-note"
title: "Notes on: Long-Horizon Task Reliability"
raw: "long-horizon-task-reliability"
url: "https://jatinbansal.com/ai-engineering/long-horizon-reliability/"
created_at: "2026-12-13T07:02:39Z"
updated_at: "2026-12-13T07:02:39Z"
---

# Notes on: Long-Horizon Task Reliability

- Source: [[long-horizon-task-reliability]]
- Link: <https://jatinbansal.com/ai-engineering/long-horizon-reliability/>

## What it says

A practical account of long-running agent reliability that separates capability from reliability, catalogs the four drift mechanisms that drive super-linear decay (context drift, hallucination cascades, goal drift, meltdown), and lays out the checkpointing, abort-policy, and recovery patterns engineers use to keep long runs from poisoning shared state. It anchors the argument on METR time-horizon numbers and the Beyond pass@1 framework, and ends with a checklist for when to abort rather than retry.

## Claims drawn from this source

- **Capability and reliability are separate axes.** Capability is whether the model can do a task on its best attempt (pass@1); reliability is whether it can do the task consistently across attempts of varying duration. A 90% score on a 5-minute task and 44% on a 4-hour version describes the same model in a different failure regime.
- **Frontier models melt down at higher rates at very-long horizons.** DeepSeek V3 melts down at 19% and MiniMax M2.5 at 13% at very-long horizons, because they attempt ambitious multi-step strategies; weaker models hover at 0-4% because rote shallow strategies have nothing to drift into.
- **The 50% horizon is an inflection point, not a safe target.** As of METR Time Horizon 1.1 in January 2026, Claude Opus 4.5 sits at 320 minutes, GPT-5 at 214, o3 at 121, and Claude Opus 4 at 101; roughly a doubling every 89-131 days, with Opus 4.6 near 14.5 hours by February 2026. Horizons at 80% or 95% reliability are much shorter, and failures beyond the measured range can be abrupt rather than gradual.
- **Four drift mechanisms compound.** Context drift dilutes critical turns behind long histories; hallucination cascades turn a wrong fact into a corrupted premise; goal drift re-interprets the task as adjacent activities; meltdown is the pathological end state of incoherent looping, self-contradiction, and hallucinated tool outputs. Context drift makes cascades easier to seed, cascades make goal drift undetectable from inside the loop, and goal drift sets up meltdown.
- **Checkpointing is cheap but leaves node-internal state unsaved.** Step-level (between-node) checkpointing in LangGraph saves graph state between nodes, but state inside a node is not saved: a node doing 200 iterations that crashes at iteration 47 re-runs from iteration 0. Durable-execution frameworks (Temporal, Restate) record every I/O operation into a durable event log and replay on crash, returning cached results, at the cost of more infrastructure and a constrained model (every side effect wrapped as an activity).
- **Abort beats retry on long-horizon failure.** Retrying from the failure point re-runs in the same drift-poisoned context and produces the same shape of failure with new noise. The right instinct is abort, salvage, restart: drift score over threshold, a second model or deterministic check auditing whether actions still serve the goal, compensable side effects accumulating, non-compensable side effects imminent, or a wall-clock or budget breach.
- **Aborted-with-partial-results is a first-class success state.** A migration agent that finished 312 of 400 procedures and stopped cleanly is a win; one that finished 400 of 400 with a broken test harness is a loss. The harness must expose partial state cleanly: completion list, abort reason, and recovery hints.
