---
type: "source-note"
title: "Notes on: Monitor for Prompt Drift — AI Evaluation & Monitoring"
raw: "monitor-for-prompt-drift-ai-evaluation-monitoring"
url: "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"
created_at: "2026-12-06T08:01:48Z"
updated_at: "2026-12-06T08:01:48Z"
created: "2026-12-06T08:01:48Z"
date: "2026-12-06"
---
- Archived full text: [[monitor-for-prompt-drift-ai-evaluation-monitoring|Full archived text, with credits]]
- Link: <https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift>

## What it says

The ShiftQuality monitoring guide walks through ten steps for catching prompt drift in production: identify what drifts (model, inputs, data, cost, latency), pin model versions to snapshot IDs, track output and input distributions, replay the eval set on a cadence, and alert on anomalous metrics with a documented response playbook. The guide treats drift as a property of the inputs and the environment, not the code: even with no deploy, production quality drops when inputs change or a vendor pushes an update.

## Claims drawn from this source

- **Pin models to snapshot IDs, not aliases.** Alias IDs (e.g. claude-haiku-4-5) can silently repoint to a newer snapshot; the guide uses exact IDs (e.g. claude-haiku-4-5-20251001) and treats upgrades as deliberate, eval-gated decisions.
- **Track output distribution daily.** Per-day statistics on avg length, p50/p99 length, format consistency, and top 3-grams; a 30% jump in average length signals something changed.
- **Track input distribution to catch language and topic shifts.** Classify topics, average input length, and language distribution; a jump to 30% non-English inputs in an English-only prompt means the eval set may be wrong now.
- **Replay the eval set daily or weekly and alert on a 5% pass-rate drop.** Run the eval set against the current production prompt, compare pass rate to the mean of the last seven days, and alert when it falls below baseline minus 0.05; same inputs, same prompt, same model, so a drift means something external moved.
- **Alert on z-score anomalies and human-review random samples.** Flag metrics with |z| > 3 (pass rate, avg score, avg output length, avg latency, cost per request); daily sample of 20 production outputs for human spot-check of qualitative drift.
- **Track user feedback trends and alert on a 5% weekly drop.** Group thumbs-up/down rates by day over 30 days; a 5% week-over-week drop in positive feedback counts as drift, complementing the metric-based alerts.

## Entities mentioned

- [[Entities/Concept/prompt-drift|prompt drift]] (Concept)
- [[Entities/Method/human-spot-checks|human spot-checks]] (Method)
- [[Entities/Tool/claude-haiku-4.5|Claude Haiku 4.5]] (Tool)
- [[Entities/Tool/claude-haiku-4-5-20251001|claude-haiku-4-5-20251001]] (Tool)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
- [[Entities/Metric/positive-feedback|positive feedback]] (Metric)
- [[Entities/Paper/monitor-for-prompt-drift---ai-evaluation-monitoring|Monitor for Prompt Drift — AI Evaluation & Monitoring]] (Paper)
- [[Entities/Organization/shiftquality|ShiftQuality]] (Organization)
