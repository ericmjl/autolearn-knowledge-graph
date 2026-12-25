---
type: "source-note"
title: "Notes on: From Production Traces to Eval Datasets: A Weekly Failure-Mining Loop for LLM Apps"
raw: "from-production-traces-to-eval-datasets-a-weekly-failure-mining-loop-for-llm-apps"
url: "https://joinloop.co.in/blog/production-traces-to-eval-dataset-failure-mining"
created_at: "2026-12-25T19:02:58Z"
updated_at: "2026-12-25T19:02:58Z"
---

# Notes on: From Production Traces to Eval Datasets: A Weekly Failure-Mining Loop for LLM Apps

- Source: [[from-production-traces-to-eval-datasets-a-weekly-failure-mining-loop-for-llm-apps]]
- Link: <https://joinloop.co.in/blog/production-traces-to-eval-dataset-failure-mining>

## What it says

The source lays out a weekly loop that turns production traces into a golden eval set: capture full traces, score them cheaply, sample the worst plus a random slice, cluster failures with HDBSCAN, label each cluster by hand, promote cases with an explicit expected behaviour, and gate releases in CI. It argues that hand-written eval sets drift because they encode what developers think users do, while production encodes what users actually do; a triage-plus-random-sample review cadence of one hour per week over 20-40 traces yields 10-20 promoted cases a week and a set in the hundreds within a quarter.

## Claims drawn from this source

- **The loop is weekly, boring, and converts failures into permanent regression tests.** The loop captures traces, scores them cheaply, samples worst plus a random slice, clusters failures, hand-labels a small batch, promotes labelled cases into a golden set with an expected behaviour, and gates releases on the golden set in CI.
- **A cheap triage score ranks traces without full reads.** The example Trace scoring adds 3.0 for thumbs_down, 2.0 for user retry, 1.5 per tool error (capped at 3), 2.0 times (1.0 minus judge score) if an LLM judge ran, and 1.0 for an output under 20 characters.
- **Healthy sets get random slices so scorer-blind failures are not missed.** Only reviewing the worst-scoring traces biases the set toward failures the scorer already understands, so the loop adds a random sample of about 20% of the batch.
- **HDBSCAN clusters traces so reviewers triage themes, not individual traces.** The source uses HDBSCAN with min_cluster_size 3 on embeddings of user inputs or failure summaries, and notes the -1 noise bucket should be reviewed separately because one-off weirdness there is often the next cluster.
- **Promotion requires an expected behaviour, not a bare 'bad' tag.** Each promoted case carries must_cite, must_not_contain, and judge_rubric fields; deterministic checks are preferred wherever they fit, with the judge kept for what rules cannot express.
- **CI gates releases on golden-set pass rate, tracked per tag.** The minimal runner exits 0 only when the pass rate meets a threshold (0.9 in the example), and the source warns that a flat 92% can hide a collapse in one cluster that was just fixed.
- **Common pitfalls include training on the eval set, dataset rot, and judge drift.** Cases used only for tuning must be held out, dated, and reviewed quarterly; judge agreement with human labels is re-checked after any judge model or rubric change; PII is redacted at capture; a fast smoke subset gates PRs while the full set runs nightly.
