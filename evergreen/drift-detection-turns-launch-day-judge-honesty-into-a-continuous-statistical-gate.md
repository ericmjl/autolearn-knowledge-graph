---
type: "evergreen"
title: "Drift detection turns launch-day judge honesty into a continuous statistical gate"
created_at: "2026-12-24T00:11:39Z"
updated_at: "2026-12-24T00:11:39Z"
inputs: ["notes-on-quality-monitoring-drift-detection", "a-judge-s-honesty-is-a-standing-measurement-not-a-launch-day-event"]
provenance_urls: ["https://mbrenndoerfer.com/writing/quality-monitoring-drift-detection-regression-alerts-llm", "https://scorable.ai/post/llm-metrics-how-to-interpret-results", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What thresholds and cadence does a live judge need to stay honest after launch day, and how do you detect drift between the 50-example rescore and the quarterly hand re-check?"]
---

# Drift detection turns launch-day judge honesty into a continuous statistical gate

Agent synthesis

Drift detection keeps a calibrated judge honest after launch day by turning quality monitoring into a statistical gate rather than a calendar check. According to [[notes-on-quality-monitoring-drift-detection|the drift source]], quality decays through five mechanisms: input distribution shift, label distribution shift, regression from updates, feedback loop degradation, and knowledge staleness, each with a different signature and remedy.

[[a-judge-s-honesty-is-a-standing-measurement-not-a-launch-day-event|The standing-measurement note]] built the frame: a 50-example subset of the calibration set rescored monthly, a quarterly hand re-check of 100 to 200 examples against the human-labeled standard, and a weekly sample of 20 production outputs, standing jobs rather than launch-day events. The statistics behind the cadences run the same way: the Kolmogorov-Smirnov test fixes a reference window and rejects when current and reference windows differ, CUSUM accumulates evidence one observation at a time with allowance set to half the minimum shift of interest, and the population stability index returns a scalar in three bands, below 0.1 stable, 0.1 to 0.25 investigate, above 0.25 act.

The failure shape is shared: a judge that holds at launch and decays while the screens stay green. The synthesis is that the 50-example rescore and the hand re-check are point events, while the drift machinery turns them into continuous gates. Window size trades detection latency against false alarms, and a baseline two to four weeks wide sets the mean and standard deviation that warning (mean minus two sigma) and critical (mean minus three sigma) thresholds run against. A static gold-standard baseline catches catastrophic regressions while a rolling baseline tracks gradual drift. (see: [[a-judge-s-honesty-is-a-standing-measurement-not-a-launch-day-event|judge honesty as a standing measurement]])

Each mechanism gets a distinct instrument: input shift gets a KS test on input feature distributions, label shift gets periodic re-benchmarking against reference questions with updatable answers, regression gets sliced A/B tests with one-sided Mann-Whitney tests per slice, feedback loop degradation gets diversity tracking alongside quality, and knowledge staleness gets periodic re-checks against time-sensitive reference questions.

Set the threshold from the band the team can absorb, run the KS, CUSUM, and PSI machinery continuously, and keep the monthly rescore, quarterly hand re-check, and weekly production sample as standing jobs rather than launch-day events.

## Where it comes from

- [[notes-on-quality-monitoring-drift-detection|Quality Monitoring: Drift Detection]]

## What this builds on

- [[a-judge-s-honesty-is-a-standing-measurement-not-a-launch-day-event|A judge's honesty is a standing measurement, not a launch-day event]]
