---
type: "source-note"
title: "Notes on: SwarmResearch: Orchestrating Coding Agents for Open-Ended Discovery"
raw: "swarmresearch-orchestrating-coding-agents-for-open-ended-discovery"
url: "https://arxiv.org/html/2607.02807"
created_at: "2026-12-10T17:03:18Z"
updated_at: "2026-12-10T17:03:18Z"
---

# Notes on: SwarmResearch: Orchestrating Coding Agents for Open-Ended Discovery

- Source: [[swarmresearch-orchestrating-coding-agents-for-open-ended-discovery]]
- Link: <https://arxiv.org/html/2607.02807>

## What it says

SwarmResearch is an orchestrator-subagent harness for open-ended optimization problems. A Shepherd Agent keeps global context over all Search Agent activity and steers a population of Search Agents through parent selection, search agent type, and prompts. Explorer Search Agents start with fresh context windows, Optimizer Search Agents inherit their parent's conversation history, and every Search Agent works in a separate git branch and worktree. The design targets two failure modes of long-running coding agents: context accumulation that traps agents in one high-level approach, and a single editable program state that turns a search into greedy local search. Across 15 open-ended optimization tasks, SwarmResearch exceeds or matches state-of-the-art LLM-guided evolution and multi-agent baselines on 13/15 tasks, with 1.7x to 3.2x larger code changes.

## Claims drawn from this source

- **Context accumulation biases long-running coding agents toward one approach.** Long conversation histories filled with incremental refinements make larger pivots unlikely, because the agent is repeatedly conditioned on the current approach and its incremental edits.
- **A single editable program state turns search into greedy local search.** Single-program experimental loops commit improvements and revert regressions, so alternative directions are not preserved and the search proceeds from the current best implementation.
- **The Shepherd Agent steers via parent selection, agent type, and prompts.** The Shepherd creates a new git branch and worktree from either the baseline solution or a completed Search Agent's commit, picks Explorer or Optimizer type, and supplies a prompt sharing minimal relevant context or complementary findings from other Search Agents.
- **Explorer and Optimizer Search Agents split fresh local context from parent lineage history.** Explorers start with fresh context windows and use only their worktree contents; Optimizers fork their parent's conversation history in addition to the worktree, giving them access to a detailed log of successes and failures.
- **Shared memory causes self-organizing multi-agent systems to converge on one approach.** In CORAL, agents see that another agent found a stronger solution, so they decide to improve the best solution and abandon independent directions. SwarmResearch restricts Search Agent context to their direct lineage to avoid this collapse.
- **Branch-based versioning preserves competing approaches.** Assigning every Search Agent to a new git branch and worktree lets the Shepherd spawn agents from the baseline, from completed agents, or merge branches, so promising but not top-performing solutions are not prematurely discarded.
- **SwarmResearch beats baselines on most open-ended optimization tasks.** SwarmResearch exceeds or matches LLM-guided evolution (EvoX) and the multi-agent baseline CORAL on 13/15 tasks; it changes 3.2x more lines than CORAL and 1.7x more than EvoX on average and median tasks.
- **Orchestrator-guided scaling beats optimal fixed scaling.** Adapting parallelism at different search depths exceeds optimal fixed scaling on 4/5 tasks; the orchestrator varies width and depth within a fixed iteration budget, and orchestrator-guided scaling adds only 7.7% total output tokens over subagent-only.
