---
type: "evergreen"
title: "Prompting the judge to reason about bias closes the channels error-rate calibration leaves open"
created_at: "2027-01-01T15:08:21Z"
updated_at: "2027-01-01T15:08:21Z"
inputs: ["notes-on-the-judge-can-debias-itself-awareness-and-self-debiasing-for-reliable-llm-as-a-judge", "statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias"]
provenance_urls: ["https://arxiv.org/abs/2610.24320", "https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do two judge-bias channels, error-rate bias and authorship bias, interact when both are corrected at once?"]
---

# Prompting the judge to reason about bias closes the channels error-rate calibration leaves open

Agent synthesis

Prompting the judge to reason about bias closes the cue channels that error-rate recalibration leaves open. Statistical calibration estimates sensitivity and specificity from a human-labeled set and fixes the judge's average error rate; it has no lever over the cues sitting in the scoring prompt.

In [[notes-on-the-judge-can-debias-itself-awareness-and-self-debiasing-for-reliable-llm-as-a-judge|the self-debiasing source]], the judge can debias itself without additional training: bias-aware prompting alerts the judge to potential target biases before it scores, and self-debiasing makes the judge critique the initial judgment afterward. Self-debiasing improved performance in 20 out of 21 model-bias combinations, with gains up to 15 percentage points across three frontier models; bias-aware prompting produced consistent improvements as well. Three new benchmarks cover authority bias (fabricated citations), confidence bias (assertive phrasing), and formatting bias (structured presentation), evaluating seven bias types in total. A fine-tuned external critic does not generalize to those new types, degrading in 5 out of 9 cases, while prompting generalizes.

[[statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias|The calibration note]] draws the same partition one level up: calibrated scores with intervals fix the imperfect-average behavior, while authorship and cue bias need a different lever entirely. The two fixes stack on different axes. Calibration closes the average error rate with a labeled set and an interval; prompting closes the cue channels the calibration set never sees. A pipeline that does only one leaves the other open, and prompting is what reaches the cues that drive self-preference and authority inflation.

Prompt the judge to reason about bias before scoring and again afterward, keep the human-labeled calibration set as a second rung, and do not trust a fine-tuned external critic to generalize to bias types it has not seen.

## Where it comes from

- [[notes-on-the-judge-can-debias-itself-awareness-and-self-debiasing-for-reliable-llm-as-a-judge|The Judge Can Debias Itself: Awareness and Self-Debiasing for Reliable LLM-as-a-Judge]]

## What this builds on

- [[statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias|Statistical calibration corrects error-rate bias but not authorship bias]]
