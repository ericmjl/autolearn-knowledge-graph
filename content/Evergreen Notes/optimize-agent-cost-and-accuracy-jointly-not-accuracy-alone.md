---
type: "evergreen"
title: "Optimize agent cost and accuracy jointly, not accuracy alone"
created_at: "2026-11-21T03:02:24Z"
updated_at: "2026-12-02T23:04:47Z"
inputs: ["notes-on-ai-agents-that-matter-kapoor-stroebl-siegel-nadgir-narayanan", "notes-on-building-effective-agents-anthropic", "notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters"]
provenance_urls: ["https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://calltothink.com/blog/agent-benchmarks-ignore-cost/"]
refutation_status: "untested"
answers_questions: ["How do you jointly optimize agent cost and accuracy in practice, what objective does the optimizer actually minimize?"]
created: "2026-11-21T03:02:24Z"
date: "2026-11-21"
---
Agent synthesis

Accuracy-only benchmarking makes state-of-the-art agents needlessly complex and costly, so cost and accuracy should be optimized jointly rather than traded blindly. The mechanism is that a narrow accuracy focus rewards complexity and misattributes gains, pushing agents toward heavier architectures than the task requires; joint optimization finds configurations that hold accuracy while cutting cost, and the right objective is dollars per task relative to accuracy, not accuracy alone.

In "AI Agents That Matter (Kapoor, Stroebl, Siegel, Nadgir, Narayanan)," the authors argue that current benchmarks narrowly focus on accuracy, making state-of-the-art agents needlessly complex and costly, and that this focus leads the community to mistaken conclusions about the sources of accuracy gains. The Call to Think essay sharpens the operating point: on HumanEval, LATS scored 88.0% at $134.50 per run while direct GPT-4 scored 89.6% at $1.93, retry scored 92.0% at $2.51, and escalation scored 85.0% for twenty-seven cents, a two-orders-of-magnitude spread at near-identical accuracy, with the cost unreported across the underlying papers. The audience decides the objective: accuracy at fixed compute serves the lab studying a model, but a downstream builder cares about dollar cost relative to accuracy.

The two sources converge on one rule: read the leaderboard as an accuracy-versus-cost frontier, ask what the top row cost, buy the accuracy the task actually requires rather than the most there is, and build the cheap baseline (retry, warm with examples, escalate from a small model) first so the elaborate agent must beat it on dollars, not vibes. In "Building effective agents (Anthropic)," the same logic appears from the design side: simple, composable patterns deliver comparable performance at lower cost, and complexity belongs only after it demonstrably improves outcomes.

Start with a retry or escalate baseline, measure accuracy per dollar rather than accuracy alone, and reserve the elaborate architecture for tasks where it beats the cheap baseline on cost-adjusted grounds (see: eval-driven model routing keeps agents on the cost-accuracy frontier).

## Where it comes from

- [[notes-on-ai-agents-that-matter-kapoor-stroebl-siegel-nadgir-narayanan|AI Agents That Matter (Kapoor, Stroebl, Siegel, Nadgir, Narayanan)]]
- [[notes-on-building-effective-agents-anthropic|Building effective agents (Anthropic)]]
- [[notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|Eval-driven model routing keeps agents on the cost-accuracy frontier]]: Note A builds on Note B's joint cost/accuracy framing by adding the eval suite as the decision layer and concrete routing strategies.

## Entities mentioned

- [[Entities/Concept/accuracy-versus-cost-frontier|accuracy-versus-cost frontier]] (Concept)
- [[Entities/Concept/retry|Retry]] (Concept)
- [[Entities/Method/escalation|escalation]] (Method)
- [[Entities/Method/lats|LATS]] (Method)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Dataset/humaneval|HumanEval]] (Dataset)
- [[Entities/Metric/accuracy-per-dollar|accuracy per dollar]] (Metric)
- [[Entities/Paper/ai-agents-that-matter|AI Agents That Matter]] (Paper)
- [[Entities/Paper/building-effective-agents|Building effective agents]] (Paper)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
