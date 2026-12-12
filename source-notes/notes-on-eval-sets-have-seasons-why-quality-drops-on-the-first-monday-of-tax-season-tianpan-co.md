---
type: "source-note"
title: "Notes on: Eval Sets Have Seasons: Why Quality Drops on the First Monday of Tax Season - TianPan.co"
raw: "eval-sets-have-seasons-why-quality-drops-on-the-first-monday-of-tax-season-tianpan-co"
url: "https://tianpan.co/blog/2026/04/28/eval-sets-have-seasons-tax-monday-traffic-drift"
created_at: "2026-12-12T12:03:30Z"
updated_at: "2026-12-12T12:03:30Z"
---

# Notes on: Eval Sets Have Seasons: Why Quality Drops on the First Monday of Tax Season - TianPan.co

- Source: [[eval-sets-have-seasons-why-quality-drops-on-the-first-monday-of-tax-season-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/28/eval-sets-have-seasons-tax-monday-traffic-drift>

## What it says

The source argues that an eval set is not a benchmark but a time-stamped sample of a non-stationary distribution. Seasonal traffic shifts, such as a fintech's first Monday of tax season, move the production input mix well beyond what a gold set sampled months earlier can say, and the gate then reports on a customer who no longer exists. The remedy is a seasonal traffic calendar that keys refresh dates to the customer's calendar instead of the engineering calendar, a traffic-distribution dashboard with PSI and a per-month intent mix, a weekly shadow eval as a continuous distance measure, and a release gate that tightens its regression bar when the eval set is stale or PSI exceeds 0.25.

## Claims drawn from this source

- **An eval set is a frozen sample of a non-stationary distribution.** Re-running an unchanged gold set three months later measures whether the model is still good at the March-like work, not whether August users get good answers.
- **Seasonal drift is expected and predictable; concept drift is the dangerous kind.** The source cites Evidently AI's distinction between recurring seasonal drift, which is expected, and genuine concept drift, which is the dangerous kind.
- **Golden rows should age out after about 90 days unless re-verified.** Confident AI and Maxim recommend a 90-day expiry on golden rows plus frequent small refreshes pulling fresh scenarios from production.
- **PSI between current traffic and the eval set is the tripwire.** PSI under 0.1 means no meaningful change, 0.1 to 0.25 means a minor shift worth attention, and above 0.25 means a major shift that should trigger investigation and likely action.
- **Refresh cadence is keyed to the customer's traffic calendar.** A one-page traffic calendar lists the four to six dates per year when the input distribution is known to shift, with the eval-refresh deadline 2-3 weeks before each one.
- **A traffic-distribution dashboard complements the quality dashboard.** Three panels: per-month input mix by intent, a single PSI number between current traffic and the eval set, and the top intents whose share in production has grown most relative to the eval set.
- **A weekly shadow eval is a continuous distance measure from the gold set.** Sample 1-10 percent of production traffic, score it with the same judge or rubric as the gold set, and report the weekly number on the same dashboard; low-scored production samples become staged candidates for a future gold refresh.
- **The release gate tightens when the eval set is stale.** With the eval set older than 8 weeks or PSI above 0.25, the default 2-percent global regression bar tightens to 1 percent and the per-slice bar tightens to zero regression, because the team ships into a world the eval set did not sample.
