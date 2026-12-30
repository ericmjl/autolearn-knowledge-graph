---
type: "source-note"
title: "Notes on: How to measure AI performance in software engineering"
raw: "how-to-measure-ai-performance-in-software-engineering"
url: "https://getdx.com/blog/measure-ai-impact/"
created_at: "2026-12-30T17:01:57Z"
updated_at: "2026-12-30T17:01:57Z"
---

# Notes on: How to measure AI performance in software engineering

- Source: [[how-to-measure-ai-performance-in-software-engineering]]
- Link: <https://getdx.com/blog/measure-ai-impact/>

## What it says

DX analysis of 400+ companies argues that measuring AI performance in software engineering needs three layers (utilization, impact, cost) tracked together, because developers report about 3.9 hours per week saved while median PR throughput rises only about 8% (most organizations in the 5-15% range) amid a 65% jump in AI usage. Usage frequency is the strongest throughput indicator: daily users ship 2.4 PRs/week vs 1.5 for non-users, daily users merge 60% more PRs than non-users, and the most rigorous impact measure is same-engineer comparison against each engineer's own pre-AI baseline (one financial-services company found a 30% throughput gain vs 5% among non-adopters). Quality is the most overlooked dimension: Change Failure Rate is the clearest signal, with an industry benchmark of 4% and some teams shipping 50% more defects after adoption. The article names five structural reasons gains fall short of vendor expectations (coding is only ~14% of a day, review and integration bottlenecks, social friction, skill gaps, lack of institutional context) and warns about false velocity: activity gains that never convert into proportional business outcomes.

## Claims drawn from this source

- **Measuring AI impact needs utilization, impact, and cost layers together.** Tracking any one layer produces a misleading picture. Utilization tells whether AI is being used; impact tells whether it is working; cost tells whether the return justifies the investment.
- **Self-reported time savings do not translate into proportional throughput.** Developers report saving an average of 3.9 hours per week, but median PR throughput rose about 8% as AI usage increased 65%; most organizations landed in the 5-15% range.
- **Usage frequency is the strongest throughput indicator.** In Q1 2026, daily AI users averaged 2.4 PRs/week, weekly users 1.9, monthly users 1.6, and non-users 1.5. The throughput gap between heavy and light users held steady quarter over quarter.
- **Same-engineer analysis is the gold standard for isolating AI impact.** Comparing engineers against their own pre-AI baseline eliminates confounders like tenure, seasonality, and team composition. One financial-services company found engineers using AI showed a 30% YoY increase in PR throughput vs 5% among non-adopters.
- **Quality is the most overlooked dimension and Change Failure Rate the clearest signal.** The industry benchmark sits at 4% Change Failure Rate; some companies saw defect rates increase almost 2 percentage points since AI adoption, shipping 50% more defects than before.
- **Coding is only about 14% of a developer's day.** Accelerating a 14% share of the day yields modest overall gains; even halving code time would not move the overall needle significantly. Leading organizations measure the full SDLC, not just code generation.
- **Shadow AI undercounts actual usage in telemetry-only programs.** Developers with no enterprise AI tool telemetry still report meaningful time savings and AI-authored code, so enterprise-only monitoring undercounts real usage and misattributes the gains it captures.
- **High time savings with flat throughput signals reinvestment, not failure.** Developers reinvest saved time into better architecture, deeper learning, and harder problems; but saved time can also be consumed downstream by review and integration bottlenecks that have not scaled with code velocity.
