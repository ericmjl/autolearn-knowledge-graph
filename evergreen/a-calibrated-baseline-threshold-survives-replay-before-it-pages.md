---
type: "evergreen"
title: "A calibrated baseline threshold survives replay before it pages"
created_at: "2026-12-28T13:07:14Z"
updated_at: "2026-12-28T13:07:14Z"
inputs: ["notes-on-how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations", "a-sealed-recorded-baseline-catches-the-drift-a-flat-score-cannot-see"]
provenance_urls: ["https://oneuptime.com/blog/post/2026-11-17-how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations/view", "https://www.rightshold.com/answers/how-to-detect-silent-model-drift-between-ai-runs-with-recorded-baselines", "https://arize.com/glossary/evaluation-drift/", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How does the frozen-replay/anchor-set gate decide between measurement noise and product regressions, and what are the concrete replay protocols?"]
---

# A calibrated baseline threshold survives replay before it pages

Agent synthesis

A baseline that only records run-to-run spread still pages on ordinary variation. A calibrated drift alert needs repeated whole-run scores, a frozen threshold, and a replay of later runs before it earns the right to page.

According to [[notes-on-how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations|the threshold source]], the monitoring unit must match the production cadence: if alerts fire on one complete suite every four hours, calibration runs against repeated complete suites with the same composition and execution policy, with cases, weights, rubric, judge, prompt, model configuration, retrieval snapshot, and tool fixtures all frozen, and with one aggregate score stored per scheduled run. Fresh requests matter, since response replay manufactures stability, so the components that actually reran get recorded. A confidence interval for the baseline mean describes uncertainty about an average, not the variability of a new observation, so the threshold is set as the minimum of the lower-tail percentile of whole-run scores and the baseline mean minus a minimum practical drop: an unusual score is required, a meaningful decline is required, and both get checked on a replay of later runs. The fixture makes it concrete, with a 0.865 threshold, five breaches and zero paging episodes across 120 healthy runs, and 47 breaches with eight episodes across 60 degraded runs and the first page at run two.

In [[a-sealed-recorded-baseline-catches-the-drift-a-flat-score-cannot-see|the sealed-baseline evergreen]], silent drift is caught by comparing a fresh run against the baseline's own run-to-run spread, with deterministic checks as the stable alarm line and flipped items kept as evidence. The alert work fills in the missing half around that detection instrument: the excursion against spread is the detector, but the page needs a calibrated threshold and a replay discipline. Two consecutive breaches page, a good run recovers, missing scheduled runs break the consecutive-run rule and trigger a separate freshness signal, and the accepted baseline stays frozen, recalibrated only after a reviewed change with the earlier history and an overlap comparison preserved. Both halves agree that the baseline is never rewritten by the drift it exists to catch.

Run the baseline replay on a frozen schedule, page only on a calibrated threshold breach with a practical-drop floor, and report breaches per eligible run, paging episodes per month, recovery behavior, and detection delay rather than trusting the calibration tail (see: [[a-sealed-recorded-baseline-catches-the-drift-a-flat-score-cannot-see|a sealed recorded baseline catches the drift a flat score cannot see]]).

## Where it comes from

- [[notes-on-how-to-set-llm-drift-alert-thresholds-from-repeated-baseline-evaluations|How to Set LLM Drift Alert Thresholds from Repeated Baseline Evaluations]]

## What this builds on

- [[a-sealed-recorded-baseline-catches-the-drift-a-flat-score-cannot-see|A sealed recorded baseline catches the drift a flat score cannot see]]
