---
type: "source-note"
title: "Notes on: Query-Adaptive Hybrid Search"
raw: "query-adaptive-hybrid-search"
url: "https://journalclub.io/episodes/query-adaptive-hybrid-search"
created_at: "2026-12-12T13:03:27Z"
updated_at: "2026-12-12T13:03:27Z"
---

# Notes on: Query-Adaptive Hybrid Search

- Source: [[query-adaptive-hybrid-search]]
- Link: <https://journalclub.io/episodes/query-adaptive-hybrid-search>

## What it says

The article walks through QDAP, a framework from ITMO University that replaces the fixed BM25-versus-dense mixing weight in hybrid retrieval with a per-query Alpha predicted from the query embedding itself. It argues that a single static weight for every query is a structural bottleneck, that min-max normalization preserves the shape of score distributions better than reciprocal rank fusion for weighted-sum fusion, and that dense-retriever training should be aimed at the failures of BM25 via antagonist negative sampling.

## Claims drawn from this source

- **A fixed Alpha is a structural bottleneck for hybrid retrieval.** Short natural-language questions benefit from dense semantic retrieval, while queries packed with precise technical jargon favor BM25, so no single blending ratio fits both.
- **QDAP predicts the blending weight per query.** The Query-Driven Alpha Prediction module reads the query up front and predicts the right Alpha dynamically, using the dense-model query embedding that retrieval already produces.
- **BM25 and cosine scores live in different numerical spaces.** BM25 scores are unbounded and vary with corpus size and document length, while cosine similarity is bounded, so unnormalized weighted sums would let BM25 dominate.
- **Min-max normalization preserves score-distribution shape that RRF discards.** RRF throws away raw scores and keeps only rank positions, losing the distributional information about each system's confidence; min-max rescales each system's scores relative to its own max and min for that query.
- **QDAP outputs a distribution over weights, not a single point.** For some queries several nearby weightings perform similarly, so the model is trained on a precomputed per-query performance curve across the full range of weights rather than collapsed to a single optimum.
- **QDAP-S and QDAP-L trade speed against precision.** QDAP-S runs a small prediction head on the existing query embedding with no extra encoding step, while QDAP-L runs a second encoder in parallel for a richer representation before predicting.
- **Antagonist negative sampling trains dense retrieval for hybrid failure modes.** The training set is filtered to query-document pairs where BM25 struggles, then hard negatives are chosen from documents both systems rank highly but that are wrong, teaching the dense encoder to patch the full system's failure modes.
