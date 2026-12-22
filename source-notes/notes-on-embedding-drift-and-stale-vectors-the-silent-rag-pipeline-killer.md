---
type: "source-note"
title: "Notes on: Embedding Drift and Stale Vectors: The Silent RAG Pipeline Killer"
raw: "embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer"
url: "https://www.ertas.ai/blog/embedding-drift-stale-vectors-rag-pipeline"
created_at: "2026-12-22T18:02:13Z"
updated_at: "2026-12-22T18:02:13Z"
---

# Notes on: Embedding Drift and Stale Vectors: The Silent RAG Pipeline Killer

- Source: [[embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer]]
- Link: <https://www.ertas.ai/blog/embedding-drift-stale-vectors-rag-pipeline>

## What it says

Ertas AI describes embedding drift as the gradual divergence between stored vector representations and the meaning of the content they represent. It has two distinct forms: content drift (source documents changed but the vector store keeps old embeddings) and model drift (the embedding model was updated and new embeddings exist in an incompatible vector space). Both are invisible, since the pipeline keeps running and similarity scores still look normal. The article gives a six-part detection checklist and a reindexing strategy comparison for different corpus sizes, and argues that drift degrades retrieval quality by 1-2% per month, compounding until a full reindex is needed.

## Claims drawn from this source

- **Content drift: source documents changed but stored embeddings still reflect the old versions.** A pricing page updated last month while the vector store keeps the original embeddings, so queries about the new policy retrieve the old content. The article lists everyday causes: document updates without reindexing, partial reindexing jobs that time out mid-corpus, schema changes in source exports, and deleted documents whose embeddings persist.
- **Model drift: embeddings from a newer model live in an incompatible vector space.** Indexing with text-embedding-ada-002 and later querying with text-embedding-3-small compares vectors from different maps; similarity scores are meaningless. Self-hosted upgrades of sentence-transformers and dimension changes (e.g. 1536 to 3072) cause the same failure, and dimensionality reduction can hide it by producing matching reduced dimensions.
- **Detection checklist: golden set regression tests, freshness auditing, hash comparison, model version tracking, similarity distribution monitoring, user feedback correlation.** Run a golden set of 50-100 known query-document pairs weekly and track hit rate at top-1/3/5. Store last_indexed_at per chunk and alert if more than 20% are older than 30 days. Store a content hash with each chunk and compare against current sources. Record the embedding model identifier and version per chunk as a hard alert when multiple versions appear. Track similarity score distributions and correlate thumbs-down feedback with chunk age.
- **Reindexing strategy depends on corpus size.** Startups with a few hundred documents trigger reindex on change events plus a weekly full reindex. Mid-market products with 10K-100K documents use incremental reindex on change events, a monthly full reindex, and source hash comparison. Enterprises with 500K+ documents use rolling reindex at 3-5% daily, triggered reindex for high-priority categories, and shadow reindex for quarterly model upgrades.
- **Upgrade embedding models only when measured gains exceed 5% on a golden set or the current model is deprecated.** Upgrade when regression tests show over 5% improvement, the provider deprecates the current model, a full reindex is already planned, or the new model reduces dimensions. Do not upgrade for marginal benchmark gains under 3%, when downtime or compute is unaffordable, or mid-sprint. Never mix embeddings from different models in one index without metadata isolation, and never upgrade the query-side model without reindexing documents.
- **Retrieval quality degrades 1-2% per month from ignored drift.** Teams that ignore embedding drift pay a compounding tax: imperceptible week to week, devastating over a quarter, so that by the time users complain the store may hold months of stale embeddings and remediation becomes a full reindex instead of incremental maintenance.
