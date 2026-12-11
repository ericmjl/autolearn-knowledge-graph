---
type: "source-note"
title: "Notes on: Agent Evals in CI: Regression Gates for Trajectories and Tool Calls"
raw: "agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls"
url: "https://it-blue.com/blog/agent-evals-in-ci"
created_at: "2026-12-11T14:03:26Z"
updated_at: "2026-12-11T14:03:26Z"
---

# Notes on: Agent Evals in CI: Regression Gates for Trajectories and Tool Calls

- Source: [[agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls]]
- Link: <https://it-blue.com/blog/agent-evals-in-ci>

## What it says

The Blue IT Systems article argues that agents need a tiered regression-gate design in CI, with the trajectory (tool calls, arguments, and resulting state) as the unit under test rather than the final answer. It layers deterministic checks on every commit, judge-based scoring at merge, and full datasets overnight, keeps an offline dataset of real failures paired with online judges over sampled production traces, tracks per-run cost as a first-class metric, and ties the durable value to a private, versioned suite that grows with every production failure.

## Claims drawn from this source

- **Even with identical input, an agent rarely follows the same path twice.** Classical tests assume one expected output per input, and that contract is too narrow for agents. A prompt change can repair one scenario and silently degrade three others without any unit test failing.
- **Repeatability, not peak capability, is the bottleneck.** In τ-bench (June 2024), GPT-4o solved about 61 percent of retail tasks in a single trial, but requiring eight runs of the same task to succeed (pass^8) drops the rate below 25 percent.
- **The trajectory is the unit under test.** A trajectory is the sequence of tool calls an agent makes, including the generated arguments, plus the state it leaves behind (files, database rows, messages). Single-step evals stop the agent after one decision and inspect that step; full-turn evals run the entire loop and score the final response, trajectory, and state changes as one outcome.
- **Strict sequence matching over-constrains.** Agents reach correct results through valid paths the test author did not anticipate. Exact-order assertions should be reserved for cases where order is a correctness or safety requirement; elsewhere assert that a tool was called, not when.
- **Gates are tiered by latency and cost.** Deterministic checks run on every commit, judge-based scoring runs at merge, and the complete dataset runs overnight. A slow LLM-judge suite loses required status within weeks. The delta from the main-branch baseline matters more than the absolute score, and non-deterministic cases should be rerun (for example three trials with majority pass) so sampling noise is not mistaken for regression.
- **Offline datasets pair with online judges.** Anthropic's guidance (January 2026) says 20 to 50 tasks drawn from real failures are a sufficient start because early changes have large effect sizes. Online judges continuously score sampled production traces against a rubric, and a trace flagged online becomes a new offline case.
- **Judges need calibration.** Score judges at temperature zero, write rubrics that name explicit conditions, and check judge output against human labels before trusting it. An uncalibrated judge produces a number, not a measurement, and judges drift just like the agents they score.
- **Cost per run is a first-class metric.** τ-bench authors reported roughly $0.61 per task and trial ($0.38 for the agent, $0.23 for the simulated user), with 96 percent of the agent's cost in input tokens. A change that doubles tokens per task is a regression even when quality scores hold, and cost ceilings belong in the deterministic tier.
