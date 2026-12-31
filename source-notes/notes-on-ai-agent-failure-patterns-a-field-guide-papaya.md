---
type: "source-note"
title: "Notes on: AI Agent Failure Patterns: A Field Guide | Papaya"
raw: "ai-agent-failure-patterns-a-field-guide-papaya"
url: "https://papaya.fyi/articles/ai-agent-failure-patterns"
created_at: "2026-12-31T01:01:11Z"
updated_at: "2026-12-31T01:01:11Z"
---

# Notes on: AI Agent Failure Patterns: A Field Guide | Papaya

- Source: [[ai-agent-failure-patterns-a-field-guide-papaya]]
- Link: <https://papaya.fyi/articles/ai-agent-failure-patterns>

## What it says

A field guide on the ten failure patterns that show up most in production AI agent traces: false completion, retry loops without strategy change, ignored tool errors, wrong tool or wrong arguments, context bloat, missing context, skipped verification, not knowing when to stop, stale-state decisions, and unsafe writes. Each pattern is described with how it appears in a trace, how to detect it automatically, and the fix that usually works. Patterns are repeatable behaviors that show up far more often in failed runs than successful ones, and MAST's finding is that failure modes are not equally fatal: termination unawareness appears almost exclusively in failed runs, while verification problems appear even in successful runs. Patterns must be measured per business use case, because the same pattern means different things in different workflows, and averaging across workflows hides the one quietly failing.

## Claims drawn from this source

- **False completion appears in 22% of τ²-bench airline runs.** The agent tells the user the booking was changed, refund issued, or ticket updated, but no corresponding write or API call appears in the trace.
- **Retry loops without strategy change are a distinct pattern.** The same tool is called three, five, or ten times with identical or near-identical arguments; each attempt fails the same way.
- **Ignoring errors is the direct route from tool problems to hallucination.** A tool returns an error or empty result and the next message proceeds as if it had succeeded; the model fills the gap with something plausible.
- **MAST failure modes are not equally fatal.** Termination unawareness appears almost exclusively in failed runs, while verification problems show up frequently even in runs that succeeded.
- **Skipped verification hides until failure.** The workflow includes a check, such as confirming eligibility or re-reading final state, but the agent skips it or runs it and ignores the result.
- **Patterns must be measured per business use case.** A support agent handling bookings, cancellations, baggage, insurance, and refunds is really five or six different workflows sharing a model; averaging hides the workflow that quietly fails.
- **Stale-state decisions are intermittent and hard to reproduce by hand.** The agent reads a value early in the run, the world changes, and the agent acts on the old value anyway.
