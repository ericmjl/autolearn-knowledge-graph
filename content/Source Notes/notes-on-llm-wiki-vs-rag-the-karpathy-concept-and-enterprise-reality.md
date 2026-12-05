---
type: "source-note"
title: "Notes on: LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality"
raw: "llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality"
url: "https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/"
created_at: "2026-12-02T14:01:18Z"
updated_at: "2026-12-02T14:01:18Z"
created: "2026-12-02T14:01:18Z"
date: "2026-12-02"
---
- Archived full text: [[llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|Full archived text, with credits]]
- Link: <https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/>

## What it says

Atlan argues that the LLM wiki and RAG are two answers to the same question at different scales: the wiki wins for small, stable, solo-research corpora (~100 articles, under the 50k-100k token threshold, up to 95% fewer tokens than loading full documents), while RAG wins for large, dynamic, multi-user corpora that exceed the context window. At enterprise scale, neither solves the upstream governance problem, so the catalog layer, connected via MCP or API, is the real answer.

## Claims drawn from this source

- **The wiki approach works below the 50,000-100,000 token threshold.** Beyond that, the index cannot fit in context and LLM context window limits force a retrieval layer regardless of storage format; scale is the entire frame, not a minor caveat.
- **At personal scale the wiki cuts token usage by up to 95%.** The MindStudio analysis found that a three-folder markdown wiki can reduce token consumption by up to 95% compared to naive full-document loading, with roughly 100 articles and ~400,000 words of source material.
- **Enterprise corpora break the wiki on three axes.** Scale (index overflow), access control (markdown folders enforce no RBAC), and concurrency (multiple simultaneous agents create write conflicts without transactional support), per the Epsilla analysis.
- **Karpathy scoped the wiki to individual researchers.** The 'bypasses RAG' framing misrepresents the intent; it was designed for stable, bounded personal corpora, not enterprise architecture.
- **Hybrid architectures layer the wiki over RAG.** The wiki supplies curated, high-confidence seed context (concepts, stable definitions, relationships) before RAG retrieves supporting evidence, improving consistency and reducing hallucinations.
- **Governance, not retrieval architecture, decides the outcome.** If source documents are stale or uncertified, both approaches fail; the enterprise answer is a governed metadata catalog connected to LLMs via MCP or API, with freshness propagated automatically as pipelines run.

## Entities mentioned

- [[Entities/Concept/governance|governance]] (Concept)
- [[Entities/Concept/governed-metadata-catalog|governed metadata catalog]] (Concept)
- [[Entities/Concept/hallucination|hallucination]] (Concept)
- [[Entities/Concept/rag|RAG]] (Concept)
- [[Entities/Concept/wiki|Wiki]] (Concept)
- [[Entities/Method/hybrid-architectures|Hybrid architectures]] (Method)
- [[Entities/Tool/mcp|MCP]] (Tool)
- [[Entities/Metric/token-usage|token usage]] (Metric)
- [[Entities/Organization/atlan|Atlan]] (Organization)
- [[Entities/Organization/epsilla|Epsilla]] (Organization)
- [[Entities/Organization/mindstudio|MindStudio]] (Organization)
- [[Entities/Person/karpathy|Karpathy]] (Person)
