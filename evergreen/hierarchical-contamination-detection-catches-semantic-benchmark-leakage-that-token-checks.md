---
type: "evergreen"
title: "Hierarchical contamination detection catches semantic benchmark leakage that token checks miss"
created_at: "2026-12-14T16:11:36Z"
updated_at: "2026-12-14T16:11:36Z"
inputs: ["notes-on-beyond-surface-level-similarity-hierarchical-contamination-detection-for-synthetic", "notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases", "surface-matching-cannot-certify-a-rewritten-benchmark-prompt"]
provenance_urls: ["https://arxiv.org/html/2511.17602", "https://nexbytelab.com/ngram-dedup-paraphrase-benchmark-leak-detection/", "https://arxiv.org/abs/2607.20911", "https://arxiv.org/html/2606.12344v2", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do you quantify content-level similarity between mutated benchmark prompts at scale, beyond word-set Jaccard?"]
---

# Hierarchical contamination detection catches semantic benchmark leakage that token checks miss

Agent synthesis

Token-level contamination checks pass while semantic-level leakage lingers in the data behind the benchmark, and a four-level framework catches it. In [[notes-on-beyond-surface-level-similarity-hierarchical-contamination-detection-for-synthetic|the new source note]], the author stacks Min-K% Prob at the token level, embedding similarity plus DBSCAN clustering and distributional anomaly detection at the semantic level, chain-of-thought trace comparison for reasoning patterns, and performance-cliff detection on paraphrased variants. On semantic-level contamination the F1 rises from 0.49 to 0.755, and on reasoning-pattern contamination it reaches 0.65 where baselines manage only 0.21-0.31.

The n-gram blindness in [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|the n-gram source note]] is the same blindness at a different scale: exact copies keep 100% recall while reorder and synonym variants collapse to 0-47%. The hierarchical signals recover most of what that blindness skips. Embedding similarity alone still leaves a false-positive problem, but cluster membership plus distributional anomaly detection separates synthetic samples that cluster near benchmark embeddings from ordinary training data, and the performance cliff adds a behavioral signal no token check has: on MMLU the model drops from 82% to 64% precision across paraphrased variants, with moderate 8% drops on GSM8K and HumanEval, and the framework flags all three.

According to [[surface-matching-cannot-certify-a-rewritten-benchmark-prompt|the surface-matching note]], the rewrite itself is the attack surface, while the hierarchical framework treats the training data behind the benchmark as the attack surface. Both share the same lesson: a clean surface result is a floor, not a certificate. Audit synthetic data with the four signals, calibrate thresholds on known contaminated and clean pairs, rely on blind expert ground truth (Fleiss kappa 0.83 in [[notes-on-beyond-surface-level-similarity-hierarchical-contamination-detection-for-synthetic|the new source note]]), and treat a false negative at one level as a reason to descend the hierarchy rather than to stop.

## Where it comes from

- [[notes-on-beyond-surface-level-similarity-hierarchical-contamination-detection-for-synthetic|Beyond Surface-Level Similarity: Hierarchical Contamination Detection for Synthetic Training Data in Foundation Models]]
- [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|Benchmark Contamination Detection: N-grams Miss Paraphrases]]

## What this builds on

- [[surface-matching-cannot-certify-a-rewritten-benchmark-prompt|Surface matching cannot certify a rewritten benchmark prompt]]
