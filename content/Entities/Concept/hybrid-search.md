---
title: "hybrid search"
---

Hybrid search is a search approach that replaces a single index file by fusing BM25 keyword matching, vector search, and graph traversal with reciprocal rank fusion, used once a wiki grows past about one or two hundred pages.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|A compiled wiki needs a lifecycle or it fills with plausible noise]] — "graduate the flat index to hybrid search when pages cross a few hundred"
- [[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]] — "forcing the addition of hybrid search and quietly becoming RAG"
- [[Source Notes/notes-on-llm-wiki-v2-what-breaks-at-scale|Notes on: LLM Wiki v2: What Breaks at Scale]] — "Hybrid search replaces a single index file."
- [[Source Notes/notes-on-retrieval-augmented-generation-wikipedia|Notes on: Retrieval-augmented generation (Wikipedia)]] — "Hybrid search mitigates vector-search misses."

## Relations

- improves on [[Entities/Concept/flat-index|Flat index]] — "graduate the flat index to hybrid search when pages cross a few hundred" ([[Evergreen Notes/a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|A compiled wiki needs a lifecycle or it fills with plausible noise]])
- depended on by [[Entities/Concept/rag|RAG]] — "forcing the addition of hybrid search and quietly becoming RAG" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
