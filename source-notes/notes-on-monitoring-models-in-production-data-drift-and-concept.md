---
type: "source-note"
title: "Notes on: Monitoring Models in Production — Data Drift and Concept…"
raw: "monitoring-models-in-production-data-drift-and-concept"
url: "https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift"
created_at: "2026-12-31T07:02:06Z"
updated_at: "2026-12-31T07:02:06Z"
---

# Notes on: Monitoring Models in Production — Data Drift and Concept…

- Source: [[monitoring-models-in-production-data-drift-and-concept]]
- Link: <https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift>

## What it says

Monitoring Models in Production, Data Drift and Concept Drift lays out a four-layer monitoring stack for a live model and the statistics behind it. The first three layers give early warning before labels arrive; the fourth measures correctness and arrives late. Drift comes in three kinds (covariate, prior, concept), each changing a different factor of the joint distribution P(x, y). The source builds PSI, the two-sample KS statistic, and a chi-square test from scratch, compares fixed reference windows with sliding current windows, and defines an alert policy that uses Bonferroni-corrected thresholds, an effect-size floor, and a persistence rule. On a synthetic payment stream, covariate drift is caught by PSI/KS at event 3500 with 1000-event delay and no label delay needed, while concept drift stays invisible to input monitors and is only revealed by the outcome monitor, 1000 events after the change (500 of them from the label delay).

## Claims drawn from this source

- **Four monitoring layers, three give early warning.** System health, inputs, predictions, and outcomes. The first three give early warnings; only the fourth measures correctness, and it arrives late, so during the delay you monitor inputs and predictions and compute outcome metrics on the labeled part only.
- **Three drift kinds map to the joint distribution.** Covariate drift changes P(x) while leaving P(y|x) alone (virtual drift); prior drift changes P(y); concept drift changes P(y|x) (real drift). Gama et al. also sort drift temporally: sudden, incremental, gradual, or recurring.
- **Windows trade reaction time against stability.** A small current window reacts quickly but scores noise as drift; a large window is stable but reports late. Sliding windows overlap; tumbling windows move by their full size. Seasonality breaks naive windows, so the reference window should cover a full cycle or be compared period-to-period.
- **PSI is a windowed divergence in decile bins.** Cut the reference into ten bins at reference deciles, count the current share per bin, and sum (a-e) * log(a/e) per bin, clipping shares at 0.0001. Fixed bands: below 0.1 stable, 0.1-0.25 moderate, above 0.25 significant.
- **KS statistic needs no bins but p-values mislead at scale.** D is the largest vertical gap between the two empirical CDFs; D=0 for identical samples, D=1 for non-overlapping samples. With a million events per window a 0.02-sigma shift is 'significant', so use D as the effect size and alert only when both D and the p-value pass.
- **Alert policy: Bonferroni, effect size, persistence, separation.** With 50 features checked hourly at alpha=0.05, expect about 60 false alarms per day. Correct for multiple tests (family alpha 0.01 over two tests, each at 0.005), require an effect size (PSI/D/Cramér's V above threshold), require persistence (alert only after k consecutive drift windows; the demo uses k=2), and separate dashboard warnings from person-facing alerts.
- **Input monitors cannot see concept drift.** In the demo, the concept drift at event 6500 leaves the inputs untouched; accuracy falls from 0.946 to 0.76-0.79 and the accuracy alert fires at event 7500, 1000 events after the change (500 of them from the 500-event label delay). NannyML's CBPE estimates performance before labels arrive but handles covariate shift only, not concept drift.
- **Retraining triggers differ by kind.** Three common triggers: schedule (retrain weekly/monthly, ignores need), drift (retrain when input drift on important features stays above threshold), and performance (retrain when an outcome metric drops below the reference minus tolerance). After retraining, test on the most recent labeled data, roll out via shadow and canary stages, and reset the reference window to the new training data.
