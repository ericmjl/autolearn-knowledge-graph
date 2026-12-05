---
type: "source-note"
title: "Notes on: Quantifying and Mitigating Self-Preference Bias of LLM Judges"
raw: "quantifying-and-mitigating-self-preference-bias-of-llm-judges"
url: "https://arxiv.org/html/2604.22891v4"
created_at: "2026-11-29T03:01:34Z"
updated_at: "2026-11-29T03:01:34Z"
created: "2026-11-29T03:01:34Z"
date: "2026-11-29"
---
- Archived full text: [[quantifying-and-mitigating-self-preference-bias-of-llm-judges|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2604.22891v4>

## What it says

The paper quantifies Self-Preference Bias (SPB), the systematic favoring of a judge's own outputs, with a gold-standard-free method: it builds equal-quality pairs (responses within an epsilon-bandwidth of 0.25), verifies discriminability on high-contrast pairs (pi >= 0.8), and measures SPB as the gap between a judge's self-preference rate and a self-excluded Null-PIR baseline. Across 20 models it finds no reliable link between capability and fairness: a class of 'Machiavellian Judges' (e.g. LongCat-Flash-Chat, pi=0.87, beta=0.307; DeepSeek-V3.2, pi=0.82, beta=0.226) shows high discriminability alongside heavy self-preference, and reasoning-augmented models show the strongest directional bias (Qwen3-235B-A22B-Thinking-2507 reaches beta=0.540 in Explanation tasks). It mitigates bias with a structured multi-dimensional pairwise forced-choice protocol (Relevance, Accuracy, Depth, Logic, Clarity), cutting average SPB by 31.5% without retraining, and notes judge selection should weigh discriminability and bias, not reputation.

## Claims drawn from this source

- **SPB is measurable as the gap between a judge's self-preference rate and a self-excluded Null-PIR baseline.** The framework constructs equal-quality pairs (score difference <= 0.25) and quantifies SPB as the difference between the Probabilistic Inclination Ratio (PIR) and a Null-PIR baseline from third-party-only pairs, isolating self-preference from style and length preferences.
- **High capability does not imply fair evaluation.** The analysis of 20 models across quality and discriminability shows weak or no correlation between strong generation scores or high pi (discriminability) and low SPB; DeepSeek-V3-0324 combines top-tier generation with near-zero bias while LongCat-Flash-Chat and DeepSeek-V3.2 combine strong quality with high positive SPB.
- **High-discriminability models can still be systematically biased.** Six models called Machiavellian Judges (e.g. LongCat-Flash-Chat pi=0.87/beta=0.307, DeepSeek-V3.2 pi=0.82/beta=0.226) show both high discriminability and beta > 0.08, rendering them unreliable as judges.
- **Reasoning-augmented models show pronounced directional bias.** Qwen3-235B-A22B-Thinking-2507 reaches its highest SPB values in Explanation (beta=0.540) and Information Provision (beta=0.466) tasks, suggesting reasoning capability may reinforce overconfidence in one's own solutions.
- **Structured multi-dimensional forced-choice evaluation reduces SPB by at least 31.5% on average.** Replacing holistic pointwise scoring with pairwise per-dimension choices (Relevance, Accuracy, Depth, Logic, Clarity) before a majority-vote verdict reduces the average SPB of high-bias models by 31.5%, with LongCat-Flash-Chat recovering 69.9%, while preserving high-contrast discriminability.
- **Judge selection should consider discriminability and bias, not model reputation or size.** The authors classify models into Objective, Machiavellian, Incompetent Randomizer, and Blindly Biased Judges using pi and beta thresholds (pi >= 0.8, |beta| <= 0.08) and recommend jointly considering both rather than generation quality or benchmark reputation.
- **Gold-standard-free SPB measurement is far cheaper than human annotation.** Benchmark-judge scoring consumed 8.508M input and 2.879M output tokens for $77.81, versus an estimated $5,000-$7,500 for human annotation of the same 2,000 model responses.

## Entities mentioned

- [[Entities/Concept/machiavellian-judges|Machiavellian Judges]] (Concept)
- [[Entities/Concept/self-preference-bias|Self-Preference Bias]] (Concept)
- [[Entities/Method/holistic-pointwise-scoring|holistic pointwise scoring]] (Method)
- [[Entities/Method/structured-multi-dimensional-pairwise-forced-choice-protocol|structured multi-dimensional pairwise forced-choice protocol]] (Method)
- [[Entities/Tool/deepseek-v3-0324|DeepSeek-V3-0324]] (Tool)
- [[Entities/Tool/deepseek-v3.2|DeepSeek-V3.2]] (Tool)
- [[Entities/Tool/longcat-flash-chat|LongCat-Flash-Chat]] (Tool)
- [[Entities/Tool/qwen3-235b-a22b-thinking-2507|Qwen3-235B-A22B-Thinking-2507]] (Tool)
- [[Entities/Metric/beta|beta]] (Metric)
- [[Entities/Metric/null-pir-baseline|Null-PIR baseline]] (Metric)
- [[Entities/Metric/pir|PIR]] (Metric)
