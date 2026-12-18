---
type: "source-note"
title: "Notes on: When KPIs quietly erode: metric-drift detection patterns and investigator recipes"
raw: "when-kpis-quietly-erode-metric-drift-detection-patterns-and-investigator-recipes"
url: "https://glasaly.com/blog/when-kpis-quietly-erode-metric-drift-detection-patterns"
created_at: "2026-12-18T06:05:06Z"
updated_at: "2026-12-18T06:05:06Z"
---

# Notes on: When KPIs quietly erode: metric-drift detection patterns and investigator recipes

- Source: [[when-kpis-quietly-erode-metric-drift-detection-patterns-and-investigator-recipes]]
- Link: <https://glasaly.com/blog/when-kpis-quietly-erode-metric-drift-detection-patterns>

## What it says

The Glasaly article argues that gradual metric erosion hides between week-over-week alerts and only compounds into lost revenue before anyone notices, so detection must measure the rate of change in a rolling baseline rather than a single-period comparison. Its practical framework pairs rolling-window coefficient of variation with weighted baselines, three-band variance sizing, correlated-metric confirmation, tiered alert severities, per-day alert-frequency governance, progressive breach thresholds, and a prioritized four-phase investigator checklist.

## Claims drawn from this source

- **Rolling windows catch gradual erosion that fixed thresholds miss.** Compare overlapping windows (days 1-30 baseline, days 8-37, days 15-44) and compute the coefficient of variation of each window; CV under 5% is stable, 5-10% is monitor-closely, above 10% is investigate drift. A retail chain lost roughly $182,000 monthly over sixteen weeks with a $0.40 weekly AOV decline that never crossed week-over-week thresholds.
- **A weighted baseline replaces a single snapshot.** The worked formula is (last 7 days x 0.4) + (days 8-30 x 0.3) + (days 31-90 x 0.2) + (same period last year x 0.1), giving recent data more weight while retaining seasonal anchoring.
- **Variance bands define alert eligibility.** An inner band at 1 standard deviation (68% of values), a monitoring band at 2 standard deviations (95%), and an alert band at 2.5+ standard deviations (99%); three consecutive periods outside the inner band often predicts drift before it becomes critical.
- **Correlation separates real drift from noise.** Real signal is multiple correlated metrics drifting together (conversion + AOV, support tickets + CSAT, page load + bounce rate, inventory turnover + gross margin); a single metric drifting alone points first at data quality.
- **Severity tiers stage response instead of one binary page.** Tier 1 (drift within acceptable variance) logs silently with no action; Tier 2 (drift beyond normal bounds for 3+ periods) notifies the team via dashboard or Slack with investigation within 24 hours; Tier 3 (critical revenue/customer drift, or multiple correlated metrics drifting together) pages the responsible party immediately.
- **Alert frequency is governance, not just severity.** Never alert on the same drift pattern more than once per day; track initial detection timestamp, notification history, investigation status, and resolution actions. A logistics company cut daily alerts from 47 to 6 with progressive thresholds (first breach logs internally, second notifies the team lead, third escalates to the operations manager), cutting false positives 85% while catching the same number of real issues.
- **A prioritized checklist finds root causes within minutes.** Phase 1 data integrity in 5 minutes (missing data, collection completeness), Phase 2 segment decomposition in 10 minutes (which segments drive the drift), Phase 3 external factor correlation in 10 minutes (campaigns, pricing, competitor actions, deployments, process changes; a dental practice network found completion rates dropped 3% monthly after a scheduling-software switch that began two weeks earlier), Phase 4 distribution analysis in 5 minutes (outlier changes, median shifts, variance increases; stable averages with rising variance traced to machine calibration drift).
