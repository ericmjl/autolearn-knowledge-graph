---
type: "source-note"
title: "Notes on: How to Set LLM Drift Alert Thresholds from Repeated Baseline Evaluations"
raw: "how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations"
url: "https://oneuptime.com/blog/post/2026-11-17-how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations/view"
created_at: "2026-12-28T13:02:01Z"
updated_at: "2026-12-28T13:02:01Z"
---

# Notes on: How to Set LLM Drift Alert Thresholds from Repeated Baseline Evaluations

- Source: [[how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations]]
- Link: <https://oneuptime.com/blog/post/2026-11-17-how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations/view>

## What it says

The OneUptime post argues that a single baseline run cannot decide whether a scheduled eval dropping from 90% to 87% passing is a regression or ordinary variation; the monitor needs repeated complete whole-run scores to learn the distribution, and it needs a calibrated threshold with a replay check before it pages. It specifies a concrete recipe: freeze the cases, weights, rubric, judge, prompt, model configuration, retrieval snapshot, and tool fixtures; keep suite size, concurrency, retries, and aggregation unchanged; run fresh requests and record which components reran; check the judge separately with frozen answers; and estimate the alert threshold as the min of the lower-tail percentile of whole-run scores and the mean minus a minimum practical drop, requiring both an unusual score and a meaningful decline. It then replays later runs against the frozen threshold with a two-consecutive-breach paging rule and recovery on a good run, reporting false alerts and detection delay from the replay rather than trusting the calibration tail's implied rate.

## Claims drawn from this source

- **One baseline run cannot separate regression from ordinary variation.** A scheduled evaluation dropping from 90% to 87% passing cannot be answered by a single run; repeated healthy runs reveal the distribution the monitor must distinguish from a meaningful decline.
- **Calibration and production must use the same monitoring unit.** If production alerts on one complete evaluation suite every four hours, the thresholds must be calibrated against repeated complete suites with that same composition and execution policy; averaging five repetitions during calibration while checking one repetition in production creates incompatible distributions.
- **Freeze the full evaluation system during calibration.** Freeze the cases, weights, rubric, judge, prompt, model configuration, retrieval snapshot, and tool fixtures; store one aggregate score per scheduled run; keep suite size, concurrency, retries, and aggregation unchanged.
- **Run fresh requests and record what reran.** Response replay manufactures stability; LangSmith reruns both the target and evaluators while its test cache can reuse identical API results, so record which components were actually rerun.
- **Monitor the judge separately with frozen answers.** Reject incomplete or unscorable suites from quality calibration and report their availability separately; do not silently replace missing cases with passes.
- **The alert threshold is the min of a lower-tail percentile and a practical-drop floor.** For a higher-is-better score, threshold = min(baseline lower-tail percentile, baseline mean - minimum_drop); a confidence interval lower endpoint is not enough because it describes uncertainty about the average, not variability of a new run, and can trigger frequent false alarms.
- **Replay calibrated thresholds on later runs before trusting them.** Calibrate once, then replay frozen thresholds on held-out runs: the synthetic fixture produced threshold 0.865, five breaches and zero paging episodes across 120 healthy runs, and 47 breaches with eight episodes and a first page at run two across 60 degraded runs.
- **Two consecutive breaches page, with recovery on a good run.** The replay rule pages once when two consecutive runs breach and recovers on a good run; the streak counter resets on a good run, and missing scheduled runs interrupt the consecutive-run rule and trigger a separate freshness signal.
- **The accepted baseline is frozen; degraded runs never get absorbed into it.** Automatically absorbing degraded runs into the baseline erases the change the monitor exists to detect; recalibrate after a reviewed change, preserving the earlier history and an overlap comparison, and keep the absolute minimum-quality requirement separate so a consistently poor baseline does not make poor behavior acceptable.
- **Report replay evidence honestly.** Replay the actual schedule and report breaches per eligible run, paging episodes per month, recovery behavior, and detection delay; retuning after inspecting the holdout requires another untouched validation period, and zero pages in the held-out sample does not establish zero future risk.
