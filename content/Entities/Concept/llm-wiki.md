---
title: "LLM Wiki"
---

LLM Wiki is a pattern for building personal knowledge bases in which an LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki compiled at ingest time and kept current.

**Type:** Concept  
**Also called:** LLM Wiki pattern  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|An LLM wiki stays current through typed drift checks and risk-scaled review]] — "An LLM wiki stays current through typed drift checks and risk-scaled review"
- [[Evergreen Notes/compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]] — "LLM Wiki wins for active accumulation over weeks or months"
- [[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]] — "LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision"
- [[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases"
- [[Source Notes/notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|Notes on: LLM Wiki vs RAG: When Does Each Approach Win? \| LearnAI]] — "The article compares LLM Wiki (synthesis compiled at ingest time into a persistent, interlinked wiki) with per-query RAG (retrieval at query time)."
- [[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]] — "In the LLM Wiki pattern, lint is a defined workflow"

## Relations

- contrasts with [[Entities/Concept/ingest-alone|ingest alone]] — "An LLM wiki stays current through typed drift checks and risk-scaled review, not through ingest alone." ([[Evergreen Notes/an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|An LLM wiki stays current through typed drift checks and risk-scaled review]])
- contrasts with [[Entities/Concept/rag|RAG]] — "LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- contrasts with [[Entities/Concept/rag|RAG]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG)" ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- contrasts with [[Entities/Concept/rag|RAG]] — "The article compares LLM Wiki (synthesis compiled at ingest time into a persistent, interlinked wiki) with per-query RAG (retrieval at query time)." ([[Source Notes/notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|Notes on: LLM Wiki vs RAG: When Does Each Approach Win? \| LearnAI]])
- improves on [[Entities/Concept/rag|RAG]] — "Karpathy estimates LLM Wiki works surprisingly well at moderate scale (~100 sources, ~hundreds of pages), while RAG on the same corpus struggles with cross-document synthesis around the 50-document mark." ([[Source Notes/notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|Notes on: LLM Wiki vs RAG: When Does Each Approach Win? \| LearnAI]])
- part of [[Entities/Concept/freeze-axis|freeze axis]] — "LLM Wiki and RAG are not competitors but two positions on one freeze axis" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- proposed by [[Entities/Person/andrej-karpathy|Andrej Karpathy]] — "the LLM Wiki pattern (Andrej Karpathy) defines lint as a workflow" ([[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]])
- has part [[Entities/Method/ingest|ingest]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG), the LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki that is compiled once and kept current. It defines three layers — immutable raw sources, an LLM-owned wiki of markdown pages, and a schema document that configures the LLM's behavior — plus three workflows: ingest, query, and lint." ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- has part [[Entities/Tool/lint|lint]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG), the LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki that is compiled once and kept current. It defines three layers — immutable raw sources, an LLM-owned wiki of markdown pages, and a schema document that configures the LLM's behavior — plus three workflows: ingest, query, and lint." ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- has part [[Entities/Tool/lint|lint]] — "In the LLM Wiki pattern, lint is a defined workflow" ([[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]])
- has part [[Entities/Method/query|query]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG), the LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki that is compiled once and kept current. It defines three layers — immutable raw sources, an LLM-owned wiki of markdown pages, and a schema document that configures the LLM's behavior — plus three workflows: ingest, query, and lint." ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- has part [[Entities/Concept/rag|RAG]] — "above 500 pages LLM Wiki is a layer on top of RAG, not a replacement" ([[Source Notes/notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|Notes on: LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]])
- has part [[Entities/Concept/schema|schema]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG), the LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki that is compiled once and kept current. It defines three layers — immutable raw sources, an LLM-owned wiki of markdown pages, and a schema document" ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
