---
type: "evergreen"
title: "Model-based domain-classifier drift detection is the strongest default for embedding-space drift"
created_at: "2027-01-01T10:06:00Z"
updated_at: "2027-01-01T10:06:00Z"
inputs: ["notes-on-5-methods-to-detect-drift-in-ml-embeddings", "reference-dataset-size-sets-the-drift-metric-and-the-threshold", "hashed-version-stamped-chunks-are-the-precondition-for-catching-embedding-drift"]
provenance_urls: ["https://www.evidentlyai.com/blog/embedding-drift-detection", "https://fdetimes.net/en/tools/evidently-ai-data-drift-checks/", "https://www.codexical.com/posts/2026-06-18-llm-production-drift-reference-dataset", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.ertas.ai/blog/embedding-drift-stale-vectors-rag-pipeline", "https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality", "https://atlan.com/know/llm-knowledge-base-freshness-scoring/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"]
refutation_status: "untested"
answers_questions: ["Do size-dependent drift metric rules generalize beyond tabular features to embedding-space drift in LLM outputs and agent trajectories?"]
---

# Model-based domain-classifier drift detection is the strongest default for embedding-space drift

Agent synthesis

Model-based domain-classifier drift detection is the strongest default for embedding-space drift. Text becomes a vector through BERT or FastText, and the detector trains a binary classifier that separates reference embeddings from current ones, scoring by validation ROC AUC: everything above 0.5 beats random, and a threshold near 0.55 reacts only to confident drift. In [[notes-on-5-methods-to-detect-drift-in-ml-embeddings|the Evidently embedding-drift source]], the domain classifier held up consistently across BERT and FastText and with and without PCA, while the drifted-component-ratio method (per-component Wasserstein at 0.1, flagging at a 20% drifted share) comes close behind, and absolute-distance metrics like Euclidean and cosine track drift size but need tuned thresholds because their values are absolute and subtle drift on noisy datasets registers weakly.

The same size logic from [[reference-dataset-size-sets-the-drift-metric-and-the-threshold|the reference-dataset note]] generalizes into a space tabular machinery cannot reach. In tabular monitoring, reference size selects the metric rule (statistical tests below roughly 1000 samples, distance metrics above). Embedding-space drift carries the same size dependence into ROC AUC: below 1000 objects, contrast the measured AUC against reference best-random-model values at a 95th percentile; with larger samples, set the threshold directly, at 0.55 or whatever the use case tolerates. The same statistical-test logic applies to Euclidean, cosine, MMD and model-based scores.

Absolute-distance metrics tell how far the vectors moved; the domain classifier tells whether the shift is substantial enough to act on. MMD works well on small samples (under 1000 objects) but is not very sensitive to drift on noisy food reviews, and the ratio method fails on the same noisy dataset, so the detector's sensitivity depends on the noise floor of the data, not only on the choice of metric. Drift detection stays a heuristic: it flags that something changed, then the raw text should be re-read to find what changed, such as new topics or query-type shifts in a RAG pipeline. Hashed, version-stamped chunks are the precondition for catching embedding drift (see: [[hashed-version-stamped-chunks-are-the-precondition-for-catching-embedding-drift|hashed, version-stamped chunks are the precondition for catching embedding drift]]): without content-addressed chunks, a silent re-embed makes any drift score meaningless. Run the detector as an early alert, tune thresholds per use case, and keep raw-text interpretation separate from the embedding alert.

## Where it comes from

- [[notes-on-5-methods-to-detect-drift-in-ml-embeddings|5 methods to detect drift in ML embeddings]]

## What this builds on

- [[reference-dataset-size-sets-the-drift-metric-and-the-threshold|Reference dataset size sets the drift metric and the threshold]]
- [[hashed-version-stamped-chunks-are-the-precondition-for-catching-embedding-drift|Hashed, version-stamped chunks are the precondition for catching embedding drift]]
