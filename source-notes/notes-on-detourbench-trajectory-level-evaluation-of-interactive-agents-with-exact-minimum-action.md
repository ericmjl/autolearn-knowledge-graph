---
type: "source-note"
title: "Notes on: DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds"
raw: "detourbench-trajectory-level-evaluation-of-interactive-agents-with-exact-minimum-action"
url: "https://arxiv.org/html/2611.20844"
created_at: "2026-12-21T09:03:42Z"
updated_at: "2026-12-21T09:03:42Z"
---

# Notes on: DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds

- Source: [[detourbench-trajectory-level-evaluation-of-interactive-agents-with-exact-minimum-action]]
- Link: <https://arxiv.org/html/2611.20844>

## What it says

DetourBench scores interactive agents by the trajectory, not just the final state. Each task is a finite, partially observable transition system with uniform unit-cost accesses, where discovered resources become globally addressable. Exhaustive search yields the exact full-information minimum-action bound L_o with a replayable witness, and, for graph-recoverable failures, the exact residual work R_T. Success, conditional attainment, normalized detour, residual progress, and repeat-rate are reported separately. Across 375 episodes from five model endpoints and 25 integrated tasks, endpoint success spreads from 58.7% to 96.0% while conditional attainment spreads from 0.803 to 0.890 and orders the models differently. In a controlled cue intervention, withholding a single signpost sentence drops view use by 63 points and success by 41, and conditional attainment falls from 0.826 to 0.644 on Qwen.

## Claims drawn from this source

- **Endpoint scoring hides trajectory differences.** Benchmarks commonly score whether an agent reaches the correct final state, which conflates direct and exhaustive paths and gives identical zeros to agents that never located evidence and agents stopping one access short.
- **Exact oracle bounds beat authored references.** The search-derived shortest path L_o is not an authored solution; it establishes that no shorter route exists, unlike AgentBoard and CORE references that only establish a route is acceptable.
- **Conditional attainment reorders models away from endpoint success.** Across 375 episodes from five endpoints on 25 tasks, success ranges 58.7% to 96.0% while conditional attainment ranges 0.803 to 0.890; GLM has the lowest success rate but higher conditional attainment than DeepSeek and Qwen, and on the 13 tasks all models solve it stays third at 0.851.
- **Eight tasks separate models by cost under 100% success.** Tasks 2, 3, 4, 5, 6, 14, 19, and 25 are solved by all five models in all three repeats, yet between-model attainment spreads range from 0.074 to 0.190; on task 3 the best and worst models both record RSR 0.000 yet differ in attainment by 0.189.
- **Failures decompose into recoverable, near-complete, and irreversible cases.** Of 99 failures, 95 exhaust the access budget, 2 stop recoverable, and 2 enter an absorbing wrong state; the recoverable failures end a median of three accesses from the goal (mean residual 3.02, mean progress 0.766), while wrong-terminal episodes carry no finite residual distance.
- **A withheld signpost sentence moves the same model on the same task.** In a controlled paired intervention across 40 currency tasks with four models, removing the one sentence pointing at the view drops view use by 63 points, success by 41, and raises out-of-scope reads by 2.9 per episode; conditional attainment on the shared-success pairs falls from 0.763 to 0.637.
- **Budget-exhaustion failures remain mostly valid, non-repeated accesses.** Duplicate and invalid accesses make up 7.6% of charged steps in the budget-exhausted failures, so the budget is spent mostly on valid, non-repeated accesses; the paper does not separate reasonable uncertainty resolution from avoidable exploration.
