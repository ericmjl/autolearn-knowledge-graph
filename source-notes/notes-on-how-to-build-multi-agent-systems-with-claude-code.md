---
type: "source-note"
title: "Notes on: How to Build Multi-Agent Systems with Claude Code"
raw: "how-to-build-multi-agent-systems-with-claude-code"
url: "https://brycewatson.com/blog/15-multi-agent-guidelines/"
created_at: "2026-12-11T07:03:38Z"
updated_at: "2026-12-11T07:03:38Z"
---

# Notes on: How to Build Multi-Agent Systems with Claude Code

- Source: [[how-to-build-multi-agent-systems-with-claude-code]]
- Link: <https://brycewatson.com/blog/15-multi-agent-guidelines/>

## What it says

A verified reference guide for building multi-agent systems on Claude Code, distilling the patterns the author has found reliable across production systems and checking 50 claims against Anthropic's docs and engineering blog. It covers orchestrator-workers architecture, subagents with isolated context windows, skills as shared knowledge, filesystem-as-shared-memory state, and the failure modes of multi-agent coordination: the orchestrator bottleneck, context loss through lossy handoffs, duplicate work from vague task descriptions, and fast token burn.

## Claims drawn from this source

- **The main session is the orchestrator.** Subagents cannot spawn subagents; the orchestrator must be the main session, defined by CLAUDE.md, never a subagent. CLAUDE.md is read at the start of every session and survives compaction, so instructions given only in conversation are lost.
- **Subagent output to filesystem minimizes the game of telephone.** Let subagents write directly to shared files and pass lightweight references back instead of requiring all communication through the orchestrator. This prevents information loss and reduces token overhead.
- **The parent receives only the subagent's final message.** Subagents do not receive the main conversation history; the Agent tool prompt string is the only channel from parent to subagent. Intermediate tool calls and reasoning stay inside the subagent.
- **Detailed task descriptions prevent duplicate work.** Each subagent needs an objective, an output format, guidance on tools and sources, and clear task boundaries; without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information.
- **Multi-agent systems burn tokens fast.** Single agents use ~4x more tokens than chat and multi-agent systems use ~15x more, so multi-agent design requires tasks where the value justifies the cost. Parallel execution is for independent tasks; dependent tasks run sequentially.
- **Filesystem-as-shared-memory with single-owner files.** Without shared databases or message queues, agents coordinate through files: each file has a single owner, structured formats are used, timestamps record freshness, and state files must contain everything an agent needs to resume work without conversation history.
