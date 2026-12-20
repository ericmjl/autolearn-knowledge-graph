---
type: "source-note"
title: "Notes on: Stale Retrieval: The Data Quality Problem Your RAG Pipeline Is Hiding - TianPan.co"
raw: "stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co"
url: "https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality"
created_at: "2026-12-20T23:02:22Z"
updated_at: "2026-12-20T23:02:22Z"
---

# Notes on: Stale Retrieval: The Data Quality Problem Your RAG Pipeline Is Hiding - TianPan.co

- Source: [[stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality>

## What it says

The source argues that RAG retrieval is temporally blind: embedding-based retrieval returns the most semantically similar document, not the most recent, so stale content passes faithfulness and groundedness metrics. It describes three failure modes (zombie documents, silent version drift, embedding model version mismatch) and prescribes a freshness pipeline with first-class metadata, change propagation, query-time temporal decay or pre-filtering, and freshness monitoring and regression testing.

## Claims drawn from this source

- **Embedding-based retrieval is temporally blind.** An 18-month-old pricing page and this morning's update look identical to cosine similarity; the standard RAG stack has no concept of whether the retrieved document is still true.
- **The corpus drifts faster than expected.** Research tracking LangChain's documentation corpus found it shrank 67%, from over 11,000 to under 3,700 documents in a single year.
- **Deleted documents persist in the vector store.** Documents deleted from source systems leave embeddings in the index, retrievable on every relevant query; GDPR-deleted documents can persist for months.
- **Zombie documents need a deletion pipeline, not just a deletion API.** CDC connectors (Debezium, Kafka-based), CMS webhook integrations, and scheduled reconciliation jobs are the options; the choice depends on change frequency and tolerable staleness.
- **Silent version drift compounds gradually.** Week one sees both versions semantically close so the new one wins often; by month three the stored embeddings have drifted enough that retrieval behaves unpredictably. Content hashing with periodic re-fetch-and-compare detects mismatches.
- **Embedding model version mismatch degrades silently.** After migrating from one OpenAI embedding model to a newer one, cosine similarity drops from 0.85+ to around 0.65; diagnosis takes days because nothing in the standard stack alerts on version mismatch.
- **Freshness should be a first-class ingestion attribute.** Each document should carry indexed_at, source_last_modified, ttl_days, content_hash, and embedding_model_version; ttl_days differs by content type (pricing seven days, API reference two weeks, compliance six months) and is a product decision.
- **Query-time decay and pre-filtering both work.** A half-life decay with alpha around 0.7 and a 14-day half-life achieves near-perfect retrieval accuracy on freshness-sensitive queries; age-bracket bucketing and database-level time-window pre-filtering are simpler alternatives.
- **A freshness regression suite belongs in CI/CD.** A curated set of time-sensitive queries with known ground truth, run against the live production corpus on every deploy, with a dashboard tracking 25th/50th/75th percentile age of retrieved chunks as a leading indicator.
