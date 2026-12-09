---
type: "source-note"
title: "Notes on: MCP Context Bloat: Where Tool Definitions Eat Your Token Budget and How to Cut It"
raw: "mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it"
url: "https://www.codersarts.com/post/mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it"
created_at: "2026-12-09T21:03:54Z"
updated_at: "2026-12-09T21:03:54Z"
---

# Notes on: MCP Context Bloat: Where Tool Definitions Eat Your Token Budget and How to Cut It

- Source: [[mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it]]
- Link: <https://www.codersarts.com/post/mcp-context-bloat-where-tool-definitions-eat-your-token-budget-and-how-to-cut-it>

## What it says

The author argues that context bloat in agent loops, unused tool definitions and oversized tool results, costs money and time, degrades tool choice, and can silence important rules. The article lays out where tokens go, how to measure them by category, and the order of cuts: measure first, then reduce definitions, results, and repeated content. It adds workflow discipline for catching bloat over time and a before-and-after test set as the check.

## Claims drawn from this source

- **Context bloat is the buildup of text in the context window that does not help the current task.** Unused tool definitions and oversized tool results bloat the window; every token costs money and time, and a crowded context can reduce accuracy because the model has more to read and more to confuse.
- **Tool definitions load up front and are paid for on every step.** Most clients load every available tool definition at the start whether or not the task needs them, and each step in an agent loop sends the definitions again, so the cost repeats.
- **Tool results often cost more than definitions and are easier to control.** Whole records instead of fields, long documents passed through, unfiltered lists, verbose formats, and errors with full traces all push useful content out of focus.
- **Measurement comes before any cut.** Break a typical request into definitions, instructions, history, and results; log which tools each task calls; rank tools by definition and result size; track per-task cost in tokens and time; watch accuracy alongside cost.
- **Definitions get trimmed first, then results, then repeated content.** Load tools on demand, group tools into task-based sets, retire unused tools, shorten descriptions, simplify schemas, merge overlapping tools, and return only needed fields with pagination, compact formats, short error messages, and references instead of contents.
- **Heavy work moves out of the model's window.** Process data in code, chain tools outside the model, use sub-agents and short summaries, keep intermediate results in files or databases, and use the model for decisions only.
- **Context discipline runs as a workflow, not a one-time fix.** Set a context budget per task type, review new tools before adding them, assign owners, track tokens per task and tools loaded versus used over time, keep a test set for every change, and monitor production failures that mention missing tools.
