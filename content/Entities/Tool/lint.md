---
title: "lint"
---

Lint is a wiki health-check workflow that flags contradictions, stale claims, orphan pages, missing concept pages, missing cross-references and data gaps, and can suggest new questions and sources.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]] — "lint flags contradictions and stale claims that vector search cannot see"
- [[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]] — "Lint periodically health-checks the wiki."
- [[Evergreen Notes/past-the-synthesis-horizon-wikis-need-corpus-stratification-not-a-bigger-index|Past the Synthesis Horizon, wikis need corpus stratification, not a bigger index]] — "Lint cannot catch it, because lint validates wiki-to-wiki consistency, never wiki-to-source fidelity."
- [[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]] — "In the LLM Wiki pattern, lint is a defined workflow"

## Relations

- contrasts with [[Entities/Method/vector-search|vector search]] — "lint flags contradictions and stale claims that vector search cannot see" ([[Evergreen Notes/compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]])
- part of [[Entities/Concept/llm-wiki|LLM Wiki]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG), the LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki that is compiled once and kept current. It defines three layers — immutable raw sources, an LLM-owned wiki of markdown pages, and a schema document that configures the LLM's behavior — plus three workflows: ingest, query, and lint." ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])
- part of [[Entities/Concept/llm-wiki|LLM Wiki]] — "In the LLM Wiki pattern, lint is a defined workflow" ([[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
