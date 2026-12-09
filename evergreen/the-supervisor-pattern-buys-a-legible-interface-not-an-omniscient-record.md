---
type: "evergreen"
title: "The supervisor pattern buys a legible interface, not an omniscient record"
created_at: "2026-12-09T06:12:51Z"
updated_at: "2026-12-09T06:12:51Z"
inputs: ["notes-on-multi-agent-coordination-patterns-five-approaches-and-when-to-use-them-9e8c3a", "unstructured-dialogue-trades-coordination-for-observability"]
provenance_urls: ["https://claude.com/resources/articles/multi-agent-coordination-patterns", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How does the supervisor pattern in multi-agent workflows reduce both the verbosity and the semantic opacity of unstructured dialogue, and what does it actually buy?"]
---

# The supervisor pattern buys a legible interface, not an omniscient record

Agent synthesis

The supervisor pattern buys a legible interface, not an omniscient record: the lead agent sees a distilled, coherent view of the task while each subagent keeps its own context window and hands back only a finding.

According to [[unstructured-dialogue-trades-coordination-for-observability|the unstructured dialogue note]], open-ended natural-language exchange makes coordination emergent and flexible, yet produces opaque dialects, token traffic that stays syntactically visible but semantically unintelligible, and shared scratchpads verbose enough to drown out the signal, and LangGraph's response keeps independent scratchpads while appending only final responses to a global one. In [[notes-on-multi-agent-coordination-patterns-five-approaches-and-when-to-use-them-9e8c3a|the new source]], the same shape generalizes into orchestrator-subagent: the lead plans, delegates, and synthesizes while each subagent works in isolation and returns a distilled finding, so the lead's context stays focused and independent questions run in parallel.

The price is specific. The orchestrator becomes an information bottleneck, because when a subagent uncovers something relevant to another subagent's work, that detail must travel back through the lead, and after several handoffs it is often summarized away. Unless the workflow is parallelized explicitly, subagents run one after another and pay multi-agent token costs without the speed benefit. Shared state removes the intermediary: no central coordinator, no single point of failure, agents building on each other's work in real time. The cost moves to the loops, with A writing a finding, B reading it and writing a follow-up, A answering, tokens burning without convergence unless the design carries a termination condition up front, a time budget, a convergence threshold, or a designated agent deciding the store contains a sufficient answer.

The supervisor pattern is not lossless coordination. It converts unstructured dialogue into a condensed interface the lead can steer and audit, and it pays with lossy handoffs on anything interdependent. That points to hybrids: orchestrator-subagent for the overall workflow, shared state reserved for collaboration-heavy subtasks, with a termination condition attached to every shared-state loop.

Start with orchestrator-subagent, watch what disappears at the bottleneck, and move collaboration-heavy subtasks onto shared state only with a budget or a convergence threshold in front.

## Where it comes from

- [[notes-on-multi-agent-coordination-patterns-five-approaches-and-when-to-use-them-9e8c3a|Multi-agent coordination patterns: Five approaches and when to use them]]

## What this builds on

- [[unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]]
