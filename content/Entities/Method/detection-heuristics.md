---
title: "detection heuristics"
---

Detection heuristics are pattern-matching checks for suspicious commands that raise a loud alarm and log, but are easily evaded and are not a lock.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]] — "Detection heuristics are an alarm, not a lock."
- [[Evergreen Notes/taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|Taint and a capability gate are the handoff control for untrusted stages]] — "Treat detection heuristics as a loud alarm, never as the stop"

## Relations

- contrasts with [[Entities/Method/capability-gate|capability gate]] — "Detection heuristics are an alarm, not a lock. Pattern-matching suspicious commands helps but is easily evaded by rephrasing, Base64, other languages, or images, so heuristic hits raise a loud alarm and log, while the capability gate is the thing that stops harm." ([[Source Notes/notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
