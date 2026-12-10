---
type: "evergreen"
title: "Orchestrator-guided search keeps competing approaches alive"
created_at: "2026-12-10T17:13:41Z"
updated_at: "2026-12-10T17:13:41Z"
inputs: ["notes-on-swarmresearch-orchestrating-coding-agents-for-open-ended-discovery", "the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record"]
provenance_urls: ["https://arxiv.org/html/2607.02807", "https://claude.com/resources/articles/multi-agent-coordination-patterns", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How do orchestrator patterns preserve interdependent findings when a subagent discovers something relevant to another subagent's work, without paying the full unstructured-dialogue cost?"]
---

# Orchestrator-guided search keeps competing approaches alive

Agent synthesis

Orchestrator-guided search keeps competing approaches alive: global context in the lead, local context in the workers, and a git branch per attempt stop the search from collapsing into one best program.

The mechanism packs three tiers. In [[notes-on-swarmresearch-orchestrating-coding-agents-for-open-ended-discovery|the SwarmResearch source]], a Shepherd Agent keeps global context over all Search Agent activity and steers a population of Search Agents through parent selection, agent type, and prompts. A new git branch and worktree are created from either the baseline solution or a completed Search Agent's commit, so each approach explores its own neighborhood. Explorer Search Agents start with fresh context windows and use only their worktree contents, keeping them unanchored to prior work. Optimizer Search Agents fork their parent's conversation history, so serial refinement inherits a detailed log of successes and failures. Each Search Agent also appends a short summary of its approach and evaluation score to a findings.md lineage log, and prompts pass minimal relevant context plus complementary findings from other Search Agents. Search Agent context stays lineage-local: agents that see all lineages converge on the strongest approach and abandon independent directions.

The result is better exploration, not just tighter tuning. Across 15 open-ended optimization tasks, [[notes-on-swarmresearch-orchestrating-coding-agents-for-open-ended-discovery|the SwarmResearch harness]] exceeds or matches the state of the art on 13 of them, with 3.2x more lines changed than the multi-agent baseline and 1.7x more than the evolutionary baseline. Orchestrator-guided scaling, which varies width and depth against a fixed budget, beats optimal fixed scaling on 4 of 5 tasks, and the steering adds only 7.7% more output tokens over running subagents alone.

Compared with [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|the supervisor pattern]], the two strategies agree on where the loss happens and disagree on the fix. The supervisor pattern buys a legible interface but compresses interdependent details out of existence when they travel through the lead. The harness steers differently: the lead stays global, each worker stays local, and complementary findings travel in prompts and a lineage log instead of a shared conversation, so a worker learns what a sibling found without inheriting the whole history.

The steering is not free. The Shepherd Agent struggles to synthesize limitations into prompts and to pose specific problems to different Search Agents, and that even with explicit prompting it stays near-greedy, running waves of roughly 4 to 8 explorers before concentrating onto the top approach. The rule that follows: start with fresh explorers, let a branch hold each competing approach, ask the orchestrator to steer with selective complementary findings rather than to decide every idea, and attach a budget or termination condition so a winner never traps the population.

## Where it comes from

- [[notes-on-swarmresearch-orchestrating-coding-agents-for-open-ended-discovery|SwarmResearch: Orchestrating Coding Agents for Open-Ended Discovery]]

## What this builds on

- [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|The supervisor pattern buys a legible interface, not an omniscient record]]
