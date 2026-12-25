---
type: "source-note"
title: "Notes on: Catching a silent model change with a canary probe in your harness, Blog, SygentAI"
raw: "catching-a-silent-model-change-with-a-canary-probe-in-your-harness-blog-sygentai"
url: "https://sygentai.com/blog/2026-09-30-catching-a-silent-model-change-with-a-canary-probe-in-your-harness"
created_at: "2026-12-25T11:03:07Z"
updated_at: "2026-12-25T11:03:07Z"
---

# Notes on: Catching a silent model change with a canary probe in your harness, Blog, SygentAI

- Source: [[catching-a-silent-model-change-with-a-canary-probe-in-your-harness-blog-sygentai]]
- Link: <https://sygentai.com/blog/2026-09-30-catching-a-silent-model-change-with-a-canary-probe-in-your-harness>

## What it says

The article walks through livenerf, a public long-running benchmark that runs a frozen 90-sample probe against Claude Opus 5.5 once a day for 30 days to detect quiet post-launch degradation. It covers how the panel is selected (questions a strong model answers only sometimes), the paired per-item score difference and output token count as the primary and secondary metrics, the pre-registered decision rule, and the cost and limits of such a probe, including the fact that a same-family swap can hide inside it. The article then maps the pattern onto an own-harness canary probe: freeze the prompt, grader, and harness, log raw transcripts, record tokens per sample as the leading indicator, and pre-write the action threshold before collecting data.

## Claims drawn from this source

- **The livenerf series runs a frozen 90-sample probe against Claude Opus 5.5 once a day for 30 days.** The project starts on 2026-09-24, about 2.5 days after Opus 5.5's 2026-09-22 launch; days 1 to 10 are the baseline, then two 10-day comparison windows, so the earliest possible regression call lands around 2026-10-24.
- **The panel is built only from questions the model answers sometimes, not usually or never.** The project screened 2,336 questions from GPQA Diamond, MMLU-Pro, competition math, and AIME 2025 to 2026 (four samples each); Opus 5.5 got about 93 percent right on the first try and 97 percent of questions were always right or always wrong, so only the 78 sometimes-right questions became the panel.
- **Bias in the selection is measured, not waved at.** Questions picked for being sometimes right looked closer to 50/50 than they truly are: on fresh samples their pass rate rose from 54.7 percent to 62.0 percent, so the power calculation uses the fresh rates.
- **The paired per-item score difference against baseline is the primary metric.** The primary metric is the paired per-item score difference against baseline on the calibrated panel with clustered standard errors, so item difficulty drops out of the comparison.
- **Output token count per sample is the secondary metric and the leading indicator.** The author explicitly treats token count as the signal they care most about, because if a model quietly starts thinking less, tokens move before accuracy does.
- **A subscription-scale probe is cheap enough for an unattended daily run.** One run a day of the whole panel detects an accuracy change of about 7.5 points per 10-day window for about 3.6 percent of the weekly plan; the v0 series runs on a Claude Max subscription through headless Claude Code (claude -p) with no API key.
- **Token deltas are unmissable where accuracy error bars are wide.** In the validation run, effort low cut 62 percent of output tokens and 8.3 +/- 4.5 accuracy points; effort medium cut 26 percent of tokens and 4.2 +/- 3.9 points; both accuracy deltas carry error bars wide enough to be uncomfortable while both token deltas stay unmissable.
- **A same-family swap can hide inside the probe.** Swapping Opus 5 in for Opus 5.5 was not distinguishable at 99 percent confidence: the measured effect was -3.8 +/- 6.3 points of accuracy and -23 percent tokens, and the README says 10-day window sample counts have not been shown to be enough.
