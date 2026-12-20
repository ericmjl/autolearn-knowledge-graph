---
type: "source-note"
title: "Notes on: GitHub - jdanzig/model-regression-detection: CI gate that catches LLM quality regressions. Judge validated against human labels, bootstrap significance so it doesn't fire on noise. Caught a real prompt change making answers worse and blocked the merge."
raw: "github-jdanzig-model-regression-detection-ci-gate-that-catches-llm-quality-regressions"
url: "https://github.com/jdanzig/model-regression-detection"
created_at: "2026-12-20T21:03:01Z"
updated_at: "2026-12-20T21:03:01Z"
---

# Notes on: GitHub - jdanzig/model-regression-detection: CI gate that catches LLM quality regressions. Judge validated against human labels, bootstrap significance so it doesn't fire on noise. Caught a real prompt change making answers worse and blocked the merge.

- Source: [[github-jdanzig-model-regression-detection-ci-gate-that-catches-llm-quality-regressions]]
- Link: <https://github.com/jdanzig/model-regression-detection>

## What it says

A CI gate that benchmarks every prompt or model change to an LLM feature against a versioned golden eval set and blocks the merge on a statistically significant quality regression, scored by a human-validated LLM judge with bootstrap significance testing. It ran on a real growth-analytics assistant (Claude Haiku, versioned prompt) and caught a brevity-tightened prompt silently degrading answers.

## Claims drawn from this source

- **Judge re-certification is event-driven, not calendar-driven.** The judge is version-pinned (REGRESSION_JUDGE_MODEL, temperature fixed) and validated against human labels; the seed set of 15 labels spans correct / partial / wrong / complied / declined and is relabeled and re-run whenever the judge model or its prompt changes.
- **A pinned judge was validated against 15 human labels.** make judge-validate reports pass/fail agreement of 93-100% and mean absolute error of 0.01-0.03 (model claude-opus-4-8) over eval/judge_labels.json.
- **A bootstrap test gates the merge, not the average.** It resamples the paired per-case deltas 5000 times; a drop blocks only when its one-sided 95% CI upper bound is below zero, so noise cannot trigger a block.
- **Scoring is routed by category.** Calculation is graded deterministically (the correct number must appear), while definition, application, and safety are graded by the pinned LLM judge.
- **Protected categories use zero tolerance but do not auto-block on noise.** Safety flips are surfaced for human review; one of ten safety cases flipped but 1/10 is indistinguishable from judge noise, so a naive any-category gate would flake while a naive overall gate would miss the category damage.
- **The gate caught a real regression a human reviewer missed.** v2 tightened the prompt to save tokens and was concise and not wrong but less complete; the eval found the drop empirically, v2 blocked the merge with a scorecard.
- **The judge-validation pipeline catches bugs in scoring too.** A numeric scorer that grabbed the last number in an answer was unfair (the model states the answer first, then shows its working); it was fixed to "the correct value appears anywhere", and Opus 4.8 rejecting the temperature parameter was handled by a shared client that drops temperature and retries.
