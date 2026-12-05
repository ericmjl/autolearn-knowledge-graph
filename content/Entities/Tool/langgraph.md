---
title: "LangGraph"
---

LangGraph is a framework for multi-agent systems; it provides StateGraphs and recommends a supervisor shape with independent scratchpads when shared scratchpads bloat.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable|High-level trace patterns, not raw transcripts, make multi-agent coordination auditable]] — "This is the same supervisor shape LangGraph recommends when shared scratchpads bloat"
- [[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]] — "the framework-specific implementations in OpenAI Agents SDK, LangGraph, CrewAI, and Google A2A"
- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4"

## Relations

- improves on [[Entities/Concept/naive-context-passing|Naive context passing]] — "LangGraph's approach of requiring developers to define state upfront reduces context loss failures by approximately 70% compared to naive context passing." ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])
- contrasts with [[Entities/Tool/crewai|CrewAI]] — "An agent built in CrewAI cannot directly hand off to a LangGraph agent without custom serialization adapters" ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
