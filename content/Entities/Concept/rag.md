---
title: "RAG"
---

RAG (retrieval-augmented generation) is a concept in which external documents are retrieved and re-incorporated on every question, re-deriving knowledge from scratch each time.

**Type:** Concept  
**Mentioned in:** 14 notes

## Notes that mention it

- [[Evergreen Notes/compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]] — "RAG, by contrast, retrieves and re-incorporates external documents on every question, re-deriving knowledge from scratch each time."
- [[Evergreen Notes/compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]] — "RAG defers synthesis to query time, so a question spanning five documents costs a full retrieval-plus-synthesis pass every time"
- [[Evergreen Notes/debate-on-contested-questions-manufactures-agreement-instead-of-truth|Debate on contested questions manufactures agreement instead of truth]] — "The RAG evergreen reaches the same boundary from the model side"
- [[Evergreen Notes/grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]] — "RAG redistributes risk across the data pipeline, so each stage needs its own control"
- [[Evergreen Notes/grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]] — "The mechanism: RAG combines two components that each carry their own failure point"
- [[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]] — "retrieval-augmented generation (RAG)"
- [[Source Notes/notes-on-dat-dynamic-alpha-tuning-for-hybrid-retrieval-in-retrieval-augmented-generation|Notes on: DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation]] — "DAT (Dynamic Alpha Tuning) is a hybrid-retrieval framework for RAG that abandons fixed weighting between sparse (BM25) and dense retrieval."
- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "RAG reduces but does not remove hallucinations, so detection must run on the context-question-answer triple."
- [[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]] — "most RAG failures are freshness failures, not retrieval failures"
- [[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]] — "LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision"
- [[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]] — "rather than retrieving raw documents at query time (RAG)"
- [[Source Notes/notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|Notes on: LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality]] — "the LLM wiki and RAG are two answers to the same question at different scales"
- [[Source Notes/notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|Notes on: LLM Wiki vs RAG: When Does Each Approach Win? \| LearnAI]] — "RAG scales to millions of documents because the index is built once and shared"
- [[Source Notes/notes-on-mastering-rag-8-failure-modes-to-evaluate-before-going-to-production-splunk|Notes on: Mastering RAG: 8 Failure Modes to Evaluate Before Going to Production \| Splunk]] — "Splunk argues that RAG systems fail quietly in production"

## Relations

- contrasts with [[Entities/Concept/knowledge-graphs|knowledge graphs]] — "RAG, memory systems, and knowledge graphs each fail differently: RAG through document staleness, memory through personalization drift, and knowledge graphs through entity decay." ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- contrasts with [[Entities/Method/memory|Memory]] — "RAG, memory systems, and knowledge graphs each fail differently: RAG through document staleness, memory through personalization drift, and knowledge graphs through entity decay." ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- depends on [[Entities/Concept/hybrid-search|hybrid search]] — "forcing the addition of hybrid search and quietly becoming RAG" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- part of [[Entities/Concept/freeze-axis|freeze axis]] — "LLM Wiki and RAG are not competitors but two positions on one freeze axis" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- part of [[Entities/Concept/llm-wiki|LLM Wiki]] — "above 500 pages LLM Wiki is a layer on top of RAG, not a replacement" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- contrasts with [[Entities/Tool/index.md|Index.md]] — "index.md avoids embedding-based RAG at moderate scale." ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- contrasts with [[Entities/Concept/llm-wiki|LLM Wiki]] — "LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- contrasts with [[Entities/Concept/llm-wiki|LLM Wiki]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG)" ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- contrasts with [[Entities/Concept/llm-wiki|LLM Wiki]] — "The article compares LLM Wiki (synthesis compiled at ingest time into a persistent, interlinked wiki) with per-query RAG (retrieval at query time)." ([[Source Notes/notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|Notes on: LLM Wiki vs RAG: When Does Each Approach Win? \| LearnAI]])
- contrasts with [[Entities/Concept/wiki|Wiki]] — "the LLM wiki and RAG are two answers to the same question at different scales" ([[Source Notes/notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|Notes on: LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality]])
- depended on by [[Entities/Concept/grounding|grounding]] — "Grounding holds only when every RAG stage fails closed" ([[Evergreen Notes/grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]])
- improved on by [[Entities/Concept/llm-wiki|LLM Wiki]] — "Karpathy estimates LLM Wiki works surprisingly well at moderate scale (~100 sources, ~hundreds of pages), while RAG on the same corpus struggles with cross-document synthesis around the 50-document mark." ([[Source Notes/notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|Notes on: LLM Wiki vs RAG: When Does Each Approach Win? \| LearnAI]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
