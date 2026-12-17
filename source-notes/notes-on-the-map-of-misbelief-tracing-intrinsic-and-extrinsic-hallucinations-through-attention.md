---
type: "source-note"
title: "Notes on: The Map of Misbelief: Tracing Intrinsic and Extrinsic Hallucinations Through Attention Patterns"
raw: "the-map-of-misbelief-tracing-intrinsic-and-extrinsic-hallucinations-through-attention"
url: "https://arxiv.org/html/2511.10837"
created_at: "2026-12-17T11:03:24Z"
updated_at: "2026-12-17T11:03:24Z"
---

# Notes on: The Map of Misbelief: Tracing Intrinsic and Extrinsic Hallucinations Through Attention Patterns

- Source: [[the-map-of-misbelief-tracing-intrinsic-and-extrinsic-hallucinations-through-attention]]
- Link: <https://arxiv.org/html/2511.10837>

## What it says

The authors benchmark hallucination detection on a type-separated protocol, distinguishing intrinsic hallucinations (output contradicts or oversteps the input context) from extrinsic hallucinations (output unsupported by training knowledge), and show that sampling-based methods like Semantic Entropy work well for extrinsic detection but fail on intrinsic ones, while attention aggregation over input or all past tokens gives the best intrinsic detection at roughly an order of magnitude lower cost.

## Claims drawn from this source

- **Extrinsic and intrinsic hallucinations need separate detection protocols.** The faithfulness-versus-factuality split is inadequate: an answer can be factually correct yet unfaithful to the given context, which is an intrinsic hallucination. The authors separate input-contradicting errors from knowledge-gap errors and benchmark each type with curated datasets and AUROC, AURAC and PRR.
- **Sampling-based detection fails on intrinsic hallucinations.** Semantic Entropy, which is strongest on extrinsic benchmarks (PreciseWikiQA and NonExistentRefusal-MixedEntities), performs poorly on SQuAD-v2 unanswerable and FaithEval counterfactual and inconsistent subsets, where contradictory inputs produce consistently structured rather than diverse outputs.
- **Attention aggregation over input tokens best detects intrinsic hallucinations.** RAUQ variants that aggregate attention over the input or across all past tokens substantially outperform other methods on the hardest intrinsic benchmarks (FaithEval-inconsistent and the unanswerable portion of SQuAD-v2), fitting directly the underspecification uncertainty where the model must recognize contradictions or missing information in the input.
- **Single-pass attention detection costs about an order of magnitude less than sampling.** Attention-based uncertainty estimation uses one forward pass through attention maps, reducing computational cost by an order of magnitude compared to Semantic Entropy and EigenScore, which require multiple forward passes.
- **Uncertainty-aware heads and propagation define the RAUQ signal.** Each layer selects its head with the maximal average predecessor-to-current-token attention, computes propagated confidence by blending token probability with propagated signal (alpha in [0.1, 0.9], tuned by grid search), and aggregates token confidences into a layer score as the negative mean logarithm, with the overall score the maximum layer-wise value.
- **Internal uncertainty can diverge from surface-level behavior.** For Mistral-7B, RAUQ Mean Heads scores for SQuAD-v2 unanswerable questions fall between clearly answerable and clearly unanswerable examples, yet the model still produces incorrect answers with an AlignScore of only 0.27, while grounded answerable queries cluster lower with an AlignScore of 0.86.
- **Aggregation strategies that span the input improve interpretability.** All-Past-Tokens and Input-Tokens aggregations beat the original RAUQ baseline and reach near-identical performance, suggesting they could be unified into a single averaging strategy, with Mean-Heads and Rollout head-aggregation modes outperforming the single-head selection.
