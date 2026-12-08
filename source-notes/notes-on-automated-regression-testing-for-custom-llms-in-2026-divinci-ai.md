---
type: "source-note"
title: "Notes on: Automated Regression Testing for Custom LLMs in 2026 | Divinci AI"
raw: "automated-regression-testing-for-custom-llms-in-2026-divinci-ai"
url: "https://divinci.ai/blog/automated-regression-testing-for-custom-llms-in-2026/"
created_at: "2026-12-08T20:03:36Z"
updated_at: "2026-12-08T20:03:36Z"
---

# Notes on: Automated Regression Testing for Custom LLMs in 2026 | Divinci AI

- Source: [[automated-regression-testing-for-custom-llms-in-2026-divinci-ai]]
- Link: <https://divinci.ai/blog/automated-regression-testing-for-custom-llms-in-2026/>

## What it says

A regression suite for custom LLMs must detect drift in itself, not just in the model. The authors pin three anchors: a golden dataset stratified by slice, a judge calibrated against human labels, and a baseline manifest recording (model_sha, prompt_sha, retrieval_sha, judge_sha, dataset_sha). They call out the Semver Lie: an aggregate score holds flat while one low-volume slice silently regresses, because the slice was below 5% of traffic when the test was designed. They run slice-aware, four-dimension gates (task completion, faithfulness, safety, latency) that block release on any slice past threshold even when the aggregate is flat or better, plus a weekly judge calibration against a frozen human-labelled audit set of at least 100 cases (Spearman rho >= 0.7, Cohen's kappa >= 0.6), a quarterly re-stratification of the production-sample bucket, and a 14-day production-trace replay layer that blocks on per-slice offline-to-replay divergence. They also flag that a perfectly calibrated judge is still a model: rho 0.74 means roughly a quarter of judge calls disagree with the human median, so residual disagreement is the noise floor on every score.

## Claims drawn from this source

- **Regression testing must measure behavior per slice, not only in the aggregate.** The Semver Lie: the aggregate metric stays flat or improves while one or two production slices silently regress; the slice was below 5% of traffic when the test was designed, then grew to 12% of traffic and the aggregate was never going to notice.
- **Baseline scores need a verifiable manifest, not raw numbers.** Scores must be stored as (model_sha, prompt_sha, judge_sha, dataset_sha, score) tuples, hash-linked and chained into a vIndex receipt so a moved score identifies which input moved.
- **Judge drift is tracked separately from quality drift.** Four distinct drift kinds: quality (per-slice Spearman rho vs baseline), coverage (KL divergence between production slice proportions and golden dataset proportions), judge (Spearman rho vs a frozen human-labelled audit set), and production (gap between offline scores and replayed production traces).
- **Judge calibration is weekly, with retirement below threshold.** Every judge prompt is calibrated against a frozen audit set of at least 100 cases stratified across the same slices, re-run weekly; the bar is Spearman rho >= 0.7 against the human-rater median and Cohen's kappa >= 0.6 on binary safety judgments; on failure the judge is automatically retired and the on-call eval engineer is paged.
- **Slice-aware gates block on any slice, not on the aggregate.** The suite scores four dimensions per slice (task completion, faithfulness, safety, latency budget); any slice past its threshold blocks the release even if the aggregate improved, e.g. 4 points of task completion gained at the cost of 1 point of faithfulness on the medical slice is still a regression.
- **A production-trace replay catches drift the golden dataset does not yet know about.** Release candidates are replayed against the last 14 days of production traces with the same calibrated judge; any slice diverging from offline scores by more than its budget blocks the release, surfacing coverage drift or production drift.
- **Golden dataset re-stratifies quarterly against recent traffic.** The production-sample bucket (60% of the dataset, with adversarial 15%, expert edges 15%, replays 10%) is re-stratified against the last 90 days of traffic every quarter; any slice past 5% of traffic and under 2% of the dataset gets backfilled before the next release.
- **Residual judge disagreement is the noise floor on every score.** Even a perfectly calibrated judge is a model: Spearman rho = 0.74 against human raters means roughly a quarter of judge calls disagree with the human median, and the noise floor must surface in every release report.
