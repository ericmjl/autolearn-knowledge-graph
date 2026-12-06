---
title: "Supervisor pattern"
---

The Supervisor pattern is a multi-agent workflow pattern in which agents keep independent scratchpads, append only final responses to a global scratchpad, and are routed to by a supervisor.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "**Supervisor pattern uses independent scratchpads.**"
- [[Evergreen Notes/unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]] — "the supervisor pattern responds by keeping independent scratchpads and appending only final responses to a global scratchpad"

## Relations

- contrasts with [[Entities/Concept/collaborative-shared-scratchpad-designs|collaborative shared-scratchpad designs]] — "in collaborative shared-scratchpad designs, all work is visible to all agents, which can be overly verbose, and sometimes only the final answer is needed; the supervisor pattern responds by keeping independent scratchpads and appending only final responses to a global scratchpad" ([[Evergreen Notes/unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
