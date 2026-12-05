---
type: "source-note"
title: "Notes on: Self-Preference Bias in LLM-as-a-Judge"
raw: "self-preference-bias-in-llm-as-a-judge"
url: "https://arxiv.org/abs/2410.21819"
created_at: "2026-12-02T17:02:07Z"
updated_at: "2026-12-02T17:02:07Z"
created: "2026-12-02T17:02:07Z"
date: "2026-12-02"
---
- Archived full text: [[self-preference-bias-in-llm-as-a-judge|Full archived text, with credits]]
- Link: <https://arxiv.org/abs/2410.21819>

## What it says

Wataoka, Takahashi, and Ri introduce a quantitative metric for self-preference bias in LLM-as-a-judge evaluation and show that it is driven by output familiarity rather than identity. GPT-4 exhibits a significant degree of self-preference bias, and the paper's analysis shows that LLMs assign significantly higher evaluations to outputs with lower perplexity than human evaluators do, regardless of whether the outputs were self-generated. The authors argue that the essence of self-preference bias is perplexity: LLMs prefer texts more familiar to them.

## Claims drawn from this source

- **LLMs exhibit significant self-preference bias in judging.** The authors' experiments demonstrate that GPT-4 exhibits a significant degree of self-preference bias.
- **Self-preference bias is driven by output familiarity (low perplexity).** The authors hypothesize that LLMs may favor outputs that are more familiar to them, as indicated by lower perplexity.
- **LLMs score low-perplexity outputs higher than human evaluators, even for non-self-generated outputs.** LLMs assign significantly higher evaluations to outputs with lower perplexity than human evaluators, regardless of whether the outputs were self-generated.
- **A quantitative metric for self-preference bias is needed.** Despite the importance of the issue, there is a lack of established methods to measure the self-preference bias quantitatively, and its underlying causes are poorly understood; the paper introduces a novel quantitative metric to measure it.
- **Self-preference bias promotes intrinsic styles and policies.** The self-preference bias in LLMs has posed significant risks, including promoting specific styles or policies intrinsic to the LLMs.

## Entities mentioned

- [[Entities/Concept/output-familiarity|output familiarity]] (Concept)
- [[Entities/Concept/self-preference-bias|Self-Preference Bias]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Metric/perplexity|Perplexity]] (Metric)
- [[Entities/Paper/self-preference-bias-in-llm-as-a-judge|Self-Preference Bias in LLM-as-a-Judge]] (Paper)
