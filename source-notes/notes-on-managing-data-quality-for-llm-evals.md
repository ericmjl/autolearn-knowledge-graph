---
type: "source-note"
title: "Notes on: Managing data quality for LLM evals"
raw: "managing-data-quality-for-llm-evals"
url: "https://latitude.so/blog/managing-data-quality-for-llm-evals"
created_at: "2026-12-11T11:02:05Z"
updated_at: "2026-12-11T11:02:05Z"
---

# Notes on: Managing data quality for LLM evals

- Source: [[managing-data-quality-for-llm-evals]]
- Link: <https://latitude.so/blog/managing-data-quality-for-llm-evals>

## What it says

The authors of the Latitude article on managing data quality for LLM evals build eval datasets from production traces rather than synthetic prompts, sample for coverage across intents, difficulty, and failure modes, and split the output into a small frozen golden set for release checks and a rolling set for recent production changes. They warn that contamination, duplication, and label overfitting break clean-looking evals, and that three kinds of drift (input distribution, prompt templates, retrieval corpora) slowly wear down even versioned datasets. Their fix is a recurring flywheel: sample, anonymize, label, add to the versioned suite, and monitor drift, with weekly embedding checks, BM25 snapshots, and nightly hashes as the tripwires.

## Claims drawn from this source

- **Eval sets decay and must refresh on a recurring cadence.** Eval sets decay as products change, so refresh monthly or every sprint to pull new logs, spot new clusters, and retire stale examples.
- **A six-month-old eval set is a warning sign.** Eval sets older than six months, especially if they came from the web, are a signal to watch, and scores stalling near 90% while user impact does not improve is another.
- **Contamination inflates benchmark scores.** In 2023 audits, item-level contamination ranged from 10% to 30%, which pushed benchmark scores up by 5 to 20 points; scanning exact matches, longest-match patterns, and paraphrase similarity finds it, and a 15-point gap between benchmark results and fresh production cases is a strong sign.
- **Three drift types slowly wear down evals.** Input distribution, prompt templates, and retrieval corpora all drift over time, with prompts and retrieval changing while the dataset stays frozen.
- **Weekly embedding checks and snapshot monitors catch drift.** Run weekly embedding checks comparing the golden set against a rolling 7-day window of production traces using Jensen-Shannon divergence; snapshot top-k document IDs per golden-set query and monitor BM25 overlap; hash the system message and tool schemas nightly and alert on mismatches.
- **Human review is the baseline before automation.** Aim for 80% to 85% human agreement before automating labels, then calibrate the LLM judge against human labels until it clears 85%; prefer binary Pass/Fail or short Likert scales over 1-10 ratings.
- **Hold back a fraction of the golden set from tuning.** Keep 20% of the golden set as a holdout so prompt tuning does not quietly overfit to the test set.
- **A frozen golden set and a rolling drift set serve different jobs.** Keep a frozen golden set for CI gating and a rolling set for recent production, with that boundary clear; comparing a stable gold set against a shadow set pulled from recent traffic shows when eval data no longer matches production.
