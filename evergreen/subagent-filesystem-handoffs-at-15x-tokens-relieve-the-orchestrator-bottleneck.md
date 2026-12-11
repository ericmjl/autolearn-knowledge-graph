---
type: "evergreen"
title: "Subagent filesystem handoffs at 15x tokens relieve the orchestrator bottleneck"
created_at: "2026-12-11T07:13:56Z"
updated_at: "2026-12-11T07:13:56Z"
inputs: ["notes-on-how-to-build-multi-agent-systems-with-claude-code", "the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record"]
provenance_urls: ["https://brycewatson.com/blog/15-multi-agent-guidelines/", "https://claude.com/resources/articles/multi-agent-coordination-patterns", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How do current multi-agent frameworks handle the orchestrator bottleneck, where interdependent subagent findings must travel back through a single lead agent, and what evidence exists that hybrids with shared-state subtasks actually reduce lossy handoffs?"]
---

# Subagent filesystem handoffs at 15x tokens relieve the orchestrator bottleneck

Agent synthesis

Subagent filesystem handoffs at 15x tokens relieve the orchestrator bottleneck.

According to [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|the supervisor note]], the orchestrator becomes an information bottleneck: a subagent detail relevant to another subagent's work must travel back through the lead, and after several handoffs it is often summarized away. According to [[notes-on-how-to-build-multi-agent-systems-with-claude-code|the new source]], the main session is the orchestrator by construction, since subagents cannot spawn subagents, and each subagent runs in an isolated context window whose parent receives only the final message. The named fix is to let subagents write results directly to shared files and return lightweight references, so the medium between agents is a path the next agent can read rather than a prose summary the orchestrator must compress.

According to [[notes-on-how-to-build-multi-agent-systems-with-claude-code|the new source]], the disciplines that make this hold are concrete. Each file has a single owner, structured formats carry machine-readable state, timestamps record freshness, and state files contain everything an agent needs for a cold start, since every session begins fresh. CLAUDE.md survives compaction and is read at the start of each session, so orchestration logic lives there instead of in chat history. Detailed task descriptions keep agents from duplicating work, since weak ones leave gaps, duplicate effort, or send agents down the wrong paths.

According to [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|the supervisor note]], shared state removes the intermediary but loops burn tokens without a termination condition, a budget, or a convergence threshold in front. In [[notes-on-how-to-build-multi-agent-systems-with-claude-code|the new source]], the mechanical half of that warning is concrete: single-owner state files, cold-start continuity, and filesystem references keep the handoff from becoming a telephone game. The economics are blunt: single agents already use roughly 4x more tokens than chat, and multi-agent systems roughly 15x, so the pattern pays only when the task value outweighs the cost.

Start with one orchestrator session whose logic lives in CLAUDE.md, keep subagent results in single-owner files with timestamps, and send the lead lightweight references rather than full outputs; reserve shared state for collaboration-heavy subtasks behind a budget or an explicit termination condition.

## Where it comes from

- [[notes-on-how-to-build-multi-agent-systems-with-claude-code|How to Build Multi-Agent Systems with Claude Code]]

## What this builds on

- [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|The supervisor pattern buys a legible interface, not an omniscient record]]
