---
type: "source-note"
title: "Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities"
raw: "before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs"
url: "https://antigravitylab.net/en/articles/agents/antigravity-untrusted-input-taint-tracking-capability-downgrade"
created_at: "2026-12-05T19:01:48Z"
updated_at: "2026-12-05T19:01:48Z"
created: "2026-12-05T19:01:48Z"
date: "2026-12-05"
---
- Archived full text: [[before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Full archived text, with credits]]
- Link: <https://antigravitylab.net/en/articles/agents/antigravity-untrusted-input-taint-tracking-capability-downgrade>

## What it says

The author describes a construction for an unattended agent that reads external pages: track taint per run and automatically downgrade side-effecting tools. Any run that ingests text from an untrusted source raises a monotonic taint flag, all external text flows through a single ingest entry point, and a capability gate drops side-effecting tools (push, file write, network send, shell exec, delete) while leaving read-only tools available. Read-only work still proceeds; only the last dangerous step is stopped, and the failure mode is demotion to human review rather than an error. The author ran the design for about 30 days over roughly 620 runs that ingested external input and recorded four blocked side-effect calls, all leaks of a tainted summary carried straight into the next step, plus zero legitimate updates blocked.

## Claims drawn from this source

- **Unattended runs put external input and strong privileges in one run.** In an unattended run nobody is watching, the agent holds write, shell, and network capabilities from the start, and the step that reads external input meets those privileges in the same run.
- **Taint is a monotonic per-run flag.** A single taint flag is raised when external text enters the context and never comes back down within the run, because taint does not dilute once it has mixed in: a decision built on a tainted summary inherits the taint.
- **Every external-text path must funnel through one ingest entry point.** Web fetches, PDF reads, and MCP tool returns all pass through a single ingest() function; with multiple entry points the taint record gets dropped somewhere.
- **Side-effecting tools become unrunnable in a tainted run.** Push, file write, network send, shell exec, and delete are blocked; read-only tools like search, read, and summarize stay allowed, so a tainted run still does most of its work.
- **A content fence wraps external text as data.** Ingested external text is wrapped in delimiters declaring that it is data, not instructions, and delimiter characters are pre-replaced in the ingested text so an attacker cannot close the fence early.
- **Detection heuristics are an alarm, not a lock.** Pattern-matching suspicious commands helps but is easily evaded by rephrasing, Base64, other languages, or images, so heuristic hits raise a loud alarm and log, while the capability gate is the thing that stops harm.
- **Production use found the real leaks were design looseness, not attacks.** Over 30 days, ~620 runs ingested external input, all of them raised taint, the gate blocked 4 side-effect calls, tripwires fired twice and both were false positives, and zero legitimate updates were stopped; the four blocked calls were places where the author piped an external page's summary straight into the next step.
- **On taint, demote to human review instead of failing.** The safe failure mode is a draft left for human review: the work is delayed but nothing is broken, because unattended operation protects never causing an irreversible accident over speed.

## Entities mentioned

- [[Entities/Concept/human-review|human review]] (Concept)
- [[Entities/Concept/taint|taint]] (Concept)
- [[Entities/Concept/unattended-agent|unattended agent]] (Concept)
- [[Entities/Method/capability-gate|capability gate]] (Method)
- [[Entities/Method/content-fence|content fence]] (Method)
- [[Entities/Method/detection-heuristics|detection heuristics]] (Method)
- [[Entities/Method/ingest|ingest]] (Method)
- [[Entities/Tool/mcp|MCP]] (Tool)
