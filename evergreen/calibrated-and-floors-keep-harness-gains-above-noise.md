---
type: "evergreen"
title: "Calibrated σ and τ floors keep harness gains above noise"
created_at: "2026-12-11T01:12:22Z"
updated_at: "2026-12-11T01:12:22Z"
inputs: ["notes-on-rsi-ventures-the-resolution-hypothesis", "regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks", "notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses"]
provenance_urls: ["https://lineshogan.github.io/resolution-hypothesis/", "https://arxiv.org/html/2609.24972v1", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How does the noise-adjusted floor in regularized harness selection get calibrated across runs?"]
---

# Calibrated σ and τ floors keep harness gains above noise

Agent synthesis

A selection floor for harness evolution is a measurement, not a constant: it must sit at the variance of the signal it scores, captured as rollout noise (σ²) plus run-to-run drift (τ²). A candidate that clears a fixed margin without accounting for that variance can still be a lucky draw, and a floor calibrated to the signal's own variance turns the difference into an honest gate.

In [[notes-on-rsi-ventures-the-resolution-hypothesis|the resolution-hypothesis source note]], frozen-weight edits act through noisy multi-turn rollouts, so a gain below one single-run SD hides in the noise. Greedy acceptance inflates in-loop validation by +6.9 to +9.0 pp while 8x re-evaluation shows only +0.35 to -3.21 pp, and τ² grows to 4.2-24.5 pp² across rounds. In 171 results across 9 papers, 0 report any variance, so the median 3.4 pp margin falls below single-run SD more than 60% of the time. Raising validation to 16x restores gains (mean 61.4% to 64.4%, best run 64.8% to 72.7%), and programmatic behavioral diagnostics carry 13x to 57x less noise than binary verdicts.

In [[notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|the RRSI source note]], the floor δ is calibrated from repeated evaluations of the unchanged base harness in the same window, so no gain can be attributed to drift in the evaluation infrastructure, and a candidate must beat Delta S > delta before it becomes permanent. [[regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|The RRSI evergreen]] ties that rule to regularized selection: noise-adjusted floors stop the loop from promoting benchmark-specific gains dressed as real improvement. The rule and the calibration converge on one test: the floor is a property of the measurement, not of the benchmark.

Measure σ and τ before trusting a harness gain, track τ² across rounds as the drift alarm, and prefer low-variance behavioral checks over binary verdicts when the budget cannot afford many rollouts. If the floor cannot be measured, treat the gain as unproven and log it as contaminated.

## Where it comes from

- [[notes-on-rsi-ventures-the-resolution-hypothesis|RSI Ventures · The Resolution Hypothesis]]
- [[notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]]

## What this builds on

- [[regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]]
