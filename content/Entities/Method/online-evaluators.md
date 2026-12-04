---
title: "online evaluators"
---

Online evaluators score traces asynchronously after ingestion, add no latency, return scores after a short delay, and cannot block unsafe responses in flight.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]] — "Online evaluators cannot block unsafe responses in flight. Online evaluators run asynchronously after ingestion"

## Relations

- contrasts with [[Entities/Concept/guardrails|guardrails]] — "Online evaluators cannot block unsafe responses in flight. Online evaluators run asynchronously after ingestion, so they add no latency but scores appear after a short delay; checks that must happen during execution, such as guardrails, go to client-side evaluators" ([[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
