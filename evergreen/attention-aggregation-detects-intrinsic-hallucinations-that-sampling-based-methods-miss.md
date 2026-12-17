---
type: "evergreen"
title: "Attention aggregation detects intrinsic hallucinations that sampling-based methods miss"
created_at: "2026-12-17T11:12:55Z"
updated_at: "2026-12-17T11:12:55Z"
inputs: ["notes-on-the-map-of-misbelief-tracing-intrinsic-and-extrinsic-hallucinations-through-attention", "token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production"]
provenance_urls: ["https://arxiv.org/html/2511.10837", "https://vllm.ai/blog/2025-12-14-halugate", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do production systems handle intrinsic hallucinations with no tool context, which token-level detection pipelines cannot verify?"]
---

# Attention aggregation detects intrinsic hallucinations that sampling-based methods miss

Agent synthesis

Intrinsic hallucinations need a different instrument than extrinsic ones: attention aggregation over input tokens catches contradictions with the provided context, while sampling-based methods miss them.

The mechanism comes from [[notes-on-the-map-of-misbelief-tracing-intrinsic-and-extrinsic-hallucinations-through-attention|the misbelief source]]. In that source, intrinsic hallucination is formalized as output that contradicts or oversteps the input context, set against the extrinsic kind that ignores training knowledge, and that split is what the old faithfulness-versus-factuality framing conflates. Its RAUQ variants select uncertainty-aware heads by maximal predecessor-to-current-token attention, propagate confidence by blending token probability with the propagated signal (alpha in 0.1 to 0.9), score a layer as the negative mean logarithm, then take the maximum layer score. Across six open-source models, semantic entropy wins the extrinsic benchmarks like PreciseWikiQA, but it performs poorly on SQuAD-v2 unanswerable and FaithEval counterfactual subsets, where contradictory inputs produce output that is structured rather than diverse. The input-aggregation variants win exactly there, with the largest gains on the hardest intrinsic benchmarks, and they do it in a single forward pass, about an order of magnitude cheaper than sampling.

A Sentinel-ModernBERT pre-filter, a token-level detector and an NLI explainer catch fact-seeking errors against evidence (see: [[token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|the token-level production note]]), but that stack flags intrinsic hallucinations with no tool context as unverifiable. The instrument for that blind spot is attention over input tokens, which asks whether the model leaned on the context at all. Mistral-7B answers SQuAD-v2 unanswerable questions with an AlignScore of 0.27 while RAUQ Mean-Heads flags elevated uncertainty; grounded answerable queries cluster lower at 0.86, so the internal signal stays separable even when the answer is wrong. A flat confidence score cannot do this separation, only a span-leaning attention score can.

In practice the two instruments compose. The cheap pre-filter and the NLI explainer say what a flagged span means; attention over the input says whether the model leaned on the context. Use the NLI layer to explain the flag, add an attention-over-input score whenever the input is the only evidence the system has, and keep the sampling-based detector for extrinsic knowledge gaps, where it remains the strongest option.

## Where it comes from

- [[notes-on-the-map-of-misbelief-tracing-intrinsic-and-extrinsic-hallucinations-through-attention|The Map of Misbelief: Tracing Intrinsic and Extrinsic Hallucinations Through Attention Patterns]]

## What this builds on

- [[token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]]
