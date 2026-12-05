---
title: "Side-effecting tools"
---

Side-effecting tools are tools that perform actions such as push, file write, network send, shell exec or delete; a capability gate makes them unrunnable while read-only tools stay available.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|Taint and a capability gate are the handoff control for untrusted stages]] — "Side-effecting tools like push, file write, and network send become unrunnable"

## Relations

- contrasts with [[Entities/Concept/read-only-tools|Read-only tools]] — "Side-effecting tools like push, file write, and network send become unrunnable while read-only tools stay allowed" ([[Evergreen Notes/taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|Taint and a capability gate are the handoff control for untrusted stages]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
