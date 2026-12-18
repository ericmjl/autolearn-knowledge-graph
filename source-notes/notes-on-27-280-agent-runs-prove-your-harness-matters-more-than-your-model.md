---
type: "source-note"
title: "Notes on: 27,280 Agent Runs Prove Your Harness Matters More Than Your Model"
raw: "27-280-agent-runs-prove-your-harness-matters-more-than-your-model"
url: "https://dev.to/phantom-byte/27280-agent-runs-prove-your-harness-matters-more-than-your-model-57c5"
created_at: "2026-12-18T04:01:57Z"
updated_at: "2026-12-18T04:01:57Z"
---

# Notes on: 27,280 Agent Runs Prove Your Harness Matters More Than Your Model

- Source: [[27-280-agent-runs-prove-your-harness-matters-more-than-your-model]]
- Link: <https://dev.to/phantom-byte/27280-agent-runs-prove-your-harness-matters-more-than-your-model-57c5>

## What it says

FrontierHarness Eval v1.1 ran 22 harness configurations across 5 models on 62 terminal tasks, 4 attempts each, 27,280 runs and 83 billion tokens. The headline is not which model won but how much the harness moves underneath it: the median harness moved eleven of twenty-two places by cost per task when the model changed. The authors argue for benchmarking harness-plus-model pairs on one's own tasks, not models in isolation, and for re-running that eval on every release.

## Claims drawn from this source

- **The median harness moves eleven of twenty-two places by cost per task when the model changes.** The experiment ran 22 harness configurations, 5 models, 62 terminal tasks, 4 attempts each, 27,280 runs and 83 billion tokens; Codex CLI ranked first on cost per task with GLM-5.3 but sixteenth with Kimi-K3.
- **The model sets the level, but cost per task and pass rate correlate only from minus 0.39 to plus 0.22.** A two-way analysis of variance puts 92.8 percent of the cost spread on the model, 2.3 percent on the harness, 4.9 percent on the pair; with four of five models, the most expensive harness per pass passed less often than the cheapest.
- **Steps explain cost, not prompt or tools.** Prompt size, tool count, and cache hit rate did not predict cost per pass; steps did, at plus 0.51, with each trial burning 2.0 to 4.8 million input tokens and mini-SWE-agent still ranking seventeenth of twenty-two at 38 steps per pass.
- **Failed runs mostly end with a confident wrong answer.** About three in four failed runs ended with a confident final answer rather than a timeout, 68 percent with Pi and 82 percent with Codex CLI, which is why review became the bottleneck.
- **Reruns do not explain ranking instability.** Splitting attempts in half, the mean rank correlation is 0.71 within one model but only 0.26 across two models, so the swing is a property of the pair, not noise.
- **64.5 percent of total cost went to trials that did not pass, 52.7 percent to failures, and 11.8 percent to timeouts.** Agents are expensive because they flail, not because they work; a pass the dashboard counts is not necessarily a pass the team pays for.
