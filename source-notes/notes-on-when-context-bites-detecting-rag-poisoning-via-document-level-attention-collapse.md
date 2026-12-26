---
type: "source-note"
title: "Notes on: When Context Bites: Detecting RAG Poisoning via Document-Level Attention Collapse"
raw: "when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse"
url: "https://arxiv.org/html/2608.06947"
created_at: "2026-12-26T07:03:03Z"
updated_at: "2026-12-26T07:03:03Z"
---

# Notes on: When Context Bites: Detecting RAG Poisoning via Document-Level Attention Collapse

- Source: [[when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse]]
- Link: <https://arxiv.org/html/2608.06947>

## What it says

The authors propose D-SCAN, a lightweight detector that watches a RAG generator's internal attention dynamics rather than its output text. Poisoned contexts induce a blind confidence state, where the model is more confident and more deterministic than on clean samples, and an attention collapse, where attention concentrates on the poisoned documents instead of spreading across evidence. A linear classifier over token- and document-level attention features detects attacks on HotpotQA, 2Wiki and Musique, beats the generalized detectors (HaloScope, ReDeep, RevPRAG), stays effective even when attacks fail to change the final answer, and works at a single sampling run.

## Claims drawn from this source

- **Poisoned generation shows blind confidence.** Poisoned samples exhibit higher mean probability of generated tokens and lower divergence and higher sequence cosine similarity than clean samples across ten sampling runs, so uncertainty- and consistency-based output-side checks fail.
- **Poisoning induces attention collapse.** Benign generations allocate dispersed attention across all retrieved documents; attacked generations concentrate attention on the poisoned document, with a sharp drop in document-level attention entropy and an increase in its standard deviation.
- **D-SCAN is a lightweight linear classifier on attention features.** Document-level attention density (aggregated token-level attention weights normalized by document length), plus token- and document-level entropy, variance and density, feed a linear classifier with low computational overhead for real-time inference.
- **Detection stays high even when attacks fail.** The authors show D-SCAN maintains high detection fidelity on attack-failure (resisted) samples, confirming that attention collapse is an intrinsic signature independent of whether the attack produced the target answer.
- **Detection works at N=1 sampling.** Increasing the number of generation samples improves detection, but even the standard single-pass setting (N=1) keeps all AUC scores above 0.8 across benchmarks.
- **Document-level features dominate.** In the ablation, removing document-level attention-distribution features causes a more significant performance drop than removing token-level features, showing cross-document attention hijacking is the dominant signal.
- **Detection accuracy does not scale with model size.** The smaller Qwen2.5-7B significantly outperforms its larger counterparts, indicating the capacity to discern poisoned context is not an emergent property of scale.
