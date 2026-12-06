---
type: "source-note"
title: "Notes on: Self-Calibrating Eval: The End of Manual Threshold Tuning"
raw: "self-calibrating-eval-the-end-of-manual-threshold-tuning"
url: "https://iris-eval.com/blog/self-calibrating-eval"
created_at: "2026-12-06T00:02:44Z"
updated_at: "2026-12-06T00:02:44Z"
created: "2026-12-06T00:02:44Z"
date: "2026-12-06"
---
- Archived full text: [[self-calibrating-eval-the-end-of-manual-threshold-tuning|Full archived text, with credits]]
- Link: <https://iris-eval.com/blog/self-calibrating-eval>

## What it says

The essay argues that hardcoded eval thresholds decay within months because the environment shifts around them, that teams must tell threshold drift apart from actual quality drift before trusting a failure spike, and that self-calibrating eval (monitor scoring distributions, detect distribution shifts, recommend threshold adjustments, human approves) plus an eval advisor layer keep an eval system useful in live traffic instead of letting it silently become noise.

## Claims drawn from this source

- **Static thresholds decay silently.** Every hardcoded threshold has an expiration date: model providers change pricing, weights, and decoding parameters without announcement; the input distribution of users shifts; token prices change mid-quarter. A $0.50 cost threshold that was the 95th percentile at launch can be the 60th percentile after a price increase.
- **Provider changes arrive without changelog.** A Stanford/Berkeley study (Chen et al., 2023) found GPT-4's rate of directly executable code generations dropped from 52% to 10% in just three months, with no changelog and no API version bump.
- **Most teams do not run online evals.** The LangChain State of Agent Engineering survey (1,340 respondents, late 2025) found only 37% of teams run online evals on production traffic, and the tooling ecosystem offers little support for revisiting configurations after deployment.
- **Threshold drift must be separated from quality drift.** A failure-rate spike can reflect real agent degradation (model weights changed, a prompt regression slipped through) or a miscalibrated instrument; misdiagnosis means either ignoring real problems or burning engineering hours on phantom failures.
- **Self-calibrating eval has four steps.** Monitor scoring distributions over a rolling window bucketed by day or week; detect when the shape of the distribution changes (mean shifts, variance widens, failure rate departs from baseline); recommend adjustments in percentile terms (e.g., "$0.50 is now at the 60th percentile, median cost rose from $0.18 to $0.34; recommend $0.72 to restore 95th percentile targeting"); human approves every change.
- **Auto-tuning without human approval is dangerous.** Auto-adjusting thresholds without human approval can mask genuine quality degradation by silently loosening standards; the system diagnoses and recommends, the human decides.
- **Eval advisor adds attribution, trend, and recommendation.** On a cost failure it can attribute (token usage 3.2x the historical median, driven by a retry loop in the tool-calling chain), give trend context (14th cost failure in the hour, up from a baseline of 2, starting at 2:14 PM when the model endpoint switched from gpt-4-0125 to gpt-4-0314), and recommend (adjust the threshold from $0.50 to $0.68 or investigate the retry loop).
- **Eval as a co-pilot, not a gate.** The essay contrasts eval as a binary check engine light with eval as a mechanic who explains what is wrong; an eval system that cannot explain its own judgments is just a more sophisticated alert, and tracking scoring distributions is the first step.

## Entities mentioned

- [[Entities/Concept/hardcoded-eval-thresholds|hardcoded eval thresholds]] (Concept)
- [[Entities/Concept/quality-drift|quality drift]] (Concept)
- [[Entities/Concept/self-calibrating-eval|self-calibrating eval]] (Concept)
- [[Entities/Concept/threshold-drift|threshold drift]] (Concept)
- [[Entities/Method/eval-advisor|eval advisor]] (Method)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Metric/rate-of-directly-executable-code-generations|rate of directly executable code generations]] (Metric)
- [[Entities/Paper/langchain-state-of-agent-engineering-survey|LangChain State of Agent Engineering survey]] (Paper)
- [[Entities/Paper/stanford-berkeley-study|Stanford/Berkeley study]] (Paper)
