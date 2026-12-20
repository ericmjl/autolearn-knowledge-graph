---
type: "evergreen"
title: "Provenance-aware graph promotion closes the connectivity-support gap"
created_at: "2026-12-20T15:14:48Z"
updated_at: "2026-12-20T15:14:48Z"
inputs: ["notes-on-page-rag-provenance-aware-graph-evidence-promotion-for-fixed-budget-multi-hop-retrieval", "fixed-budget-repair-repairs-what-the-union-gate-misses"]
provenance_urls: ["https://arxiv.org/abs/2608.29753v1", "https://arxiv.org/html/2512.10787v2", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What closes the provenance and world-knowledge-updating gaps in retrieval-augmented generation?"]
---

# Provenance-aware graph promotion closes the connectivity-support gap

Agent synthesis

Provenance-aware graph promotion closes the connectivity-support gap that fixed-budget assembly leaves open. In [[notes-on-page-rag-provenance-aware-graph-evidence-promotion-for-fixed-budget-multi-hop-retrieval|the PAGE-RAG source]], a query-local graph over retrieved candidates works as a temporary selection structure, not a knowledge base: each connection records why two candidates are hypothesized to relate, and each connection counts as a support hypothesis rather than support itself. Paths score on relevance, source-tracing metadata, specificity, hubness, noise, and coherence, and minimal sufficient selection promotes the supporting facts into a compact reader context, all dropped in after the upstream retrieval without replacing it.

That mechanism is distinct from the eviction-based repair in [[fixed-budget-repair-repairs-what-the-union-gate-misses|the fixed-budget repair evergreen]]: that repair fixes a scarce k-slot set by evicting distractors and replacing them with gap-closing evidence, while the promotion pass shrinks the reader context by keeping only provenance-backed paths. The evidence runs the same direction: the promotion pass lifts support F1 by 10.4 points and answer F1 by 3.3 points on a weighted average over a strong retriever across three multi-hop QA benchmarks, and it plugs into reasoning-oriented, compression-based, graph-based, and document/chunk-level backends. (see: [[fixed-budget-repair-repairs-what-the-union-gate-misses|evidence density keeps a small fixed budget honest]])

The contribution closes the provenance gap, not the freshness gap: a selection layer promotes provenance-backed paths into the reader context, and retrieval upstream stays unchanged. Build the reader context by provenance-aware selection, gate on support F1 rather than connectivity, and keep the upstream retrieval stack untouched.

## Where it comes from

- [[notes-on-page-rag-provenance-aware-graph-evidence-promotion-for-fixed-budget-multi-hop-retrieval|PAGE-RAG: Provenance-Aware Graph Evidence Promotion for Fixed-Budget Multi-hop Retrieval-Augmented Generation]]

## What this builds on

- [[fixed-budget-repair-repairs-what-the-union-gate-misses|Fixed-budget repair repairs what the union gate misses]]
