---
type: "evergreen"
title: "Hashed, version-stamped chunks are the precondition for catching embedding drift"
created_at: "2026-12-22T18:10:22Z"
updated_at: "2026-12-22T18:10:22Z"
inputs: ["notes-on-embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer", "freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests"]
provenance_urls: ["https://www.ertas.ai/blog/embedding-drift-stale-vectors-rag-pipeline", "https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality", "https://atlan.com/know/llm-knowledge-base-freshness-scoring/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"]
refutation_status: "untested"
answers_questions: ["What happens to freshness pipelines when embeddings are re-versioned: how do version-mismatch alerts and content hashing interact with temporal decay at query time?"]
---

# Hashed, version-stamped chunks are the precondition for catching embedding drift

Agent synthesis

Hashed and model-versioned chunks are the precondition for catching embedding drift. In [[notes-on-embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer|the drift source]], drift arrives as content drift (source documents change while stored embeddings still reflect the old versions) and as model drift (the indexing model is replaced and new embeddings land in an incompatible vector space, where similarity scores compare coordinates from two different maps). Both forms stay invisible: the pipeline keeps running and scores keep looking normal, so detection runs as a six-part checklist rather than a score read.

Detection mechanics from [[notes-on-embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer|the drift source]] stack onto the rails from [[freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests|the freshness pipeline note]]. The freshness rails are indexed_at, source_last_modified, ttl_days, content_hash, and embedding_model_version in every chunk, with the freshness regression slice gating the build. A stored last_indexed_at turns a weekly audit into a number (more than 20% of chunks older than 30 days flags content drift). A stored content hash catches a missed reindexing that a TTL alone misses, because the hash compares against the live document rather than the index timestamp. Recording the model identifier and version per chunk turns model drift into a hard alert instead of a silent score shift.

Temporal decay still handles the query side, but only against a corpus whose metadata is honest. If a partial reindex leaves 60% of a corpus on stale embeddings, a half-life cannot save the 40% that drifted; the regression slice must also fail on hash mismatches, and re-embeds must be keyed to measured gains, since upgrading the query-side model without reindexing the document-side embeddings compares incompatible spaces. The reindexing cadence tracks corpus size: triggered reindex with a weekly full reindex for small corpora, incremental plus monthly full for 10K-100K documents, rolling 3-5% daily plus shadow reindex for enterprise scale. Freshness cadence should follow the corpus, not habit (see: [[freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests|the freshness pipeline keeps metadata, decay, and regression tests separate]]).

Stamp every chunk with content hash, model version, and index timestamp, and wire the weekly hash comparison into the freshness gate, so the re-embed decision becomes an event measured against a golden set, not a calendar guess.

## Where it comes from

- [[notes-on-embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer|Embedding Drift and Stale Vectors: The Silent RAG Pipeline Killer]]

## What this builds on

- [[freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests|Freshness requires a pipeline of metadata, decay, and regression tests]]
