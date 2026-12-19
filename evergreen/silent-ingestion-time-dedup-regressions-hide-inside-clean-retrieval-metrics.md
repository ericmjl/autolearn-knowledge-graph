---
type: "evergreen"
title: "Silent ingestion-time dedup regressions hide inside clean retrieval metrics"
created_at: "2026-12-19T16:10:47Z"
updated_at: "2026-12-19T16:10:47Z"
inputs: ["notes-on-the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates", "repeated-poisoned-passages-flip-detection-direction-across-models"]
provenance_urls: ["https://tianpan.co/blog/2026/06/03/the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates", "https://arxiv.org/html/2610.41012", "https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does the repeated-poisoned-passage detection flip generalize beyond these four models and SciFact, and what retrieval-boundary patterns do production RAG pipelines use to dedupe near-identical passages?"]
---

# Silent ingestion-time dedup regressions hide inside clean retrieval metrics

Agent synthesis

A silent ingestion-time dedup regression hides inside clean retrieval metrics, and the model compounds the failure by reading repeated chunks as independent confirmation.

The mechanism is mechanical. According to [[notes-on-the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates|the dedup source]], the ingestion pipeline strips whitespace, lowercases text, removes zero-width characters, hashes the result, and skips any chunk whose hash matches one already indexed. A refactor that drops the lowercase step from one call site leaves the coverage-only test green, so the vector store fills with two entries for every paragraph that exists in mixed case. At retrieval time, cosine similarity ranks both copies near the top, a top-five becomes effectively a top-two, and the eval slice for the broken topic moves only a quarter of a point in the wrong direction. Production teams report roughly 80 percent of RAG accuracy issues trace to data-quality problems including duplication.

Every retrieval metric computes on the index as if the index were already deduplicated, so the scores stay flat while the duplication spreads. According to [[repeated-poisoned-passages-flip-detection-direction-across-models|the poisoned-passage note]], near-identical paraphrases are not independent sources: when the same false claim appears once in the minority condition and as six paraphrases in the majority condition, four model families flip detection direction, from rising Apertus and Aya to falling Mistral-Nemo and Gemma. The retrieval side and the model side fail together, and each side is blind to the other (see: [[repeated-poisoned-passages-flip-detection-direction-across-models|cross-document agreement reads as corroboration to some models while looking like a pattern to others]]).

The two ideas bind: the index invariant and the model's reading of it both depend on a dedup step that is never verified. Production pipelines that dedupe at ingestion alone will not notice the regression; defense in depth at the retrieval boundary, plus alerting on the per-document chunk count and top-K concentration, is what catches it. Read the individual context windows when an eval moves, and treat any pipeline that trusts its own aggregate counts as unverified.

## Where it comes from

- [[notes-on-the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates|The RAG Dedup Step That Broke Silently and Flooded Your Top-K With Near-Duplicates - TianPan.co]]

## What this builds on

- [[repeated-poisoned-passages-flip-detection-direction-across-models|Repeated poisoned passages flip detection direction across models]]
