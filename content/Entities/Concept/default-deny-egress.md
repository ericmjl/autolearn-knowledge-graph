---
title: "default-deny egress"
---

Default-deny egress is a property where outbound network access is denied by default and must be enforced outside the sandbox boundary, since an isolated agent with unrestricted egress can still send out anything it can read.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-using-claude-code-dangerously-skip-permissions-safely-vercel|Notes on: Using Claude Code dangerously skip permissions safely - Vercel]] — "Default-deny egress must be enforced outside the boundary"

## Relations

- depends on [[Entities/Tool/sandbox-firewall|sandbox firewall]] — "Default-deny egress works only if the agent can't edit the rules, so the sandbox firewall runs on the host outside the microVM" ([[Source Notes/notes-on-using-claude-code-dangerously-skip-permissions-safely-vercel|Notes on: Using Claude Code dangerously skip permissions safely - Vercel]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
