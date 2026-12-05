---
title: "mk0r"
---

mk0r is a tool that runs one Claude Code subprocess per session inside the E2B sandbox, reusing it across turns with one git tree at /app and one commit per turn.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/focused-agents-hold-together-through-artifacts-not-prose|Focused agents hold together through artifacts, not prose]] — "mk0r writes the contract into its source: one Claude Code subprocess per session, one git tree at /app, one commit per turn via commitTurn in src/core/e2b.ts:1759 that runs git add -A, commit -q -m, and rev-parse HEAD"
- [[Source Notes/notes-on-multi-agent-coordination-drift-the-cheapest-fix-is-not-fanning-out|Notes on: Multi Agent Coordination Drift: The Cheapest Fix Is Not Fanning Out]] — "mk0r runs one Claude Code subprocess per session"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
