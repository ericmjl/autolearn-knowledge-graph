---
type: "source-note"
title: "Notes on: AI Cost Anomaly Detection That Catches Real Problems"
raw: "ai-cost-anomaly-detection-that-catches-real-problems"
url: "https://projectcozy.me/blog/ai-cost-anomaly-detection"
created_at: "2026-12-29T15:01:26Z"
updated_at: "2026-12-29T15:01:26Z"
---

# Notes on: AI Cost Anomaly Detection That Catches Real Problems

- Source: [[ai-cost-anomaly-detection-that-catches-real-problems]]
- Link: <https://projectcozy.me/blog/ai-cost-anomaly-detection>

## What it says

ProjectCOZY lays out what a real LLM cost anomaly looks like in the token primitives (input, output, cached input, request count) and how to alert on it: per-workload rolling medians, rate-of-change rather than absolute ceilings, unit-of-work metrics to separate runaway loops from legitimate growth, and a page/digest split based on whether a human can act in ten minutes.

## Claims drawn from this source

- **Each anomaly has a distinct fingerprint across input, output, cached input, and request count.** A runaway loop shows rising request count with flat cost per request and rising input per request; a caching regression shows unchanged request count and output with jumping uncached input; context bloat shows flat request counts with input per request stepping up; a reasoning-model switch shows output per request rising several-fold with input unchanged.
- **Baseline each tagged workload separately, not the account.** Account-level spend sums nightly jobs, interactive assistants, CI bots, and developers; their variances add and a threshold sensitive to one workload fires constantly. A nightly batch with near-constant volume can carry a tight 50 percent band while an interactive workload needs a much wider one.
- **Rate-of-change thresholds beat absolute ceilings.** A static dollar ceiling is either too high (a tenfold Sunday anomaly passes) or too low (fires every busy day); it also needs revision as the team grows. Comparing the current hour against the median of the same hour on the same weekday over the past four weeks gives a scale-free ratio.
- **Use the median, not the mean.** A single previous incident inflates a mean baseline and blinds the alert to the next one; the median over the same hour-of-week over four weeks resists that inflation.
- **Cost per unit of work separates runaway loops from legitimate growth.** If tokens per hour triple and cost per agent run holds steady, the team is doing three times the work; if tokens triple while runs per hour stay flat, each run got more expensive, which is almost always a defect.
- **The turn-ceiling tail catches loops early.** A healthy workload has most runs finishing in a handful of turns with a thin tail; a looping workload piles runs up at the configured ceiling. Alerting on the share of runs that hit the turn ceiling catches the defect before token numbers move much.
- **Page only on what a human can act on in ten minutes.** Page on hourly spend rate above a hard multiple of baseline for a single workload, turn-ceiling share crossing a few percent, and cached-input fraction collapse; leave week-over-week drift, model-mix changes, retry creep, and the ten most expensive runs to a daily digest.
- **Rate-of-change detection is blind to slow drift.** A prompt growing ten percent per sprint, steadily more chunks per retrieval, or gradual adoption of a pricier model never trips a ratio; catching these needs a monthly comparison of cost per unit of work against the figure from three months ago, reviewed by a person.
