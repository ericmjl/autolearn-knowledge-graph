---
type: "source-note"
title: "Notes on: Duplicate Vector Search Chunks: Deterministic IDs Beat Random IDs During Ingestion"
raw: "duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion"
url: "https://dev.to/robertmiller4179/duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion-1i81"
created_at: "2026-12-21T20:03:58Z"
updated_at: "2026-12-21T20:03:58Z"
---

# Notes on: Duplicate Vector Search Chunks: Deterministic IDs Beat Random IDs During Ingestion

- Source: [[duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion]]
- Link: <https://dev.to/robertmiller4179/duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion-1i81>

## What it says

The article fixes duplicated vector search chunks by making ingestion idempotent: derive each vector ID from the document ID and chunk position instead of random IDs, detect per-document cardinality drift against the parser output, and fail the ingestion run on mismatch instead of waiting for a user to notice repetitive citations. It also warns against treating retrieval thresholds as the fix, and against letting attempts or retry IDs define data identity.

## Claims drawn from this source

- **Retried bulk ingestion with random IDs multiplies records for one logical chunk.** A bulk worker writing 18 chunks, losing its acknowledgement, and retrying can leave the index holding 36 records; a scheduled recrawl along the same path can make it 54. Similarity search behaves correctly when returning several of them; it cannot infer that independently named records represent one logical chunk.
- **The durable vector ID hash should combine document identity and chunk position.** Derive the vector ID as sha256 of document ID plus chunk index, keeping the original document ID and chunk index in metadata. Chunk index alone is insufficient, and hashing chunk text alone is wrong because identical boilerplate across pages would collide, while small text changes would leave old vectors behind.
- **The early-warning signal is cardinality, not retrieval quality.** The signal that should have fired earlier is this document now owning more indexed chunks than the parser emitted. Work backward from what the on-call sees: two citations with different vector IDs but the same document ID, chunk position, and text.
- **The event record carries document ID, crawl/content version, parser version, parsed count, indexed count, and attempt ID.** Log that small record grouped by document ID and ingestion generation; the attempt ID describes execution and must not be part of the vector ID. Check the count after the upsert becomes visible per the store's consistency behavior.
- **Delete-then-upsert replaces a parse when chunk boundaries may change.** If the new parse may contain fewer or differently bounded chunks, delete records for that document ID, then upsert the complete replacement set. Upsert-with-a-generation followed by cleanup is the alternative that avoids a brief empty interval but requires generation-aware queries and a cleanup path.
- **Never start by tuning top_k or similarity cutoffs.** Lowering top_k, raising a similarity cutoff, or deduplicating identical strings after retrieval can hide the symptom while stale vectors remain addressable, and they fail when duplicates differ only by metadata or whitespace.
- **The alert pipeline should assert generation integrity before thresholds.** Replay one page through two identical ingestion attempts and verify the second leaves the document count unchanged; change the page so the parser emits fewer chunks and verify no old tail chunk appears in search. The change detector should operate on one coherent page generation, and repeated vector IDs or an impossible per-document count should stop the alert and route the failure to operations.
