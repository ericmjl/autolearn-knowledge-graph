---
type: "evergreen"
title: "Benchmark price falls fastest at SOTA debut"
created_at: "2026-12-23T03:11:53Z"
updated_at: "2026-12-23T03:11:53Z"
inputs: ["notes-on-the-plunging-price-of-thought", "optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone"]
provenance_urls: ["https://epoch.ai/publications/the-plunging-price-of-thought", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://calltothink.com/blog/agent-benchmarks-ignore-cost/"]
refutation_status: "untested"
answers_questions: ["How do builders infer the cost-accuracy frontier when cost is unreported across benchmark papers?"]
---

# Benchmark price falls fastest at SOTA debut

Agent synthesis

The cost of a benchmark score falls fastest right when that score first debuts as SOTA, then slows badly as the score ages. The average price of a given level of performance fell 47% per quarter, or 13x a year, across five benchmarks (FrontierMath tiers 1-3, OTIS Mock AIME 2024-2025, GPQA Diamond, Chess Puzzles, Mystery Game Puzzles) over three years. At the moment a level debuts as SOTA, the drop runs 66% per quarter, 75x a year, and two years later it slows to 32% per quarter, 4.7x a year. The mechanism is a premium-then-churn cycle: the maker of the new SOTA model briefly charges for it, and competitors, open and closed, race in until the price plunges.

According to [[notes-on-the-plunging-price-of-thought|the Epoch AI analysis]], on GPQA Diamond the o3 model scored 75% at 30 cents per question in January 2025, while GPT-5.6 Luna scored the same level at $0.0004 per question eighteen months later, a 725-fold drop. The expense-performance continuum is mapped per model rather than at a single effort level, using the CAISI budget-truncation method: from a high-budget transcript, a question counts as answered at any per-question token budget it was answered within, and unanswered questions score as the guessing probability. That one transcript maps a range of budgets instead of forcing a re-run per effort level.

The frontier is the right object, not the table. Accuracy cannot exceed 100%, and the empirical frontier is a staircase with discontinuous jumps, so credible standard errors are not available; smooth surfaces are fit instead, and standard errors are deliberately not reported. The frontier also overstates real savings, because essentially no user re-checks every available model for each task, so users do not reap the full benefit the cheapest-per-task frontier implies. That is the sharpened form of the joint-optimization rule in [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|the joint-optimization note]]: a builder should read the slope of the cost-accuracy frontier for the score the task actually requires, not the accuracy at the top row.

Buy the accuracy the task requires and ignore the elaborate top row. Price the cheap baseline at the same score before justifying the elaborate agent, and read the just-debuted SOTA score as the least stable price tag in the table.

## Where it comes from

- [[notes-on-the-plunging-price-of-thought|The plunging price of thought]]

## What this builds on

- [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]]
