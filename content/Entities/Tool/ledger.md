---
title: "LEDGER"
---

LEDGER is a system that builds a layered trace graph over observed agent sessions, turning messages, tool calls, tool results, file interactions and artifacts into trace records and nodes so a reviewer can move from a final claim back to the actions, artifacts and checks behind it.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents|Notes on: LEDGER: Claim-to-Evidence Trace Graphs for Auditing LLM Agents]] — "The LEDGER system, from a 2026 arXiv paper, builds a layered trace graph over observed agent sessions"
- [[Evergreen Notes/trace-graphs-make-agent-audit-a-backward-walk-from-claim-to-evidence|Trace graphs make agent audit a backward walk from claim to evidence]] — "The authors of the LEDGER paper capture an unmodified interactive session with a sidecar tracer"

## Relations

- contrasts with [[Entities/Dataset/telbench-drift|TELBench/DRIFT]] — "TELBench/DRIFT tracks when a claim is introduced, when it becomes consequential, and which later spans reuse it; LEDGER starts from a similar final conclusion and walks support edges through the work that produced it." ([[Evergreen Notes/trace-graphs-make-agent-audit-a-backward-walk-from-claim-to-evidence|Trace graphs make agent audit a backward walk from claim to evidence]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
