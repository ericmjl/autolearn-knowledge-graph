---
type: "evergreen"
title: "A living regression dataset needs scheduled re-validation, not just growth"
created_at: "2026-12-07T17:06:22Z"
updated_at: "2026-12-07T17:06:22Z"
inputs: ["notes-on-how-to-detect-evaluation-drift-in-llm-test-suites-before-your-scores-become-meaningless", "production-failures-not-synthetic-prompts-build-the-living-regression-dataset"]
provenance_urls: ["https://aitestingreviews.com/how-to-detect-evaluation-drift-in-llm-test-suites-before-your-scores-become-meaningless/", "https://www.arthur.ai/column/regression-test-datasets-ai-agents-production-failures", "https://www.splunk.com/en_us/blog/artificial-intelligence/rag-failure-modes.html", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How fast should a living regression dataset rotate its cases so it catches failures as production behavior shifts, without becoming stale the same way?"]
---

# A living regression dataset needs scheduled re-validation, not just growth

Agent synthesis

Growth alone does not keep a living regression dataset honest. A dataset that grows from production failures adds cases one failure at a time, but the world underneath it keeps moving, so growth needs a re-validation loop that re-checks the suite itself, not just the cases it holds.

The mechanism comes from drift. In [[notes-on-how-to-detect-evaluation-drift-in-llm-test-suites-before-your-scores-become-meaningless|the new source note]], drift arrives through four named sources plus a fifth accelerator: the model changes underneath the suite, the prompts change, the labels change as golden sets decay against product requirements and user language, and the evaluation method changes, with real traffic shifting away from what the suite tests as the fifth. The drift is the gradual loss of correlation between a score and real product quality, not a single broken assertion, and averages hide it: one flaky test can move the score more than 20 stable tests, and a broken suite can preserve the average while silently failing the most important cases. The note names four layers of stability metrics: outcome stability (pass rate by case, per-case variance, flip rate), distribution stability (length, refusal rate, tool-call frequency, schema validity), reference stability (age since last review, overlap with production traffic), and evaluator stability (human-judge agreement, borderline scores near thresholds).

The growth loop comes from [[production-failures-not-synthetic-prompts-build-the-living-regression-dataset|the living regression note]]: a failure becomes a trace, the trace becomes a test case, and the case joins the golden dataset that gates releases. The synthesis is that these two systems reinforce each other: the growth loop adds cases at the rate production fails, and the stability layers, with a fixed canary subset re-run every release, a monthly refresh of stale golden examples, and a quarterly audit of coverage against current features, keep the suite honest at the same time. A living dataset that grows but never decays is just a graveyard of yesterday's failures.

Wire the canary into the release gate, give each case an age and a review record, triage every score move with the four-category framework (product regression, brittleness, evaluator drift, dataset decay), and run a monthly golden set refresh and a quarterly coverage audit before the suite outruns the failures.

## Where it comes from

- [[notes-on-how-to-detect-evaluation-drift-in-llm-test-suites-before-your-scores-become-meaningless|How to Detect Evaluation Drift in LLM Test Suites Before Your Scores Become Meaningless]]

## What this builds on

- [[production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]]
