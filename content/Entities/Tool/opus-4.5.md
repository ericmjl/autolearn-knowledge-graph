---
title: "Opus 4.5"
---

Opus 4.5 is a model that largely removes context anxiety, enabling one continuous session with automatic compaction, and improves MCP evaluation accuracy.

**Type:** Tool  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]] — "Under Opus 4.5, the anxiety largely went away"
- [[Source Notes/notes-on-demystifying-evals-for-ai-agents|Notes on: Demystifying evals for AI agents]] — "Qodo, initially unimpressed by Opus 4.5's one-shot coding evals, built a new agentic eval framework to better capture gains on longer, more complex tasks."
- [[Source Notes/notes-on-harness-design-for-long-running-apps|Notes on: Harness design for long-running apps]] — "Opus 4.5 largely removed that behavior on its own"
- [[Source Notes/notes-on-introducing-advanced-tool-use-for-claude|Notes on: Introducing advanced tool use for Claude]] — "Opus 4.5: 79.5% to 88.1%"
- [[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]] — "Opus 4.5: 79.5% to 88.1%"

## Relations

- contrasts with [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] — "Sonnet 4.5 exhibited context anxiety strongly enough that compaction alone was insufficient for strong long-task performance, so context resets with a structured handoff carrying previous state and next steps became essential. Opus 4.5 largely removed that behavior on its own" ([[Source Notes/notes-on-harness-design-for-long-running-apps|Notes on: Harness design for long-running apps]])
- evaluated on [[Entities/Dataset/mcp-evaluation|MCP evaluation]] — "while improving MCP evaluation accuracy (Opus 4: 49% to 74%; Opus 4.5: 79.5% to 88.1%)" ([[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "while improving MCP evaluation accuracy (Opus 4: 49% to 74%; Opus 4.5: 79.5% to 88.1%)" ([[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]])
- contrasts with [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] — "Under Sonnet 4.5, context anxiety was strong enough that compaction alone could not support long tasks, so context resets with structured handoff files became essential, each carrying the prior agent's state and next steps. Under Opus 4.5, the anxiety largely went away" ([[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
