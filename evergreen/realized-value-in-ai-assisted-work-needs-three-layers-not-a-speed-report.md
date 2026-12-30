---
type: "evergreen"
title: "Realized value in AI-assisted work needs three layers, not a speed report"
created_at: "2026-12-30T17:05:51Z"
updated_at: "2026-12-30T17:05:51Z"
inputs: ["notes-on-how-to-measure-ai-performance-in-software-engineering", "surveys-overstate-ai-productivity-because-they-measure-speed-not-value"]
provenance_urls: ["https://getdx.com/blog/measure-ai-impact/", "https://metr.org/blog/2026-05-11-ai-usage-survey/", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["How should you measure realized value in AI-assisted work, beyond self-reported speed?"]
---

# Realized value in AI-assisted work needs three layers, not a speed report

Agent synthesis

Self-reported speed is not realized value. Developers in [[notes-on-how-to-measure-ai-performance-in-software-engineering|the DX 400-company analysis]] report about 3.9 hours saved per week, yet median PR throughput rose only about 8% after a 65% jump in AI usage, with most organizations landing in the 5-15% band. Three layers separate the story: utilization (are tools used), impact (is performance improving), and cost (does the return justify the spend). Any one layer alone produces a misleading picture.
Usage frequency is the strongest throughput indicator. Daily AI users ship 2.4 PRs per week against 1.5 for non-users, and the throughput gap holds steady quarter over quarter. The sharpest impact measure is same-engineer comparison against the pre-AI baseline, which strips out tenure, seasonality, and team composition. One financial-services company measured a 30% year-over-year throughput gain for AI users against 5% for non-adopters. Quality is the layer teams most often skip: Change Failure Rate sits at a 4% industry benchmark, and some organizations saw defects rise almost 2 percentage points since adoption, shipping 50% more defects than before.
According to [[surveys-overstate-ai-productivity-because-they-measure-speed-not-value|the survey note]], perceived uplift and realized value diverge across expertise, and the speed question produces headline numbers that overstate gains. The instrument that closes that gap is cohorts by usage frequency, a per-engineer pre-AI baseline, and quality gates on Change Failure Rate, Change Confidence, and code maintainability beside the output metrics. The two combine into a checklist rather than a single score.
Start with utilization for 3-6 months to clear the learning curve, then track impact and cost together, gate on quality alongside throughput, and treat high time savings with flat throughput as a reinvestment signal, not a failure. Measure the full SDLC rather than the code-generation step, because coding is only about 14% of a developer's day.

## Where it comes from

- [[notes-on-how-to-measure-ai-performance-in-software-engineering|How to measure AI performance in software engineering]]

## What this builds on

- [[surveys-overstate-ai-productivity-because-they-measure-speed-not-value|Surveys overstate AI productivity because they measure speed, not value]]
