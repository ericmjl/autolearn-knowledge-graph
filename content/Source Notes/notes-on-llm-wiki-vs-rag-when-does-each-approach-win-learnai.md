---
type: "source-note"
title: "Notes on: LLM Wiki vs RAG: When Does Each Approach Win? | LearnAI"
raw: "llm-wiki-vs-rag-when-does-each-approach-win-learnai"
url: "https://srisatyalokesh.is-a.dev/learn-ai/llm-wiki-vs-rag-when-to-use-each/"
created_at: "2026-12-03T06:01:32Z"
updated_at: "2026-12-03T06:01:32Z"
created: "2026-12-03T06:01:32Z"
date: "2026-12-03"
---
- Archived full text: [[llm-wiki-vs-rag-when-does-each-approach-win-learnai|Full archived text, with credits]]
- Link: <https://srisatyalokesh.is-a.dev/learn-ai/llm-wiki-vs-rag-when-to-use-each/>

## What it says

The article compares LLM Wiki (synthesis compiled at ingest time into a persistent, interlinked wiki) with per-query RAG (retrieval at query time). Neither wins universally: RAG suits large, shared, frequently updated corpora and one-off queries against corpora you do not own; LLM Wiki suits active accumulation over weeks or months, recurring queries on the same base, cross-document synthesis, and contradiction tracking, typically at moderate scale (~100 sources, ~hundreds of pages per Karpathy). RAG struggles past ~5-10 document multi-hop synthesis and degrades beyond 3-hop reasoning; LLM Wiki fails on very large corpora, uncurated ingestion, fast-moving domains, and wikis growing past a few hundred pages without a search layer. Hybrids (wiki-first with RAG fallback, or progressive RAG-to-wiki compilation) capture both strengths.

## Claims drawn from this source

- **RAG wins for large, mostly static, shared corpora.** RAG scales to millions of documents because the index is built once and shared; documentation libraries, paper archives, legal case databases where no one curates the corpus and documents arrive via automated pipelines favor RAG.
- **RAG wins for real-time or frequently updated content.** High-frequency updates (news feeds, streaming data) make LLM Wiki's ingest-time LLM processing cost and latency prohibitive; just-in-time retrieval is the right model.
- **RAG wins for one-off queries on corpora you do not own.** Legal discovery, financial analysis of filings, and acquisition due diligence are one-time queries against a corpus you will not maintain; build a quick index, get answers, discard it.
- **LLM Wiki wins for active accumulation and recurring queries.** During weeks or months of reading in a domain, LLM Wiki compounds each session into a richer base; repeated synthesis questions ('what does my research say about X?') become cheap pre-built wiki reads.
- **RAG struggles with multi-hop synthesis past ~5-10 documents.** Cross-document synthesis questions requiring more than ~5-10 documents' worth of content degrade; multi-hop benchmarks show significant quality drops beyond 3-hop reasoning.
- **LLM Wiki fails at large scale and uncurated ingestion.** Hundreds of sources per day makes per-source LLM processing prohibitive; automated ingestion of arbitrary web content produces noisy wikis.
- **Wikis grow past a few hundred pages without a search layer.** The index-file approach hits limits past a few hundred pages; hybrids add a vector layer underneath the compiled wiki.
- **Karpathy's scale estimate: ~100 sources, ~hundreds of pages.** Karpathy estimates LLM Wiki works surprisingly well at moderate scale (~100 sources, ~hundreds of pages), while RAG on the same corpus struggles with cross-document synthesis around the 50-document mark.

## Entities mentioned

- [[Entities/Concept/contradiction-tracking|contradiction tracking]] (Concept)
- [[Entities/Concept/hybrids|hybrids]] (Concept)
- [[Entities/Concept/llm-wiki|LLM Wiki]] (Concept)
- [[Entities/Concept/multi-hop-synthesis|multi-hop synthesis]] (Concept)
- [[Entities/Concept/rag|RAG]] (Concept)
- [[Entities/Person/karpathy|Karpathy]] (Person)
