---
title: "LangGraph"
---

LangGraph is a framework for multi-agent workflows that uses an explicit graph/transition-probability model, is LangChain/LangSmith-integrated, and offers lower-level controllability.

**Type:** Tool  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable|High-level trace patterns, not raw transcripts, make multi-agent coordination auditable]] — "This is the same supervisor shape LangGraph recommends when shared scratchpads bloat"
- [[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]] — "the framework-specific implementations in OpenAI Agents SDK, LangGraph, CrewAI, and Google A2A"
- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4"
- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "LangGraph uses an explicit graph/transition-probability model"
- [[Evergreen Notes/typed-handoff-payloads-validated-at-both-ends-carry-state-without-transcripts|Typed handoff payloads, validated at both ends, carry state without transcripts]] — "LangGraph's upfront state schema cuts context-loss failures by roughly 70% compared with naive context passing"
- [[Evergreen Notes/unstructured-dialogue-trades-coordination-for-observability|Unstructured dialogue trades coordination for observability]] — "LangGraph: Multi-Agent Workflows (LangChain) adds the state-side cost"

## Relations

- contrasts with [[Entities/Tool/autogen|AutoGen]] — "LangGraph uses an explicit graph/transition-probability model rather than Autogen's conversation framing" ([[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]])
- contrasts with [[Entities/Tool/crewai|CrewAI]] — "CrewAI is higher-level and LangGraph offers lower-level controllability" ([[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]])
- improves on [[Entities/Concept/naive-context-passing|Naive context passing]] — "LangGraph's approach of requiring developers to define state upfront reduces context loss failures by approximately 70% compared to naive context passing." ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])
- improves on [[Entities/Concept/naive-context-passing|Naive context passing]] — "LangGraph's upfront state schema cuts context-loss failures by roughly 70% compared with naive context passing" ([[Evergreen Notes/typed-handoff-payloads-validated-at-both-ends-carry-state-without-transcripts|Typed handoff payloads, validated at both ends, carry state without transcripts]])
- contrasts with [[Entities/Tool/crewai|CrewAI]] — "An agent built in CrewAI cannot directly hand off to a LangGraph agent without custom serialization adapters" ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
