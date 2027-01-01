---
type: "source-note"
title: "Notes on: Your trace sample is probably hiding the incident you need"
raw: "your-trace-sample-is-probably-hiding-the-incident-you-need"
url: "https://qabattle.com/blog/production-agent-trace-evaluation-sampling"
created_at: "2027-01-01T17:01:25Z"
updated_at: "2027-01-01T17:01:25Z"
---

# Notes on: Your trace sample is probably hiding the incident you need

- Source: [[your-trace-sample-is-probably-hiding-the-incident-you-need]]
- Link: <https://qabattle.com/blog/production-agent-trace-evaluation-sampling>

## What it says

The guide argues that a uniform production trace sample answers what ordinary traffic looks like while hiding the rare paths that drive release risk, and that the fix is a three-decision sampling design (capture, payload policy, evaluation selection), explicit strata for rare behaviors, an independent population ledger, and an audit that separates selection loss from export delay and join failures.

## Claims drawn from this source

- **A uniform sample hides rare failures.** Agent traffic is lopsided while release risk sits in rare tools, long conversations, handoffs, retries, denied actions, and new workflow versions; a small uniform sample can be statistically tidy yet erase every case the QA team cares about.
- **Sampling is three separate decisions.** Capture decides whether the trace exists, payload policy decides whether model and tool inputs and outputs are included, and evaluation selection decides which available traces are graded; a grading filter cannot recover a run whose tracing was disabled.
- **An independent ledger is the denominator.** Use a request log recording a safe request ID, timestamp, workflow version, route, experiment cohort, and coarse outcome as the population ledger, since the only count of production requests from the tracing system makes disabled or dropped traces invisible by definition.
- **Deterministic bucketing beats random selection.** Hash a stable, nonsecret identifier into a fixed range and include a configured portion of that range; the same request stays selected on collector retry and two services implementing the same policy can agree.
- **Strata must be built around behaviors.** For agents, behavior includes tool choice, handoff path, conversation length band, retry state, guardrail result, and deployment cohort; each critical failure stratum keeps matched successful examples from the same route, workflow version, region, and input shape.
- **Two legitimate architectures.** At lower volume, capture safe trace structure broadly with trace_include_sensitive_data=False then select a stratified set for grading; at higher volume or stricter data controls, head-sample capture and accept that some incidents will only have request logs.
- **Missing traces need distinct causes.** Tracing may be disabled by policy, the run may not have reached instrumented code, an exporter may not have delivered yet, a trace may lack the tool span needed for grading, or a dashboard filter may exclude the workflow; diagnose with IDs and timestamps, not by refreshing the page.
- **Sampling answers population coverage, not completeness.** A captured trace that joins cleanly can still record an incomplete payload; sampling audits establish population coverage, while separate instrumentation contract tests must establish trace completeness.
