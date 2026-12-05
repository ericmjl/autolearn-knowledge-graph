---
title: "TieredCompaction"
---

TieredCompaction is an orchestrator that escalates cheap-to-expensive compaction strategies only as far as needed to fit the target.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-compaction|Notes on: Compaction]] — "with a TieredCompaction orchestrator that escalates only as far as needed to fit the target"

## Relations

- part of [[Entities/Tool/pydantic-ai-harness|Pydantic AI Harness]] — "Pydantic AI Harness packages mostly zero-LLM strategies (sliding-window trimming, clearing old tool results, deduplicating repeated file reads, clamping oversized message parts) plus LLM summarization, with a TieredCompaction orchestrator that escalates only as far as needed to fit the target." ([[Source Notes/notes-on-compaction|Notes on: Compaction]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
