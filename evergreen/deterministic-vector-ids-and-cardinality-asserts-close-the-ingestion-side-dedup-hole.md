---
type: "evergreen"
title: "Deterministic vector IDs and cardinality asserts close the ingestion-side dedup hole"
created_at: "2026-12-21T20:10:21Z"
updated_at: "2026-12-21T20:10:21Z"
inputs: ["notes-on-duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion", "silent-ingestion-time-dedup-regressions-hide-inside-clean-retrieval-metrics"]
provenance_urls: ["https://dev.to/robertmiller4179/duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion-1i81", "https://tianpan.co/blog/2026/06/03/the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates", "https://arxiv.org/html/2610.41012", "https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What monitoring patterns catch silent index dedup regressions before top-k quality visibly degrades?"]
---

# Deterministic vector IDs and cardinality asserts close the ingestion-side dedup hole

Agent synthesis

Deterministic vector IDs and a parsed-versus-indexed cardinality assert close the ingestion-side hole that clean retrieval metrics cannot see.

In [[notes-on-duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion|the deterministic-ID source]], the fix lives on the write path. Each vector ID hashes the document identity and the chunk position in the current parse, so a retry of an acknowledged write overwrites the same record instead of appending another. Hashing the chunk text alone is a worse default: identical boilerplate across pages would collide, and small text changes would leave the old vector behind. The early-warning signal is cardinality, not retrieval quality: a document now owns more indexed chunks than the parser emitted. An assert on parsed-versus-indexed counts, grouped by document ID and ingestion generation, fails the ingestion run instead of waiting for a user to notice repetitive citations.

According to [[silent-ingestion-time-dedup-regressions-hide-inside-clean-retrieval-metrics|the dedup-regression evergreen]], per-document chunk counts and top-K concentration are the alerts that surface the rot before top-k quality visibly degrades. In [[notes-on-duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion|the deterministic-ID source]], the alert fires on the same parity it was supposed to maintain, and the event record carries document ID, crawl or content version, parser version, parsed count, indexed count, and ingestion attempt ID, with the attempt ID never part of the vector ID.

The two halves agree: the retrieval side keeps the eval honest, the write side keeps the index honest. Replay one page through two identical attempts and confirm the count does not move; rerun the parse with fewer chunks and confirm no old tail chunk survives in search. Alert on cardinality mismatch at the ingestion boundary, then let retrieval metrics measure a clean index (see: [[silent-ingestion-time-dedup-regressions-hide-inside-clean-retrieval-metrics|a silent ingestion-time dedup regression hides inside clean retrieval metrics]]).

## Where it comes from

- [[notes-on-duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion|Duplicate Vector Search Chunks: Deterministic IDs Beat Random IDs During Ingestion]]

## What this builds on

- [[silent-ingestion-time-dedup-regressions-hide-inside-clean-retrieval-metrics|Silent ingestion-time dedup regressions hide inside clean retrieval metrics]]
