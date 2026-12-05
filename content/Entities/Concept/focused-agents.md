---
title: "Focused agents"
---

Focused agents are a decomposition pattern that splits tools and responsibilities across agents with separate prompts, represented as nodes in a graph, so each agent can be evaluated and improved independently.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/focused-agents-hold-together-through-artifacts-not-prose|Focused agents hold together through artifacts, not prose]] — "Focused agents keep their decomposition gains only when handoffs pass machine-generated artifacts, not prose."
- [[Evergreen Notes/focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]] — "Splitting tools and responsibilities across focused agents with separate prompts outperforms one agent selecting from dozens of tools."
- [[Evergreen Notes/full-execution-traces-make-multi-agent-failure-attribution-work|Full execution traces make multi-agent failure attribution work]] — "A graph of focused agents gains specialization, independent evaluation, and independent improvement over a monolith"
- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "Focused agents outperform tool-heavy monoliths"

## Relations

- depends on [[Entities/Concept/deliberate-graph-structure|Deliberate graph structure]] — "the benefit of focused agents depends on deliberate graph structure rather than open-ended swarming" ([[Evergreen Notes/focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]])
- depends on [[Entities/Concept/machine-generated-artifacts|Machine-generated artifacts]] — "Focused agents keep their decomposition gains only when handoffs pass machine-generated artifacts, not prose." ([[Evergreen Notes/focused-agents-hold-together-through-artifacts-not-prose|Focused agents hold together through artifacts, not prose]])
- improves on [[Entities/Concept/monolith|monolith]] — "A graph of focused agents gains specialization, independent evaluation, and independent improvement over a monolith" ([[Evergreen Notes/full-execution-traces-make-multi-agent-failure-attribution-work|Full execution traces make multi-agent failure attribution work]])
- improves on [[Entities/Concept/monolithic-agent|Monolithic agent]] — "a monolithic agent is constrained by its tool selection and single prompt, while a graph of focused agents gains specialized instructions, independent evaluation, and the ability to tackle problems beyond single-agent reach." ([[Evergreen Notes/focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]])
- improves on [[Entities/Concept/tool-heavy-monoliths|tool-heavy monoliths]] — "Focused agents outperform tool-heavy monoliths" ([[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
