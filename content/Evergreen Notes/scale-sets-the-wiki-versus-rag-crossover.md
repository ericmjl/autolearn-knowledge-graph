---
type: "evergreen"
title: "Scale sets the wiki-versus-RAG crossover"
created_at: "2026-12-02T14:02:07Z"
updated_at: "2026-12-02T14:02:07Z"
inputs: ["notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality", "compiled-wikis-beat-per-query-rag-at-moderate-scale"]
provenance_urls: ["https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["Where does the compiled-wiki vs per-query RAG crossover actually happen as corpus grows past thousands of sources?"]
links: [{"to": "compiled-wikis-beat-per-query-rag-at-moderate-scale", "rel": "extends", "why": "A builds on B’s moderate-scale wiki-versus-RAG claim and adds a hard token ceiling, enterprise-scale limits, and a governed-metadata alternative."}]
created: "2026-12-02T14:02:07Z"
date: "2026-12-02"
---
Agent synthesis

Scale sets the crossover between the compiled wiki and per-query RAG: the wiki wins below roughly 50,000 to 100,000 tokens of curated knowledge, and retrieval is forced beyond it, regardless of storage format.

The moderate-scale note established that a compiled, interlinked wiki beats per-query retrieval by avoiding re-derivation and surfacing contradictions. The Atlan enterprise analysis pins down where that advantage ends. A three-folder wiki (raw/, wiki/, index.md) cuts token usage by up to 95% against naive full-document loading at roughly 100 articles and ~400,000 words of source material, but the index cannot fit in a context window past 50,000-100,000 tokens, so a retrieval layer is mandatory regardless of whether storage is markdown or a vector database. Beyond that threshold, scale is not a minor caveat; it is the entire frame.

The wiki also fails on two axes the moderate-scale note never prices in: access control and concurrency. Markdown folders enforce no role-based permissions, and multiple simultaneous agents writing to a shared wiki create write conflicts without transactional support. Karpathy scoped the approach explicitly to individual researchers with stable, bounded corpora, so the limits are consequences of the design assumptions, not bugs. At enterprise scale the catalog is the structurally equivalent layer: curated summaries, lineage, certification status, freshness propagation, and RBAC, connected to LLMs via MCP or API. The upstream governance problem, whether the source documents are stale or uncertified, fails both architectures identically.

Practical rule: treat the wiki as a bounded-scale tool with a hard token ceiling, layer it as curated seed context over RAG once the corpus outgrows the index, and at enterprise scale invest in a governed metadata layer rather than a bigger markdown folder (see: compiled wikis beat per-query RAG at moderate scale).

## Where it comes from

- [[notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality]]

## What this builds on

- [[compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis beat per-query RAG at moderate scale]]

## How it relates

- Extends [[compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]]: A builds on B’s moderate-scale wiki-versus-RAG claim and adds a hard token ceiling, enterprise-scale limits, and a governed-metadata alternative.

## Referenced by

- Extended by [[retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]]: Note A builds on Note B's hard 50,000-100,000-token crossover and adds a new mechanism/scope: the ceiling depends on the fused retrieval stack and exact-entity task success, not token count alone.

## Entities mentioned

- [[Entities/Concept/catalog|catalog]] (Concept)
- [[Entities/Concept/compiled-wiki|Compiled wiki]] (Concept)
- [[Entities/Concept/compiled-interlinked-wiki|compiled, interlinked wiki]] (Concept)
- [[Entities/Concept/per-query-rag|per-query RAG]] (Concept)
- [[Entities/Concept/per-query-retrieval|per-query retrieval]] (Concept)
- [[Entities/Concept/rbac|RBAC]] (Concept)
- [[Entities/Method/naive-full-document-loading|naive full-document loading]] (Method)
- [[Entities/Method/three-folder-wiki|three-folder wiki]] (Method)
- [[Entities/Tool/api|API]] (Tool)
- [[Entities/Tool/mcp|MCP]] (Tool)
- [[Entities/Metric/token-usage|token usage]] (Metric)
