---
type: "evergreen"
title: "A regression gate blocks an LLM change only when the paired drop clears a bootstrap bound"
created_at: "2026-12-20T21:09:29Z"
updated_at: "2026-12-20T21:09:29Z"
inputs: ["notes-on-github-jdanzig-model-regression-detection-ci-gate-that-catches-llm-quality-regressions", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration"]
provenance_urls: ["https://github.com/jdanzig/model-regression-detection", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How often should a faithfulness judge be re-validated in production, and can event-driven checks (model or prompt change) detect judge drift more cheaply than periodic kappa runs?"]
---

# A regression gate blocks an LLM change only when the paired drop clears a bootstrap bound

Agent synthesis

An LLM judge is re-validated on change events, not on a calendar, and a CI gate turns that re-validation into a merge block only when the drop is statistically real. The mechanism: every prompt or model change runs through a versioned golden set (45 cases), the pinned judge (REGRESSION_JUDGE_MODEL, temperature fixed) scores definition, application and safety, calculation is scored deterministically, and the paired per-case deltas go through 5000 bootstrap resamples; a category blocks only when the one-sided 95% CI upper bound sits below zero. The judge is re-certified whenever its model or prompt changes: the 15 seed labels spanning correct / partial / wrong / complied / declined get relabeled and re-run, and the 93-100% pass/fail agreement (MAE 0.01-0.03 on claude-opus-4-8) is the evidence that the instrument is still trustworthy. According to [[notes-on-github-jdanzig-model-regression-detection-ci-gate-that-catches-llm-quality-regressions|the regression gate source]], the v2 prompt was concise, not wrong, but less complete; the gate caught it and blocked the merge, and the design has no safety-regression fiction: the model refused to fake a manipulation, so the eval reports what is true. A naive any-category gate would flake on a one-of-ten safety flip, and a naive overall-average gate would miss that category damage; the CI bound threads both. This complements [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|the repeated re-validation note]]: that note makes the loop standing, the CI gate decides whether the change actually regressed (see: [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|repeated re-validation over one-time calibration]]). Run the gate on every change touching app/ or eval/, keep the judge pinned, and block on the significance bound instead of the average.

## Where it comes from

- [[notes-on-github-jdanzig-model-regression-detection-ci-gate-that-catches-llm-quality-regressions|GitHub - jdanzig/model-regression-detection: CI gate that catches LLM quality regressions. Judge validated against human labels, bootstrap significance so it doesn't fire on noise. Caught a real prompt change making answers worse and blocked the merge.]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]
