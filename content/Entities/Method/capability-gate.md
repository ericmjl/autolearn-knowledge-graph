---
title: "capability gate"
---

A capability gate is a control that makes side-effecting tools unrunnable in a tainted run while leaving read-only tools available.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]] — "Any run that ingests text from an untrusted source raises a monotonic taint flag, all external text flows through a single ingest entry point, and a capability gate drops side-effecting tools"
- [[Evergreen Notes/taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|Taint and a capability gate are the handoff control for untrusted stages]] — "a capability gate that makes side-effecting tools unrunnable in a tainted run"

## Relations

- depends on [[Entities/Concept/taint-flag|Taint flag]] — "a monotonic per-run taint flag, set the moment untrusted text enters the context, plus a capability gate that makes side-effecting tools unrunnable in a tainted run" ([[Evergreen Notes/taint-and-a-capability-gate-are-the-handoff-control-for-untrusted-stages|Taint and a capability gate are the handoff control for untrusted stages]])
- contrasts with [[Entities/Method/detection-heuristics|detection heuristics]] — "Detection heuristics are an alarm, not a lock. Pattern-matching suspicious commands helps but is easily evaded by rephrasing, Base64, other languages, or images, so heuristic hits raise a loud alarm and log, while the capability gate is the thing that stops harm." ([[Source Notes/notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
