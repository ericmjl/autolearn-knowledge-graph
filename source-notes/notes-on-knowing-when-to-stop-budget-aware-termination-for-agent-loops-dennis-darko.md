---
type: "source-note"
title: "Notes on: Knowing when to stop: budget-aware termination for agent loops | Dennis Darko"
raw: "knowing-when-to-stop-budget-aware-termination-for-agent-loops-dennis-darko"
url: "https://dennisdarko.org/research/budget-aware-termination-agent-loops/"
created_at: "2026-12-26T11:03:03Z"
updated_at: "2026-12-26T11:03:03Z"
---

# Notes on: Knowing when to stop: budget-aware termination for agent loops | Dennis Darko

- Source: [[knowing-when-to-stop-budget-aware-termination-for-agent-loops-dennis-darko]]
- Link: <https://dennisdarko.org/research/budget-aware-termination-agent-loops/>

## What it says

A research proposal that reframes agent termination as a budgeted optimal stopping problem. Instead of a fixed max_steps limit chosen by feel, the loop observes progress features at each step and chooses among continue, submit, and hand off, with the objective of expected success value minus cost. The proposal logs trajectories past typical cutoffs so early-stop regret can be measured for any future policy, and tests whether a structured handoff summary helps a human or stronger model finish the task. It is dated 2026-10-30 and reports no results yet.

## Claims drawn from this source

- **Fixed step limits are a blunt instrument.** The typical max_steps = 30 is chosen once by feel and rarely revisited. Easy tasks finish in four steps, hard tasks keep calling tools past step ten on a trajectory already lost, and sometimes the limit cuts off a run one test away from a fix.
- **Three termination actions with distinct values.** The controller chooses continue, submit, or hand off at each step. Submitting a correct solution yields value V, a wrong one yields penalty P, handing off yields a smaller value H reflecting that a human can continue from a good summary. Each step costs c_t in tokens and wall time, and the objective is expected utility.
- **Progress features drive the stopping decision.** At each step the controller observes the step index and cumulative tokens, the number of distinct tools and arguments used, repetition of recent actions or near-duplicate observations, tool error count, whether tests ran and how many passed (for SWE-bench), agreement among a small number of sampled candidate answers, and the model's stated confidence.
- **Survival model estimates continuing value.** A discrete-time survival model, with success as the event, estimates the probability that the trajectory will eventually succeed given the features so far, giving a direct estimate of the expected value of continuing.
- **Logging past cutoffs exposes early-stop regret.** Trajectories are logged without an artificial early cutoff, up to a generous ceiling, so the regret of early stopping is measurable after the fact for any policy.
- **Structured handoff summaries carry the information needed to continue.** When a policy hands off, the agent writes a structured summary with the goal, steps tried, evidence gathered, current hypothesis, and the blocking issue. The proposal tests whether these summaries help a stronger model or a human developer finish the task.
- **Stopping belongs in honest cost-aware evaluation.** Agent loops are where most of the cost goes; stopping policies are part of any honest comparison, since simple baselines with retries can be competitive when cost is ignored. Policies compared include heuristics, prompted self-assessment, sequential tests, and learned stopping rules.
