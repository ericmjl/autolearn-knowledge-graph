---
type: "source-note"
title: "Notes on: The RAG Dedup Step That Broke Silently and Flooded Your Top-K With Near-Duplicates - TianPan.co"
raw: "the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates"
url: "https://tianpan.co/blog/2026/06/03/the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates"
created_at: "2026-12-19T16:01:59Z"
updated_at: "2026-12-19T16:01:59Z"
---

# Notes on: The RAG Dedup Step That Broke Silently and Flooded Your Top-K With Near-Duplicates - TianPan.co

- Source: [[the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates]]
- Link: <https://tianpan.co/blog/2026/06/03/the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates>

## What it says

The article walks through how a RAG pipeline degrades for weeks without a single metric noticing: a refactor silently drops the lowercase step from an ingestion-time dedup pass, so the same paragraph lands in the vector store multiple times under different casings. The retriever ranks every copy correctly by cosine similarity, so relevance metrics stay clean while the top-five becomes effectively a top-two. Downstream, the model reads the repeated chunks as independent confirmations and compounds the bias, and no retrieval metric flags the regression because every metric assumes the index is already deduplicated.

## Claims drawn from this source

- **A retrieval pipeline can degrade for weeks with no metric noticing.** Relevance scores look fine, retrieval latency is unchanged, and the eval slice for the broken topic moves only a quarter of a point in the wrong direction, which a weekly review chalks up to noise.
- **The ingestion-time dedup pass is the first line of defense and it can silently regress.** The process strips whitespace, lowercases text, removes zero-width characters, hashes the result, and skips any chunk whose hash matches one already indexed.
- **A coverage-only test masks a dropped normalization step.** A refactor renamed an import and moved a helper; the lowercase step was dropped from one call site, and the test that would have caught it was a coverage-only test asserting only that the function returns a string.
- **Case-sensitive embeddings keep duplicate copies ranked next to each other.** The duplicate vectors are not identical because the tokenizer is case-sensitive in places the embedding model treats as semantically equivalent, so two top-five slots get spent on the same content.
- **Retrieval metrics cannot see ingestion-time dedup regressions.** Every retrieval metric is computed under the assumption that the index has already been deduplicated, so the scores are measuring the right thing for the wrong index.
- **Production teams trace roughly 80 percent of RAG accuracy issues to data-quality problems including duplication.** The failure mode is the one you cannot easily attribute to a single retrieval call, and the answer-quality eval sits two stages downstream where the duplication has already been smeared across every query that touches the duplicated topic.
- **The model compounds the failure by treating repeated chunks as independent confirmations.** The context window lacks a 'these are the same source' annotation, so three near-identical chunks read as three independent items; queries hitting duplicated content get systematically more confident answers, whether the claim is right or wrong.
