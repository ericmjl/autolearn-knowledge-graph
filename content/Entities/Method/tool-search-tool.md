---
title: "Tool Search Tool"
---

Tool Search Tool is a technique for on-demand discovery of tool definitions with defer_loading; it keeps only the search tool and a few relevant tools in context, cutting token use and improving MCP evaluation accuracy.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-introducing-advanced-tool-use-for-claude|Notes on: Introducing advanced tool use for Claude]] — "Tool Search Tool (on-demand discovery of tool definitions, with defer_loading)"
- [[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]] — "Tool Search Tool defers loading so only ~500 tokens of the search tool and three to five relevant tools (~3K tokens) sit in context"

## Relations

- evaluated on [[Entities/Dataset/mcp-evaluation|MCP evaluation]] — "Tool Search Tool defers loading so only ~500 tokens of the search tool and three to five relevant tools (~3K tokens) sit in context, cutting total consumption from ~77K to ~8.7K tokens, an 85% reduction, while improving MCP evaluation accuracy (Opus 4: 49% to 74%; Opus 4.5: 79.5% to 88.1%)." ([[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]])
- measured by [[Entities/Metric/token-usage|token usage]] — "Tool Search Tool cuts token usage by 85% while improving MCP evaluation accuracy" ([[Source Notes/notes-on-introducing-advanced-tool-use-for-claude|Notes on: Introducing advanced tool use for Claude]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
