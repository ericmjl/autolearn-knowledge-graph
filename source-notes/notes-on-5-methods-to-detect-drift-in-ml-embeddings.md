---
type: "source-note"
title: "Notes on: 5 methods to detect drift in ML embeddings"
raw: "5-methods-to-detect-drift-in-ml-embeddings"
url: "https://www.evidentlyai.com/blog/embedding-drift-detection"
created_at: "2027-01-01T10:01:19Z"
updated_at: "2027-01-01T10:01:19Z"
---

# Notes on: 5 methods to detect drift in ML embeddings

- Source: [[5-methods-to-detect-drift-in-ml-embeddings]]
- Link: <https://www.evidentlyai.com/blog/embedding-drift-detection>

## What it says

Evidently compared five drift-detection methods on three text datasets (Wikipedia comments, news categories, food reviews, using BERT and FastText embeddings, with and without PCA to 30 dimensions) injected with artificial class-shift. The domain-classifier (model-based, ROC AUC of a binary reference-vs-current classifier) gives the best consistent default; the drifted-component-ratio method is a close second; absolute-distance metrics (Euclidean, cosine) are useful for tracking drift size but need tuned thresholds; MMD and the ratio method both miss drift on noisy food reviews. No universal definition of drift correlates to model quality, so thresholds must be tuned per use case, and interpretation of what changed should move from embedding space back to raw data.

## Claims drawn from this source

- **Domain-classifier (model-based) detection is a good default.** Training a binary classifier to discriminate reference vs current embeddings and scoring it by ROC AUC (above 0.5 beats random, e.g. 0.55 threshold) gives consistent results across embeddings and PCA setting, easy to interpret with reasonable compute.
- **The drifted-component-ratio method is a close second.** Treat each embedding as a structured numerical table, test each component (e.g. Wasserstein 0.1 threshold) for drift between reference and current, then estimate the share of drifted components (e.g. flag at 20%). No multiple-testing correction is needed because the overall share is what matters.
- **Absolute-distance metrics need tuned thresholds.** Averaging embeddings into one representative vector per dataset and measuring Euclidean distance (or cosine) tracks drift size but values are absolute, so a few experiments are needed to set the alert threshold; application is less sensitive on subtle drift like food reviews.
- **MMD is useful on small datasets.** MMD measures mean-embedding distance in an RKHS; threshold directly for large datasets, or compare current values against reference percentiles (95%) for datasets under 1000 objects; it is not very sensitive to drift on noisy food reviews.
- **Statistical testing applies to small samples.** For smaller samples (e.g. below 1000), compare the measured distance/ROC AUC/MMD to reference values at a set percentile (95% default) rather than raw thresholds; this avoids false positives.
- **Embedding drift is useful for RAG and high-volume input analysis.** With LLM systems, embedding drift matters for retrieval pipelines and high-volume input analysis, catching changes in query types, document content, or language, though drift detection alone does not fully capture quality in frequent-topic-shift regimes.
- **Drift detection should stay separate from interpretation.** Embeddings give an early alert that something changed; after drift is detected, raw data should be analyzed to locate and interpret specific changes such as new topics appearing in the dataset.
