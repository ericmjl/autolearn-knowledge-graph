---
type: "evergreen"
title: "Reference dataset size sets the drift metric and the threshold"
created_at: "2026-12-25T15:10:37Z"
updated_at: "2026-12-25T15:10:37Z"
inputs: ["notes-on-evidently-ai-data-drift-checks-thresholds-and-ci-gates", "reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch"]
provenance_urls: ["https://fdetimes.net/en/tools/evidently-ai-data-drift-checks/", "https://www.codexical.com/posts/2026-06-18-llm-production-drift-reference-dataset", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should anchor sets for a reference-dataset watch be selected and reviewed, and what signals should the drift alerts track beyond length and tone?"]
---

# Reference dataset size sets the drift metric and the threshold

Agent synthesis

Reference dataset size sets the drift metric and the threshold, not a fixed default. In [[notes-on-evidently-ai-data-drift-checks-thresholds-and-ci-gates|the Evidently source]], references of 1000 observations or fewer get statistical tests (KS, chi-squared, Z-score) with a p <= 0.05 cutoff at 0.95 confidence, while larger references switch to distance metrics (Wasserstein, Jensen-Shannon) with a 0.1 default. A team that swaps a reference from 800 rows to 5000 rows changes the alert behavior without any model change, so the reference size and the metric rule belong to the anchor selection, not to an afterthought.

Dataset-level drift is declared, not inherited. In [[notes-on-evidently-ai-data-drift-checks-thresholds-and-ci-gates|the Evidently source]], the whole dataset reads as drifted when 50% of columns drift, so 6 of 12 features triggers the alarm, and an income column drifting may matter more than five minor columns combined. The quarterly review scaffold comes from [[reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|the reference-dataset note]], which keeps the anchors quarterly and fires drift alerts on feature distributions. The size-dependent metric switch and the declared dataset-level rule supply the statistical machinery the anchor-review approach leaves implicit.

The CI gate is the shared move. In [[notes-on-evidently-ai-data-drift-checks-thresholds-and-ci-gates|the Evidently source]], pass/fail conditions run as a step that can fail in CI, with a non-zero exit when any test fails, instead of a report nobody opens; batch checks run hourly or daily or when new data or labels arrive. Drift tells you the data distribution changed, not that the model predicts wrongly, so the 0.95 and 0.1 thresholds are starting points to agree on with the business team, not truths. Fresh anchors keep the reference honest, then the declared rule decides what drift means (see: [[reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|reference datasets on a cadence turn static evals into a production watch]]).

Ship a size-aware reference set with the metric rule written next to the quarterly review, declare the dataset-level drift rule with columns weighted for severity, and put the check in CI so it fails instead of report-quietly. Pick the metric by reference size, pin the thresholds in the documentation, and assign the review loop a named owner.

## Where it comes from

- [[notes-on-evidently-ai-data-drift-checks-thresholds-and-ci-gates|Evidently AI Data Drift Checks: Thresholds and CI Gates]]

## What this builds on

- [[reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|Reference datasets on a cadence turn static evals into a production watch]]
