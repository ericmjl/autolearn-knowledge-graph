---
title: "Trace Records"
---

Trace Records are deterministic records produced from an agent session's messages, tool calls, tool results, file interactions and artifacts. They serve as the substrate for the layered trace graph used in agent audit.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents|Notes on: LEDGER: Claim-to-Evidence Trace Graphs for Auditing LLM Agents]] — "Trace Records come from deterministic transcript parsing and hook-event logs (Codex SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PermissionRequest, Stop)."
- [[Evergreen Notes/trace-graphs-make-agent-audit-a-backward-walk-from-claim-to-evidence|Trace graphs make agent audit a backward walk from claim to evidence]] — "messages, tool calls, tool results, file interactions and artifacts become deterministic Trace Records"

## Relations

- depends on [[Entities/Method/deterministic-transcript-parsing|deterministic transcript parsing]] — "Trace Records come from deterministic transcript parsing and hook-event logs (Codex SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PermissionRequest, Stop)." ([[Source Notes/notes-on-ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents|Notes on: LEDGER: Claim-to-Evidence Trace Graphs for Auditing LLM Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
