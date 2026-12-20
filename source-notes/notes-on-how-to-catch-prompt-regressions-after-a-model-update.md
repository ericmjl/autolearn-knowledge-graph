---
type: "source-note"
title: "Notes on: How to catch prompt regressions after a model update"
raw: "how-to-catch-prompt-regressions-after-a-model-update"
url: "https://latitude.so/blog/catch-prompt-regressions-after-model-updates"
created_at: "2026-12-20T14:02:53Z"
updated_at: "2026-12-20T14:02:53Z"
---

# Notes on: How to catch prompt regressions after a model update

- Source: [[how-to-catch-prompt-regressions-after-a-model-update]]
- Link: <https://latitude.so/blog/catch-prompt-regressions-after-model-updates>

## What it says

The Latitude post argues prompt regression and prompt drift are two different failures, and that the fix is a version-tracked gold set, offline evaluation, and continuous online scoring of live traffic. Regression is worse output from a change you made; drift is worse output with no change, from a provider-updated model, a shifted input distribution, or a changed upstream prompt in a chain. The gold set holds roughly 100 to 300 diverse, non-overlapping pairs, refreshed from real production traffic on a schedule, because a static gold set quietly stops representing what users send. Assertions must target meaning and behavior (correctness, safety, tone, format, latency, cost), not exact strings, and judges are de-biased by swapping baseline and candidate order and forcing reasoning before a score. Rollouts gate on the measured delta, slices are compared instead of averages, dated model versions are pinned, and post-change failures funnel into a named Signal with an occurrence count that feeds a fix and a regression test promoted into the golden dataset. Online drift alarms sample rather than judge everything: the Signal example runs a judge at 20% sampling with 92% alignment against human labels.

## Claims drawn from this source

- **Regression and drift need different defenses.** Prompt regression is worse output from a change you made; prompt drift is worse output with no change, from a provider model update, input distribution shift, or an upstream prompt in a chain feeding the prompt different context. Regression is findable because you have a before and an after.
- **The gold set is the anchor and must refresh from traffic.** A curated, version-controlled set of roughly 100 to 300 diverse, non-overlapping input-to-expected-output pairs (JSONL with input_prompt, expected_output, required_context, evaluation_criteria), refreshed from real production traffic on a schedule because a static gold set drifts out of distribution and stops representing what users actually send.
- **Assert on properties, not exact strings.** Correctness and faithfulness, safety, tone and intent, format and schema, and latency and cost replace exact-string snapshots, because a correct paraphrase fails a diff and a subtly-wrong answer with the same wording passes one.
- **Judges carry known biases and need de-biasing.** LLM-as-a-judge favors the first answer and longer answers, so the baseline and candidate order are swapped between runs, the judge is given a few examples, and forced to write its reasoning before it emits a score.
- **Version tracking enables drift detection.** Record the prompt version, model, and parameters on every logged output so a score drop with an unchanged prompt version is the definition of drift.
- **Slice-level comparison catches what averages hide.** Metrics are broken down by intent, user segment, and content type rather than one global average, because a shift often shows up in one cohort before the overall number moves.
- **Regression failures become named Signals that feed fixes.** A recurring post-change failure surfaces as a Signal with an occurrence count over a window, and Latitude dispatches a coding agent over MCP to write the smallest fix, add a regression test promoted from the real failing traces into the golden dataset, and open a PR for human review.
- **Online scoring samples, and the sample rate is a tradeoff.** Continuous online evaluation judges a slice of live traffic rather than 100% of requests; in the Signal example the online judge runs at a 20% sampling rate with a 92% alignment score against human labels, trading full coverage for affordability.
