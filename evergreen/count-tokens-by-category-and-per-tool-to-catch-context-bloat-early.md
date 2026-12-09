---
type: "evergreen"
title: "Count tokens by category and per tool to catch context bloat early"
created_at: "2026-12-09T21:14:59Z"
updated_at: "2026-12-09T21:14:59Z"
inputs: ["notes-on-mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it", "a-single-agent-loop-beats-the-graph-when-one-context-window-holds-the-task"]
provenance_urls: ["https://www.codersarts.com/post/mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it", "https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop", "https://www.ideabosque.com/library/multi-agent-systems-coordination-patterns-failure-modes/", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["How should a team detect context bloat degradation in the single-agent loop in production, before the 30-50 tool definition cliff?"]
---

# Count tokens by category and per tool to catch context bloat early

Agent synthesis

A team can catch context bloat before the 30-50 tool definition cliff if it counts tokens by category and logs which tools each task actually calls. Definitions load up front and re-send on every step, so the loaded-versus-used gap is the earliest symptom to read, well before the window squeezes the task.

According to [[a-single-agent-loop-beats-the-graph-when-one-context-window-holds-the-task|the loop note]], a single agent loop with progressively disclosed skills beats an orchestrated graph whenever one window holds the task, because every split boundary costs a lossy handoff. Past roughly 30-50 tool definitions the loop selects worse, which is the cliff the measurement has to catch early.

According to [[notes-on-mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it|the new source]], the audit has five parts: break a typical request into definitions, instructions, history, and results; log which tools each task actually calls; rank tools by definition and result size; track per-task cost in tokens and time; and watch accuracy alongside cost, because a cut that saves tokens but hurts task success is not a win. The workflow layer adds a context budget per task type, a review of new tools before they connect, an owner for each toolset, metrics tracked over time, and a test set run after every change.

The two inputs point at the same boundary from opposite sides. The loop makes the window the budget and sets the cliff; the measurement turns the gap into a per-task check and the test set into the gate. The discipline is neither a total-token limit nor a fixed tool count, but a per-task audit tied to the fold boundary: count tokens by category, log loaded versus used tools, fold only when the counts say the task no longer fits one window, and re-run the test set after every cut.

## Where it comes from

- [[notes-on-mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it|MCP Context Bloat: Where Tool Definitions Eat Your Token Budget and How to Cut It]]

## What this builds on

- [[a-single-agent-loop-beats-the-graph-when-one-context-window-holds-the-task|A single agent loop beats the graph when one context window holds the task]]
