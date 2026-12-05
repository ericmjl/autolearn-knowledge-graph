---
title: "Clearing"
---

Clearing is a context-management technique that drops stale re-fetchable tool results by replacing old tool_result blocks with placeholders while keeping the tool_use record.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]] — "Clearing drops stale re-fetchable tool results without inference cost"
- [[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]] — "Clearing surgically replaces old tool_result blocks with a placeholder while keeping the tool_use record"

## Relations

- measured by [[Entities/Metric/peak|peak]] — "Clearing (trigger 30K, keep 4) freed ~163K tokens per event across four events, holding the peak at 173,137" ([[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]])
- part of [[Entities/Concept/context-management|context management]] — "Clearing, compaction, and memory divide context management by failure mode" ([[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]])
- contrasts with [[Entities/Method/compaction|Compaction]] — "lossiness runs a spectrum from lossless (clearing, memory on what is saved) to lossy (compaction)" ([[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]])
- improved on by [[Entities/Method/memory|Memory]] — "memory is just-in-time retrieval in practice and solves cross-session persistence that clearing and compaction cannot" ([[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
