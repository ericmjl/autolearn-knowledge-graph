---
type: "source-note"
title: "Notes on: Beyond Surface-Level Similarity: Hierarchical Contamination Detection for Synthetic Training Data in Foundation Models"
raw: "beyond-surface-level-similarity-hierarchical-contamination-detection-for-synthetic"
url: "https://arxiv.org/html/2511.17602"
created_at: "2026-12-14T16:01:52Z"
updated_at: "2026-12-14T16:01:52Z"
---

# Notes on: Beyond Surface-Level Similarity: Hierarchical Contamination Detection for Synthetic Training Data in Foundation Models

- Source: [[beyond-surface-level-similarity-hierarchical-contamination-detection-for-synthetic]]
- Link: <https://arxiv.org/html/2511.17602>

## What it says

The author (Sushant Mehta) proposes a four-level hierarchical detection framework for semantic-level contamination in synthetic training data for foundation models. Token-level detection uses Min-K% Prob; semantic-level detection combines sentence-transformer embedding similarity, DBSCAN clustering near benchmark embeddings, and distributional anomaly detection; reasoning-pattern detection compares chain-of-thought traces via structured similarity; performance-cliff detection flags models that score much better on original benchmarks than on semantically equivalent paraphrases. On MMLU, GSM8K and HumanEval, semantic-level contamination evades existing methods (F1 0.17-0.55), while the hierarchical framework reaches F1 0.755, and reasoning-pattern contamination is caught at F1 0.65 where baselines reach only 0.21-0.31.

## Claims drawn from this source

- **Semantic-level contamination evades token-level detectors.** Synthetic data that clusters conceptually near benchmarks without lexical overlap scores F1 0.165 for n-gram overlap, 0.49 for embedding similarity and 0.55 for LLM Decontaminator.
- **Hierarchical detection recovers most semantic contamination.** Combining embedding similarity with DBSCAN clustering and distributional anomaly detection achieves F1 0.755 on semantic contamination, a 20.5% absolute improvement over the best baseline.
- **Reasoning-pattern contamination is nearly invisible to baselines.** Baselines detect reasoning-pattern contamination at only F1 0.21-0.31; chain-of-thought trace comparison reaches F1 0.65.
- **Performance cliffs flag memorized benchmarks.** Models that score 82% on the original MMLU items but 64% on paraphrased versions show an 18% drop; GSM8K and HumanEval show moderate 8% drops, and the framework flags all three.
- **Detection cost is practical.** The full framework processes 1000 samples against 500 benchmark samples in about 68 minutes on a single V100 GPU, roughly 4 seconds per sample.
- **Ground truth uses blind expert annotation.** Three ML researchers labeled scenarios independently with Fleiss kappa 0.83 (substantial agreement), blind to detection output, with disagreements resolved by discussion.
