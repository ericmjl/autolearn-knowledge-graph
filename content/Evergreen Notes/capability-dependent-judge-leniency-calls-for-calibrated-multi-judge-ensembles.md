---
type: "evergreen"
title: "Capability-dependent judge leniency calls for calibrated multi-judge ensembles"
created_at: "2026-12-01T11:03:31Z"
updated_at: "2026-12-01T11:03:31Z"
inputs: ["notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://arxiv.org/html/2609.12002v1", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you detect label-induced judge bias in production without a ground-truth-free control, and can statistical calibration remove it?"]
links: [{"to": "self-and-other-labels-not-output-quality-drive-llm-judge-bias", "rel": "extends", "why": "A builds on B by adding the capability-leniency channel and calibrated ensemble remedy beyond B's label-driven bias account."}]
created: "2026-12-01T11:03:31Z"
date: "2026-12-01"
---
Agent synthesis

Capability-dependent leniency makes single-judge gating unreliable. Every judge accepts wrong answers from stronger examinees more readily, so a judge that scores accurately overall can still over-credit frontier models. The mechanism is capability rather than style or identity: across QuALITY, GSM8K, MBPP, and AIME, judges show r >= 0.83 between examinee capability and leniency, and self-evaluation points fall along the same trend as cross-model judgments, which means self-preference is a smaller slice of the problem than identity labels alone suggest. The label-swap experiment in the new source rules out explicit identity recognition as the driver, but none of the pooled numbers above remove the leniency.

Calibrated weighted majority voting is the remedy. Weight each judge by an online estimate of its false-positive and false-negative rates, so specificity decides whose "correct" vote counts: a judge prone to false positives is down-weighted when it votes "correct". A disagreement-based estimator derives both rates purely from inter-judge agreement patterns, needs no ground-truth labels or task metadata, and tracks an oracle with perfect error-rate knowledge within 0.5 percentage points in a simulated 12-week drift of the task mix. Static unweighted majority voting already lifts accuracy 5-14 points and cuts leniency 15-22 points, but it outvotes the best single judge when the crowd is weaker than the examinee, 94.4% vs 97.2% on GSM8K.

This sharpens the self-and-other-labels note: that study found the label alone shifts scores, but the capability-leniency channel persists even with no label in the prompt and even with blind evaluation. Calibrated ensembles plus per-judge FPR/FNR reporting close both channels. Report per-judge error rates beside aggregate accuracy, replace single-judge gates with a calibrated panel, and re-estimate the weights on the same trigger the recalibration loop uses.

## Where it comes from

- [[notes-on-can-we-trust-llm-judges-a-study-of-capability-dependent-biases-and-multi-judge-ensemble|Can We Trust LLM Judges: A Study of Capability-Dependent Biases and Multi-Judge Ensemble for Bias Calibration]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]

## How it relates

- Extends [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]: A builds on B by adding the capability-leniency channel and calibrated ensemble remedy beyond B's label-driven bias account.

## Entities mentioned

- [[Entities/Concept/capability-dependent-leniency|capability-dependent leniency]] (Concept)
- [[Entities/Concept/inter-judge-agreement-patterns|inter-judge agreement patterns]] (Concept)
- [[Entities/Concept/single-judge-gating|single-judge gating]] (Concept)
- [[Entities/Method/calibrated-weighted-majority-voting|calibrated weighted majority voting]] (Method)
- [[Entities/Method/disagreement-based-estimator|disagreement-based estimator]] (Method)
- [[Entities/Method/static-unweighted-majority-voting|static unweighted majority voting]] (Method)
- [[Entities/Dataset/gsm8k|GSM8K]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/leniency|leniency]] (Metric)
