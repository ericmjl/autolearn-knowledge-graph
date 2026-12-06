---
title: "runtime"
---

A runtime is the software layer that owns the budget, tool access and termination for an agentic loop; it also accounts for model calls, tools, hosting and retries in an agent's cost.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Notes on: Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever \| HackerNoon]] — "The runtime, not the model, owns the budget, tool access, and termination"
- [[Evergreen Notes/the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens|The cost of an agent includes review and ownership, not just its tokens]] — "runtime (model calls, tools, hosting, retries)"

## Relations

- contrasts with [[Entities/Tool/model|model]] — "The runtime, not the model, owns the budget, tool access, and termination" ([[Source Notes/notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Notes on: Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever \| HackerNoon]])
- part of [[Entities/Concept/three-line-budget|three-line budget]] — "The token line is only the runtime line of a three-line budget: runtime (model calls, tools, hosting, retries), review (reading, checking facts, deciding what is ready to use) and ownership (maintaining access, testing changes, adjusting the workflow)." ([[Evergreen Notes/the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens|The cost of an agent includes review and ownership, not just its tokens]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
