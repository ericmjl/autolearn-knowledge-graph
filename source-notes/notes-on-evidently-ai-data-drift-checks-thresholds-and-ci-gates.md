---
type: "source-note"
title: "Notes on: Evidently AI Data Drift Checks: Thresholds and CI Gates"
raw: "evidently-ai-data-drift-checks-thresholds-and-ci-gates"
url: "https://fdetimes.net/en/tools/evidently-ai-data-drift-checks/"
created_at: "2026-12-25T15:02:41Z"
updated_at: "2026-12-25T15:02:41Z"
---

# Notes on: Evidently AI Data Drift Checks: Thresholds and CI Gates

- Source: [[evidently-ai-data-drift-checks-thresholds-and-ci-gates]]
- Link: <https://fdetimes.net/en/tools/evidently-ai-data-drift-checks/>

## What it says

An FDE-focused guide to data drift checking with Evidently: choosing a reference dataset from a period when the model worked, the thresholds that switch by reference size, and declaring pass/fail conditions so drift runs as a CI gate rather than a report nobody opens.

## Claims drawn from this source

- **Baseline selection drives every downstream alert.** The first question is which month the model was performing stably; the blog post announcing Evidently's version 0.0.1 recommended choosing data from a period when the model was performing well, and a skewed baseline skews every alert downstream.
- **Reference size selects the drift method and threshold.** Reference datasets of 1000 observations or fewer use statistical tests such as KS, chi-squared or Z-score with a p-value at 0.95 confidence, flagging any column with p <= 0.05; larger references switch to distance metrics such as Wasserstein or Jensen-Shannon with a 0.1 default threshold.
- **Dataset-level drift is declared, not default.** The documentation's example treats the whole dataset as drifted when 50% of columns drift; for a 12-feature model, just 6 drifted columns flag the whole dataset, so teams must ask whether those columns matter equally.
- **Drift checks become CI gates, not reports.** The declarative testing API writes pass/fail conditions (for example fail when 6 of 12 columns have drifted), and a non-zero exit stops the pipeline even when nobody opens the report; checks run hourly or daily or when new data or labels arrive.
- **Drift is not prediction failure.** Drift tells you the data distribution changed, not that the model predicts wrongly; a feature can shift while prediction quality holds up and the reverse can happen, so the 0.95 and 0.1 defaults are starting points to agree on with the business team, not truths.
