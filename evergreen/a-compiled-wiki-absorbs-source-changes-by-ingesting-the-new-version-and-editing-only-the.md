---
type: "evergreen"
title: "A compiled wiki absorbs source changes by ingesting the new version and editing only the affected pages"
created_at: "2026-12-24T01:11:56Z"
updated_at: "2026-12-24T01:11:56Z"
inputs: ["notes-on-karpathy-s-llm-wiki-pattern-when-compiled-knowledge-beats-rag", "compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge"]
provenance_urls: ["https://particula.tech/blog/karpathy-llm-wiki-compiled-knowledge-vs-rag", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["How does a compiled wiki handle source updates: does it version, re-verify, or re-compile dependent pages when a source changes?"]
---

# A compiled wiki absorbs source changes by ingesting the new version and editing only the affected pages

Agent synthesis

A compiled wiki absorbs source changes one at a time: new versions enter as new raw files, never as in-place edits. When a document changes, the revised version is ingested as its own file next to the original (pricing-2026-11.md beside pricing-2026-04.md), and the LLM revises only the pages that cite it, noting where the new data contradicts old claims. One source at a time, roughly 10 to 15 pages edited per ingest; the index and log are refreshed on every ingest, log entries carry a parseable prefix such as "## [2026-11-11] ingest | Pricing addendum", and every ingest is committed to git so a bad ingest reverts with one command. Lint runs after batches to flag contradictions, stale claims, and orphaned pages; the wiki stays a reviewable history, not a remembered task (see: [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|compiled wiki trades per-query retrieval for persistent knowledge]]).

The pattern holds at roughly 100 sources and hundreds of pages, with the index in a single context window and ingest cheap (2 to 3 minutes and about $0.15 to $0.30 per 10-page specification with Claude Opus). Past that boundary, add a local search tool over the wiki pages, and keep a router that sends stable queries to the wiki and volatile ones to RAG. The compounding-artifact framing from [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|the compiled-wiki note]] supplies the why: staleness has to be prevented at write time, not patched at query time, and the mechanics from [[notes-on-karpathy-s-llm-wiki-pattern-when-compiled-knowledge-beats-rag|the Karpathy source]] supply the how: immutable raw versions, per-ingest log and git commits, lint after batches, and a scale boundary that decides when to add the search layer and the router.

Treat raw sources as immutable and the wiki as a git repository: ingest one source, write the log entry, commit, and re-run lint after the batch. When a source changes, add the new file, revise the affected pages, and let the next ingest pick up the diff. Do not re-ingest or recompile the whole wiki; the incremental pass is what keeps the pattern cheap and the provenance traceable.

## Where it comes from

- [[notes-on-karpathy-s-llm-wiki-pattern-when-compiled-knowledge-beats-rag|Karpathy's LLM Wiki Pattern: When Compiled Knowledge Beats RAG]]

## What this builds on

- [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]]
