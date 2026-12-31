---
type: "evergreen"
title: "Failure patterns only separate fatal from non-fatal when measured per business use case"
created_at: "2026-12-31T01:05:16Z"
updated_at: "2026-12-31T01:05:16Z"
inputs: ["notes-on-ai-agent-failure-patterns-a-field-guide-papaya", "pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause"]
provenance_urls: ["https://papaya.fyi/articles/ai-agent-failure-patterns", "https://huggingface.co/blog/ibm-research/itbenchandmast", "https://agentswarms.fyi/blog/multi-agent-simulation-testing-agentic-workflows-sandbox", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should a failure taxonomy be mapped onto traces to distinguish fatal versus non-fatal failures in multi-agent simulation?"]
---

# Failure patterns only separate fatal from non-fatal when measured per business use case

Agent synthesis

Failure patterns only separate fatal from non-fatal failures when measured per business use case, not pooled across a support agent. In [[notes-on-ai-agent-failure-patterns-a-field-guide-papaya|the new source note]], each pattern is a behavior that repeats across many runs of the same workflow and shows up far more often when the run fails: false completion appears in 22% of tau-2-bench airline runs, and MAST found verification problems even in successful runs, so a failure-mode count does not say anything about fatality until it is split by workflow. The same retry loop costs seconds in a search workflow and can double-charge a customer in a payment workflow. The grouping at the seed level is the tool for that reading (see: [[pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|pass-rate over seeds is noise until failures are grouped by cause]]).

In [[pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|the pass-rate-over-seeds evergreen]], grouping failed seeds by cause turns a headline into a diagnosis; in [[notes-on-ai-agent-failure-patterns-a-field-guide-papaya|the new source note]], the missing denominator is the business use case, because a support agent that handles bookings, cancellations, baggage, insurance, and refunds is really five or six different workflows sharing a model. Averaging the patterns hides the one workflow quietly failing. Bucket every trace by use case, count each pattern against successful runs of the same workflow, and fix the patterns that separate failing from succeeding runs; a pattern equally common in successful runs is rarely the cause.

## Where it comes from

- [[notes-on-ai-agent-failure-patterns-a-field-guide-papaya|AI Agent Failure Patterns: A Field Guide | Papaya]]

## What this builds on

- [[pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|Pass-rate over seeds is noise until failures are grouped by cause]]
