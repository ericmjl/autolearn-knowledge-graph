---
title: "RAG"
---

RAG (retrieval-augmented generation) is a concept in which external documents are retrieved and re-incorporated on every question, re-deriving knowledge from scratch each time.

**Type:** Concept  
**Mentioned in:** 8 notes

## Notes that mention it

- [[Evergreen Notes/compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]] — "RAG, by contrast, retrieves and re-incorporates external documents on every question, re-deriving knowledge from scratch each time."
- [[Evergreen Notes/compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]] — "RAG defers synthesis to query time, so a question spanning five documents costs a full retrieval-plus-synthesis pass every time"
- [[Evergreen Notes/debate-on-contested-questions-manufactures-agreement-instead-of-truth|Debate on contested questions manufactures agreement instead of truth]] — "The RAG evergreen reaches the same boundary from the model side"
- [[Evergreen Notes/grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]] — "RAG redistributes risk across the data pipeline, so each stage needs its own control"
- [[Evergreen Notes/grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]] — "The mechanism: RAG combines two components that each carry their own failure point"
- [[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]] — "retrieval-augmented generation (RAG)"
- [[Source Notes/notes-on-dat-dynamic-alpha-tuning-for-hybrid-retrieval-in-retrieval-augmented-generation|Notes on: DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation]] — "DAT (Dynamic Alpha Tuning) is a hybrid-retrieval framework for RAG that abandons fixed weighting between sparse (BM25) and dense retrieval."
- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "RAG reduces but does not remove hallucinations, so detection must run on the context-question-answer triple."

## Relations

- depended on by [[Entities/Concept/grounding|grounding]] — "Grounding holds only when every RAG stage fails closed" ([[Evergreen Notes/grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
