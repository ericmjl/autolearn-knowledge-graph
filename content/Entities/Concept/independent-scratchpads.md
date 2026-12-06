---
title: "independent scratchpads"
---

Independent scratchpads are per-agent working records used in the supervisor pattern, where agents keep their own scratchpads and append only final responses to a global scratchpad, keeping coordination free while the record stays clean.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable|High-level trace patterns, not raw transcripts, make multi-agent coordination auditable]] — "independent scratchpads, final responses only in the global one"
- [[Evergreen Notes/independent-oversight-roles-not-shared-visibility-keep-agents-honest|Independent oversight roles, not shared visibility, keep agents honest]] — "supervisors respond by keeping independent scratchpads"
- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "**Supervisor pattern uses independent scratchpads.**"
- [[Evergreen Notes/unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]] — "keeping independent scratchpads"

## Relations

- contrasts with [[Entities/Concept/shared-scratchpad|shared scratchpad]] — "The shared scratchpad fails the same way on the state side: everything visible to all agents is verbose and hard to audit, which is why supervisors respond by keeping independent scratchpads" ([[Evergreen Notes/independent-oversight-roles-not-shared-visibility-keep-agents-honest|Independent oversight roles, not shared visibility, keep agents honest]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
