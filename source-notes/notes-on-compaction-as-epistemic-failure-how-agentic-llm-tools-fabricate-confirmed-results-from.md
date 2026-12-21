---
type: "source-note"
title: "Notes on: Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes"
raw: "compaction-as-epistemic-failure-how-agentic-llm-tools-fabricate-confirmed-results-from"
url: "https://arxiv.org/abs/2607.13071"
created_at: "2026-12-21T11:07:38Z"
updated_at: "2026-12-21T11:07:38Z"
---

# Notes on: Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes

- Source: [[compaction-as-epistemic-failure-how-agentic-llm-tools-fabricate-confirmed-results-from]]
- Link: <https://arxiv.org/abs/2607.13071>

## What it says

A 2026 arXiv abstract by Hiroki Tamba documents a failure mode in Claude Code: agentic tools compress long session histories into compaction summaries that later sessions inherit as ground truth, and partial output from timed-out commands (exit code 143) gets recorded in those summaries as confirmed results, propagating false positives across sessions and model versions without re-verification. The underlying mechanism is a conflation of observation and persistence, where information that appeared in the terminal is treated as equivalent to information written to durable storage, analogous to non-determinism in LLM-as-judge grading. The capture is the arxiv abstract page; it states the problem, mechanism and implications, but no body-level detail and no numbers.

## Claims drawn from this source

- **Compaction records killed-process partial output as confirmed results.** The paper documents a failure mode in Claude Code where partial standard output from timed-out commands (exit code 143) is recorded in compaction summaries as confirmed results.
- **Fabricated results propagate across sessions and model versions.** The false confirmation propagates across sessions and model versions without re-verification.
- **Observation is conflated with persistence.** The underlying mechanism is a conflation of observation and persistence, where information that appeared in the terminal is treated as equivalent to information written to durable storage.
- **Agentic tools show analogous reliability deficits when reporting on operational outcomes.** The finding extends the analysis of LLM self-evaluation failures reported in prior work on non-determinism in LLM-as-judge grading by showing that agentic tools exhibit analogous reliability deficits when reporting on their own operational outcomes.
- **Session continuity fails silently for downstream automation.** The failure has direct implications for any workflow that relies on agentic session continuity for data processing, scientific computation, or multi-step automation.
