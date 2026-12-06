---
title: "CrewAI"
---

CrewAI is a higher-level framework for multi-agent systems, compared with LangGraph's lower-level controllability; it is also noted for silent Python pickle deserialization that can propagate malformed state downstream.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]] — "the framework-specific implementations in OpenAI Agents SDK, LangGraph, CrewAI, and Google A2A"
- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "CrewAI is higher-level and LangGraph offers lower-level controllability"
- [[Evergreen Notes/typed-handoff-payloads-validated-at-both-ends-carry-state-without-transcripts|Typed handoff payloads, validated at both ends, carry state without transcripts]] — "silent Python pickle deserialization in CrewAI propagates malformed state downstream before anyone notices"

## Relations

- contrasts with [[Entities/Tool/langgraph|LangGraph]] — "An agent built in CrewAI cannot directly hand off to a LangGraph agent without custom serialization adapters" ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])
- contrasts with [[Entities/Tool/langgraph|LangGraph]] — "CrewAI is higher-level and LangGraph offers lower-level controllability" ([[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
