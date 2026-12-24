---
type: "source-note"
title: "Notes on: Quality Monitoring: Drift Detection"
raw: "quality-monitoring-drift-detection"
url: "https://mbrenndoerfer.com/writing/quality-monitoring-drift-detection-regression-alerts-llm"
created_at: "2026-12-24T00:03:32Z"
updated_at: "2026-12-24T00:03:32Z"
---

# Notes on: Quality Monitoring: Drift Detection

- Source: [[quality-monitoring-drift-detection]]
- Link: <https://mbrenndoerfer.com/writing/quality-monitoring-drift-detection-regression-alerts-llm>

## What it says

A quality-monitoring playbook for production LLMs: track reference-based and reference-free metrics, detect drift with statistical tests, catch regressions with A/B tests and sliced evaluation, and alert on thresholds tuned against baseline variability. The core argument is that drift detection is a statistical decision problem, not a fixed-threshold alert, and that baselines, thresholds, and alerting need periodic human calibration rather than launch-day screens.

## Claims drawn from this source

- **Quality decays through five distinct mechanisms.** Input distribution shift, label distribution shift, model regression from updates, feedback loop degradation, and knowledge staleness each carry different signatures and remedies, so a monitoring system that conflates them detects slowly and diagnoses poorly.
- **Drift detection is a hypothesis test, not a fixed threshold.** A naive alert at a fixed value like 'BLEU below 0.45' fires on noise. The Kolmogorov-Smirnov test compares fixed reference and current windows and is sensitive to location, scale, and shape; CUSUM accumulates evidence one observation at a time with allowance k set to half the minimum shift of interest and threshold h tuned by simulation to control false alarms.
- **PSI gives an interpretable scalar threshold.** The Population Stability Index sums binned proportion shifts against the reference window: below 0.1 is stable, 0.1 to 0.25 warrants investigation, above 0.25 requires action.
- **Baseline statistics and sigma thresholds.** Collect a baseline window of two to four weeks of production data, compute mean and standard deviation, and set warning thresholds at mean minus two standard deviations and critical at mean minus three. Percentile-based alerting on the 10th percentile catches widespread degradation that the mean can mask, and temporal patterns (day of week, time of day) require separately-baselined thresholds.
- **Degradation after deliberate updates is caught with sliced A/B tests.** A/B testing with one-sided Mann-Whitney tests detects regressions in the new model; sliced evaluation partitions traffic by query type, language, or complexity and tests each slice independently, because aggregate gains can hide subgroup regressions. Shadow mode evaluates a new model in parallel on full traffic with zero user impact, though it cannot see quality dimensions that require user interaction.
- **Alert fatigue is a design failure of the monitoring system.** Severity tiers (critical for hard failures, warning for concerning trends, informational for minor shifts), multi-metric correlation before firing, and documented runbooks underpin alerting; an alert that does not change the on-call engineer's action is not pulling its weight.
- **Human ground truth closes the loop.** Labeling even 0.5% of outputs at moderate daily traffic yields thousands of labeled examples per week, which calibrates automated metrics, detects bias between automated and human assessments, and supplies regression evidence; sampling should be stratified toward rare query types and inter-annotator agreement should be measured.
- **Two baselines guard against update-driven blind spots.** A rolling baseline that adapts to recent data detects gradual drift while a static gold-standard baseline from known high-quality periods catches catastrophic regressions; resetting the baseline too aggressively hides regressions, while resetting too conservatively fires alerts on every intentional update.
