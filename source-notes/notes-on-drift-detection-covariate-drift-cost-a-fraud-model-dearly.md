---
type: "source-note"
title: "Notes on: Drift Detection — Covariate Drift Cost a Fraud Model Dearly"
raw: "drift-detection-covariate-drift-cost-a-fraud-model-dearly"
url: "https://thecodeforge.io/ml-ai/model-monitoring-drift-detection/"
created_at: "2026-12-11T20:04:42Z"
updated_at: "2026-12-11T20:04:42Z"
---

# Notes on: Drift Detection — Covariate Drift Cost a Fraud Model Dearly

- Source: [[drift-detection-covariate-drift-cost-a-fraud-model-dearly]]
- Link: <https://thecodeforge.io/ml-ai/model-monitoring-drift-detection/>

## What it says

The article covers drift detection in production models: what drift is, which statistical tests catch which kind, and how to build a tiered monitoring pipeline with confirmation windows and a gated retraining trigger. It draws on a fraud model whose accuracy fell from 92% to 67% under covariate drift, and it argues that most alert fatigue comes from too-small windows and that the biggest mistake is reading drift as a binary yes/no rather than a severity scale.

## Claims drawn from this source

- **PSI, KL divergence, and KS test are the three standard drift tests.** Population Stability Index measures how much a variable's distribution has shifted between two samples; KL divergence measures information loss, asymmetric, and is used when directionality of change matters; the Kolmogorov-Smirnov test compares two empirical distributions and returns a statistic and a p-value.
- **Three drift classes need different responses.** Covariate drift is a change in input feature distribution, concept drift is a change in the relationship between features and target, and prediction drift is a shift in the distribution of model outputs, which can signal concept drift even without labels.
- **PSI is the read for binned features, KS for continuous.** In practice, use PSI for categorical or binned features and KS for continuous features; KL divergence is useful when you care about the direction of change. PSI < 0.1 means no shift, 0.1-0.25 minor, and > 0.25 significant.
- **Small windows cause most alert fatigue.** The production insight in the source: most drift alert fatigue comes from testing on too-small windows, so windows should be sized deliberately before any threshold is set.
- **Alerts tier by severity, not by binary fire.** The pipeline uses tiered alerts: INFO for PSI 0.1-0.2, WARNING for 0.2-0.3, and CRITICAL above 0.3, with drift confirmed over at least two consecutive windows before paging anyone, to avoid single-day spikes that are just noise.
- **Drift is a severity signal, not a go/no-go.** The source's biggest mistake: treating drift detection as a binary yes/no instead of a severity scale.
- **Retraining triggers are gated on confirmation and validation.** When drift exceeds the threshold and is confirmed, a retraining job is triggered with the latest 30 days of production data, and it is validated on a recent holdout set before deploying.
