---
title: "Sufficiency gates"
---

Sufficiency gates are checks in an agentic loop that decide whether the context already in hand is enough before adding another hop, keeping the loop's cost viable; they become reliable when the runtime owns a budget contract enforcing limits on queries, branches, sources, documents, evidence tokens, model calls, wall-clock time, and estimated cost.

**Type:** Concept  
**Also called:** sufficiency gate  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/budget-contracts-turn-sufficiency-gates-into-a-termination-condition|Budget contracts turn sufficiency gates into a termination condition]] — "Sufficiency gates become reliable only when the loop has a budget contract the runtime owns"
- [[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]] — "The sufficiency gate is what keeps the agentic loop's cost viable."
- [[Evergreen Notes/sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]] — "Sufficiency gates bound multi-hop retrieval loops by turning the gate into the loop's termination condition."
- [[Evergreen Notes/sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]] — "Sufficiency gates, not relevance scores, keep grounded agents from hallucinating."

## Relations

- depends on [[Entities/Concept/budget-contract|Budget contract]] — "Sufficiency gates become reliable only when the loop has a budget contract the runtime owns" ([[Evergreen Notes/budget-contracts-turn-sufficiency-gates-into-a-termination-condition|Budget contracts turn sufficiency gates into a termination condition]])
- depended on by [[Entities/Concept/agentic-loop|agentic loop]] — "The sufficiency gate is what keeps the agentic loop's cost viable." ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
