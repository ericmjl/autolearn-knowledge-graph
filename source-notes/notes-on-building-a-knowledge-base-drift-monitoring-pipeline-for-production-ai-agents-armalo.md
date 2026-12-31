---
type: "source-note"
title: "Notes on: Building a Knowledge Base Drift Monitoring Pipeline for Production AI Agents — Armalo"
raw: "building-a-knowledge-base-drift-monitoring-pipeline-for-production-ai-agents-armalo"
url: "https://armalo.ai/blog/knowledge-base-drift-monitoring-pipeline"
created_at: "2026-12-31T00:01:46Z"
updated_at: "2026-12-31T00:01:46Z"
---

# Notes on: Building a Knowledge Base Drift Monitoring Pipeline for Production AI Agents — Armalo

- Source: [[building-a-knowledge-base-drift-monitoring-pipeline-for-production-ai-agents-armalo]]
- Link: <https://armalo.ai/blog/knowledge-base-drift-monitoring-pipeline>

## What it says

An engineering specification for a production drift monitoring pipeline across five layers: collection, extraction, detection, alerting, and remediation. It argues that drift detection fails in production not because the statistics are wrong but because the infrastructure is missing, and it spells out stratified sampling, window-based feature aggregation, multi-algorithm confirmation, threshold refinement, and resilience checks so that drift is caught before it causes user harm.

## Claims drawn from this source

- **Window size and baseline are split into three horizons.** Features aggregate at 1-hour, 24-hour, and 7-day windows. Each aggregation window compares against a baseline feature vector computed from the first 7-14 days of deployment, with baselines stored in a versioned time-series database and replaced, not patched, when the agent's configuration changes.
- **KS testing needs decorrelation and an effect-size companion.** The two-sample KS test assumes i.i.d. samples, which breaks on temporally autocorrelated inference streams; the spec subsamples every k-th event and applies Bonferroni correction across feature dimensions. Large samples make tiny differences significant, so it pairs the p-value with the KS statistic or Cohen's d to separate statistical from practical significance.
- **CUSUM uses half-shift allowance and 4-5 sigma decision thresholds.** CUSUM tracks cumulative deviations from a target value. Allowance k should be about half the standard deviation of the statistic in-control (sigma_0), and the decision threshold h should be 4 times sigma_0 for an average run length of ~500 in-control, or 5 times sigma_0 for ~1000.
- **PSI uses 10 equal-frequency bins with domain-specific thresholds.** PSI compares equal-frequency bin ratios of the current window against the baseline, with defaults of 0.10 no-change, 0.20 moderate, and above significant. Industry starting points: PSI 0.10 warning and 0.20 high, with lower thresholds for high-recency domains (0.05/0.10) and higher for high-variability domains (0.20/0.35).
- **Alert severity requires multi-signal confirmation.** PSI above 0.10, KS p<0.05, ECE delta above 0.03, CUSUM alert, and embedding distance above 0.15 each count as signals. Three or more signals with magnitude over 0.25 triggers critical severity, two signals over 0.15 high, one signal over 0.10 warning.
- **Thresholds get refined, not set once.** After 30-60 days of operation, thresholds are analyzed with ROC analysis against historical events to trade false positives against false negatives, favoring low false-negative rates even at higher false-positive cost.
- **Adaptive baselines can absorb gradual drift.** Exponentially weighted moving-average baselines with a 7-14 day half-life adapt to slow shifts but also to real drift; the spec counters by running absolute comparisons against a frozen 3-month long-term baseline in parallel, and by suppressing alerts for 24-48 hours after known config changes.
- **Alert fatigue is a monitored failure mode.** If the false positive rate exceeds 40% in any 7-day window, thresholds need recalibration. Health checks also monitor the monitor: queue depth at 2 hours of peak throughput, baseline-vs-config-change gap over 48 hours, and ingestion lag.
