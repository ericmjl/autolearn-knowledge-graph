---
type: "source-note"
title: "Notes on: Karpathy's LLM Wiki Pattern: When Compiled Knowledge Beats RAG"
raw: "karpathy-s-llm-wiki-pattern-when-compiled-knowledge-beats-rag"
url: "https://particula.tech/blog/karpathy-llm-wiki-compiled-knowledge-vs-rag"
created_at: "2026-12-24T01:03:32Z"
updated_at: "2026-12-24T01:03:32Z"
---

# Notes on: Karpathy's LLM Wiki Pattern: When Compiled Knowledge Beats RAG

- Source: [[karpathy-s-llm-wiki-pattern-when-compiled-knowledge-beats-rag]]
- Link: <https://particula.tech/blog/karpathy-llm-wiki-compiled-knowledge-vs-rag>

## What it says

The source walks through the LLM Wiki pattern (Karpathy) as a compiled-knowledge architecture that replaces per-query RAG retrieval. A compiled wiki is structured raw/immutable sources, an interlinked wiki folder (concept, entity, and source-summary pages plus index.md and log.md), and a schema file that defines page structure and workflows. Updates are incremental and never recompile the wiki: a changed document is added as a new raw file and the affected pages are edited in place, with contradictions noted and the log and index updated on every ingest. Lint runs periodically after batches to catch contradictions, stale claims, and orphan pages, the wiki is versioned in git with a commit after each ingest, and the wiki is paired with a router that sends stable queries to the wiki and volatile ones to RAG.

## Claims drawn from this source

- **Raw sources are immutable; a changed document is added as a new version, never edited in place.** When a document changes, the source is ingested as its own file next to the original (e.g. pricing-2026-11.md next to pricing-2026-04.md); the LLM then revises the pages that cite the old version and notes where the new data contradicts the old claims.
- **Updates are incremental, one source at a time, touching only the pages the source affects.** A typical single source touches 10 to 15 pages: the LLM writes a source summary, reads index.md to find the concept and entity pages the source touches, and edits only those. Ingest cost is about 2-3 minutes and $0.15-0.30 per 10-page technical specification with Claude Opus.
- **Index and log are updated on every ingest.** Every ingest updates index.md (one line per page, link and one-line summary) and appends a parseable log entry with a consistent prefix such as ## [2026-11-11] ingest | Pricing addendum, so the next session knows what changed recently.
- **The update workflow belongs in the schema file.** CLAUDE.md or AGENTS.md defines which page types to create, how to mark a superseded claim, what the log entry looks like, and when to ask before editing, so every future update follows the same steps.
- **Lint runs after batches to catch what single-source ingests miss.** Periodically the LLM lints the wiki for contradictions between pages, stale claims that newer sources superseded, orphan pages with no inbound links, concepts mentioned but missing their own page, and missing cross-references.
- **The wiki is a git repository with a commit after each ingest.** The wiki is a folder of markdown, committed after each ingest so the pages a change touched are reviewable and a bad ingest is revertable with one command; useful query answers can be filed back as new pages.
- **Index-first works at moderate scale; beyond it, add local search.** The pattern works at about 100 sources and hundreds of pages, with the index fitting in a single context window; past that, add a local search tool over the wiki pages so the LLM can find affected pages without reading the whole index.
- **The hybrid pattern pairs the wiki with RAG for volatile data.** The wiki is used for stable, high-value core information and RAG for volatile or high-volume data, with a lightweight agent router deciding per-query whether the answer lives in the compiled wiki or needs RAG retrieval.
