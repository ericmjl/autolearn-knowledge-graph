---
title: "Programmatic Tool Calling"
---

Programmatic Tool Calling is a method for orchestrating agent tool use through code instead of natural-language round-trips; it cuts average token use and improves internal knowledge retrieval and GIA benchmarks.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-introducing-advanced-tool-use-for-claude|Notes on: Introducing advanced tool use for Claude]] — "Programmatic Tool Calling (orchestration through code instead of natural-language round-trips)"
- [[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]] — "Programmatic Tool Calling moves orchestration into code, so intermediate results never enter context"

## Relations

- evaluated on [[Entities/Dataset/gia-benchmarks|GIA benchmarks]] — "Programmatic Tool Calling moves orchestration into code, so intermediate results never enter context, cutting average usage from 43,588 to 27,297 tokens (37%) and improving internal knowledge retrieval from 25.6% to 28.5% and GIA benchmarks from 46.5% to 51.2%." ([[Evergreen Notes/tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]])
- improves on [[Entities/Dataset/gia-benchmarks|GIA benchmarks]] — "Programmatic Tool Calling cuts average token use 37% (43,588 to 27,297) while improving internal knowledge retrieval and GIA benchmarks by a few points." ([[Source Notes/notes-on-introducing-advanced-tool-use-for-claude|Notes on: Introducing advanced tool use for Claude]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
