---
type: "evergreen"
title: "Budget-aware stopping turns shared filesystem state into a bounded loop"
created_at: "2026-12-26T11:09:43Z"
updated_at: "2026-12-26T11:09:43Z"
inputs: ["notes-on-knowing-when-to-stop-budget-aware-termination-for-agent-loops-dennis-darko", "subagent-filesystem-handoffs-at-15x-tokens-relieve-the-orchestrator-bottleneck"]
provenance_urls: ["https://dennisdarko.org/research/budget-aware-termination-agent-loops/", "https://brycewatson.com/blog/15-multi-agent-guidelines/", "https://claude.com/resources/articles/multi-agent-coordination-patterns", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["What budget and termination conditions stop subagent loops once filesystem handoffs make state cheap to share?"]
---

# Budget-aware stopping turns shared filesystem state into a bounded loop

Agent synthesis

A shared filesystem makes inter-agent state cheap to pass, but nothing stops the loop that reads it from running to a fixed cap. A budgeted stopping policy closes this gap, by observing progress features at every step and choosing among continue, submit, and hand off, with handoff reserved for a trajectory the policy believes is lost. According to [[notes-on-knowing-when-to-stop-budget-aware-termination-for-agent-loops-dennis-darko|the budget-aware termination source]], the loop observes step index and cumulative tokens, distinct tools and arguments used, repetition of recent actions, tool error count, whether tests ran and how many passed, agreement among sampled candidate answers, and the model's stated confidence. A discrete-time survival model turns those features into an estimate of the probability that the trajectory will eventually succeed, which prices the next step.

[[subagent-filesystem-handoffs-at-15x-tokens-relieve-the-orchestrator-bottleneck|The filesystem handoff note]] names the raw shape: subagents write results to shared files and return lightweight references, and 15x tokens make a wasteful loop expensive. The same note flags the missing termination condition, so loops burn tokens without a budget or a convergence threshold in front. The stopping policy adds exactly that. The values are set by scenario: submitting a correct solution yields V, a wrong answer yields penalty P, and a handoff yields a smaller value H that a human or stronger model can continue from. A handoff only pays when the summary carries the goal, the steps tried, the evidence gathered, the current hypothesis, and the blocking issue.

The mechanism is the same across horizons. Logging trajectories past the typical cutoff, up to a generous ceiling, lets a policy measure its own early-stop regret after the fact. The proposal compares heuristics, prompted self-assessment, sequential tests, and learned stopping rules across SWE-bench Lite, τ-bench retail and airline, and HotpotQA, spanning long and short horizons, on success value minus cost. A learned rule that cuts waste at equal success would beat a fixed limit; if a tuned fixed limit is hard to beat, that means the trace does not expose enough signal, and external verifiers should decide.

Keep a fixed cap as the backstop, gate the top of the loop on the expected value of the next step, and hand off with a structured summary rather than a confident wrong answer.

## Where it comes from

- [[notes-on-knowing-when-to-stop-budget-aware-termination-for-agent-loops-dennis-darko|Knowing when to stop: budget-aware termination for agent loops | Dennis Darko]]

## What this builds on

- [[subagent-filesystem-handoffs-at-15x-tokens-relieve-the-orchestrator-bottleneck|Subagent filesystem handoffs at 15x tokens relieve the orchestrator bottleneck]]
