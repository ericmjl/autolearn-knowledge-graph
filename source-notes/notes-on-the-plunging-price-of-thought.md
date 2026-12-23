---
type: "source-note"
title: "Notes on: The plunging price of thought"
raw: "the-plunging-price-of-thought"
url: "https://epoch.ai/publications/the-plunging-price-of-thought"
created_at: "2026-12-23T03:02:45Z"
updated_at: "2026-12-23T03:02:45Z"
---

# Notes on: The plunging price of thought

- Source: [[the-plunging-price-of-thought]]
- Link: <https://epoch.ai/publications/the-plunging-price-of-thought>

## What it says

Epoch AI tracks the price of thought, the dollar cost to achieve a given level of benchmark performance, across five benchmarks (FrontierMath tiers 1-3, OTIS Mock AIME 2024-2025, GPQA Diamond, Chess Puzzles, Mystery Game Puzzles) over three years. It maps each model's expense-performance continuum via the CAISI methodology, which uses a benchmark transcript at high or no budget to estimate performance under tighter per-question token budgets (a question answered in fewer than X tokens counts toward the budget; unanswered questions score as the guessing probability). The preferred cost-frontier model (Box-Tidwell on log cost) estimates a ~47% per-quarter drop (13x per year) for a fixed level of performance; near SOTA debut the decline runs ~66% per quarter (75x per year) and slows to ~32% per quarter (4.7x per year) two years later. The authors caution that benchmaxxing, imperfect proxy for useful work, three years of data, and averaging choices limit the estimates, and that real users do not stay on the frontier.

## Claims drawn from this source

- **Price of thought falls ~47% per quarter (13x per year).** Across five primary benchmarks over three years, the price for a given level of performance has fallen about 47% per quarter, or 13x per year. Model-free estimates range 43%/quarter (Chess Puzzles) to 53%/quarter (FrontierMath tiers 1-3), matching the Box-Tidwell fit average of 47.0%.
- **Performance that debuts as SOTA costs fall fastest.** At SOTA debut, cost falls 66% per quarter (75x per year) on average across the five primary benchmarks; two years later the rate drops to 32% per quarter (4.7x per year). In three of five primary benchmarks, declines fastest near SOTA, consistent with a brief premium dynamic before competitors catch up.
- **The expense-performance continuum is mapped via the CAISI budget-truncation method.** Given a high-budget transcript, for any per-question token budget X they sum correctly answered questions below X tokens; over a range of budgets this yields a performance curve. They test whether announced low-budget instructions improve low-budget performance; high-effort versions often improve announced low-budget performance but do not outperform low-effort variants under standard unannounced conditions.
- **An 18-month surge in penny-per-question prices.** OpenAI's o3 (Jan 31, 2025) achieved a 75% score on GPQA Diamond at ~30 cents per question; ~18 months later GPT-5.6 Luna scored just as well at 0.0004 cents per question, a 725-fold drop.
- **Open-weight models can be priced directly via rented hardware.** Because open-weight models were not available via dedicated inference APIs, the authors ran them on rented hardware optimized for cost efficiency at reasonable latency, and validated the method on five models also available via API; discrepancy between direct cost and API pricing was less than 30%.
- **Real users rarely stay on the frontier.** The analysis defines the frontier as the cheapest available model at any given time; in the limitations the authors note that essentially no user stays permanently on the cost frontier, checking all available models to find the cheapest fit, so real users do not reap quite the same savings.
- **Auction-like competition concentrates near SOTA among closed-weight models.** In the report's second figure, the most intense price competition near SOTA has been between closed-weight models; in only one of eight traces does the model responsible for the second dot have open weights (QwQ-32B for 25% performance on AIME).
