---
title: "Supervisor pattern"
---

The supervisor pattern is a multi-agent workflow pattern where a supervisor routes to individual agents, each keeping an independent scratchpad and appending only final responses to a global scratchpad.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "**Supervisor pattern uses independent scratchpads.**"
- [[Evergreen Notes/unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]] — "the supervisor pattern responds by keeping independent scratchpads and appending only final responses to a global scratchpad"

## Relations

- contrasts with [[Entities/Concept/collaborative-shared-scratchpad-designs|collaborative shared-scratchpad designs]] — "in collaborative shared-scratchpad designs, all work is visible to all agents, which can be overly verbose, and sometimes only the final answer is needed; the supervisor pattern responds by keeping independent scratchpads and appending only final responses to a global scratchpad" ([[Evergreen Notes/unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
