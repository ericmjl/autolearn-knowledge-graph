---
title: "Hierarchical state storage"
---

Hierarchical state storage is a real-time way to keep state across tiers, using systems such as Redis or PostgreSQL, so handoffs preserve fidelity under hard token budgets and reduce multi-agent failures.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]] — "Hard token limits per handoff boundary plus hierarchical state storage (Redis, PostgreSQL) in real time preserve fidelity without violating budgets"
- [[Evergreen Notes/typed-handoff-payloads-validated-at-both-ends-carry-state-without-transcripts|Typed handoff payloads, validated at both ends, carry state without transcripts]] — "Hard token budgeting plus hierarchical state storage in Redis or PostgreSQL prevents 60-80% of failures"

## Relations

- has part [[Entities/Tool/postgresql|PostgreSQL]] — "Hard token limits per handoff boundary plus hierarchical state storage (Redis, PostgreSQL) in real time preserve fidelity without violating budgets" ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])
- has part [[Entities/Tool/redis|Redis]] — "Hard token limits per handoff boundary plus hierarchical state storage (Redis, PostgreSQL) in real time preserve fidelity without violating budgets" ([[Source Notes/notes-on-agent-handoff-protocols-4-patterns-for-multi-ai-systems|Notes on: Agent Handoff Protocols: 4 Patterns for Multi-AI Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
