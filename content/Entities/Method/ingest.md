---
title: "ingest"
---

Ingest is the entry point or workflow that brings external sources into a system, funneling external text through one ingest() function or incrementally reading, extracting, and integrating sources into a persistent wiki.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Notes on: Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]] — "Web fetches, PDF reads, and MCP tool returns all pass through a single ingest() function"
- [[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]] — "plus three workflows: ingest, query, and lint"

## Relations

- part of [[Entities/Concept/llm-wiki|LLM Wiki]] — "The source describes an "LLM Wiki" pattern for building personal knowledge bases: rather than retrieving raw documents at query time (RAG), the LLM incrementally reads, extracts, and integrates sources into a persistent, interlinked markdown wiki that is compiled once and kept current. It defines three layers — immutable raw sources, an LLM-owned wiki of markdown pages, and a schema document that configures the LLM's behavior — plus three workflows: ingest, query, and lint." ([[Source Notes/notes-on-llm-wiki-pattern-andrej-karpathy|Notes on: LLM Wiki pattern (Andrej Karpathy)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
