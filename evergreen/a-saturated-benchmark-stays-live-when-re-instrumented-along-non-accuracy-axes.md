---
type: "evergreen"
title: "A saturated benchmark stays live when re-instrumented along non-accuracy axes"
created_at: "2026-12-13T13:16:10Z"
updated_at: "2026-12-13T13:16:10Z"
inputs: ["notes-on-measuring-beyond-accuracy-saturation", "notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation", "evaluation-instruments-decay-with-age-and-exposure-and-refresh-restores-discriminative"]
provenance_urls: ["https://www.howardism.dev/articles/measuring-beyond-accuracy-saturation", "https://arxiv.org/html/2602.16763v4", "https://www.codexical.com/posts/2026-06-18-llm-production-drift-reference-dataset", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What are the leading indicators that an eval instrument is decaying, and how often should it re-baseline before the top models stop differing?"]
---

# A saturated benchmark stays live when re-instrumented along non-accuracy axes

Agent synthesis

A benchmark that saturates in accuracy still carries measurable signal, so the right move is to keep it and re-instrument it along non-accuracy axes rather than retire it for a harder successor. Saturation compresses the top of the pass-rate spread and removes discriminative power from the headline number, but the benchmark can still rank agents on reliability, efficiency, scaffold contribution, and human-agent collaboration.

In [[notes-on-measuring-beyond-accuracy-saturation|the re-instrumentation source]], the mechanism is measured on CORE-Bench Hard. Outcome consistency rises with accuracy (r≈+0.94), while the mean empirical pass rate is 93% against 32.1% self-reported confidence and a discrimination AUROC of 0.51-0.64. GPT-5.3-Codex (medium) costs roughly 60% less than GPT-5.4 at the same 97.4% accuracy. The two scaffolds on Opus 4.5 disagree on 31% of capsules, an oracle router reaches 100%, and direct fixes succeed 95.2% of the time against 67.8% for rewrites. Saturation also surfaces validity threats that weaker agents never exposed: log analysis over the 45 original tasks plus 27 candidates found 15 task-level errors and 20 exploitable shortcuts, and the repaired suite still saturated at 100% with the next four agents at ~97.4%.

According to [[notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation|the saturation study]], saturation rises with age: 42.9% of benchmarks younger than 24 months show high or very high saturation against 54.5% of those older than 60 months, driven by age and test-set scale. In [[evaluation-instruments-decay-with-age-and-exposure-and-refresh-restores-discriminative|the decay note]], the principled trigger for refresh is the loss of statistical separation. The instrument survives that trigger by being re-instrumented rather than replaced: the accuracy number stops separating the field, and the reliability, efficiency, scaffold-contribution and human-uplift axes keep the benchmark ranking agents.

The cadence is a state check, not a calendar. Watch the spread between the top slices, report confidence intervals beside pass rates, and treat the closure of that spread as the re-instrumentation signal rather than a retirement signal. Keep the anchor set, re-baseline on the trigger, and add reliability, efficiency, scaffold-contribution and human-uplift measurement so the saturated benchmark still ranks the field.

## Where it comes from

- [[notes-on-measuring-beyond-accuracy-saturation|Measuring Beyond Accuracy Saturation]]
- [[notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation|When AI Benchmarks Plateau: A Systematic Study of Benchmark Saturation]]

## What this builds on

- [[evaluation-instruments-decay-with-age-and-exposure-and-refresh-restores-discriminative|Evaluation instruments decay with age and exposure, and refresh restores discriminative power]]
