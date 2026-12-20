---
type: "source-note"
title: "Notes on: PAGE-RAG: Provenance-Aware Graph Evidence Promotion for Fixed-Budget Multi-hop Retrieval-Augmented Generation"
raw: "page-rag-provenance-aware-graph-evidence-promotion-for-fixed-budget-multi-hop-retrieval"
url: "https://arxiv.org/abs/2608.29753v1"
created_at: "2026-12-20T15:03:28Z"
updated_at: "2026-12-20T15:03:28Z"
---

# Notes on: PAGE-RAG: Provenance-Aware Graph Evidence Promotion for Fixed-Budget Multi-hop Retrieval-Augmented Generation

- Source: [[page-rag-provenance-aware-graph-evidence-promotion-for-fixed-budget-multi-hop-retrieval]]
- Link: <https://arxiv.org/abs/2608.29753v1>

## What it says

PAGE-RAG is a provenance-aware evidence promotion method for multi-hop RAG. It builds a query-local graph over retrieved candidates, records why candidates connect, treats each connection as a support hypothesis rather than support itself, scores candidate paths with relevance, source-tracing metadata, specificity, hubness, noise, and coherence signals, then applies minimal sufficient selection to promote supporting facts into a compact reader context. It works as a full retrieval-to-reading pipeline or as a plug-in stage after existing retrieval or RAG systems.

## Claims drawn from this source

- **Narrow retrieval misses indispensable hops.** Multi-hop question answering in RAG often benefits from retrieving beyond the candidates that will finally be read, because narrow retrieval can miss an indispensable hop while expanded retrieval introduces topical distractors.
- **Connectivity does not equal support.** PAGE-RAG records why candidates are connected and treats each connection as a support hypothesis rather than support itself, identifying the failure mode as a connectivity-support gap.
- **Paths are scored on six signals.** PAGE-RAG scores candidate paths with relevance, source-tracing metadata, specificity, hubness, noise, and coherence signals, then applies minimal sufficient selection to promote supporting facts into a compact reader context.
- **Plug-in insertion after existing RAG.** The promotion stage can be inserted after existing retrieval or RAG systems without replacing their upstream retrieval logic, and can also serve as a complete retrieval-to-reading pipeline.
- **Benchmarks.** Across three multi-hop QA benchmarks under the same final budget, PAGE-RAG improves support F1 and answer F1 by 10.4 and 3.3 points on a weighted average over a strong retriever, and further improves all reported RAG backends including reasoning-oriented, compression-based, graph-based, and document/chunk-level systems.
