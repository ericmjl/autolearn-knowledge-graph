---
title: "Compaction"
---

Compaction is a method agent systems use when they run low on tokens in their context window: it shrinks older messages (trimming, clearing, or summarizing them) while preserving recent context and tool-call integrity, keeping history inside the context window.

**Type:** Method  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]] — "Compaction (trigger 180K) held the peak at 169,164 with a ~2,783-token summary"
- [[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]] — "Compaction optimizes for task continuity"
- [[Evergreen Notes/compaction-summaries-recycle-instructions-into-trusted-state|Compaction summaries recycle instructions into trusted state]] — "The mechanism is that compaction is the process agent systems use when they run low on tokens in their context window."
- [[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]] — "the median compaction preserves only 0.8% of the window it replaces"
- [[Source Notes/notes-on-compaction|Notes on: Compaction]] — "**Compaction keeps history inside the context window.**"
- [[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]] — "Compaction distills user messages, assistant messages, tool calls, and tool results into a summary"

## Relations

- contrasts with [[Entities/Method/clearing|Clearing]] — "lossiness runs a spectrum from lossless (clearing, memory on what is saved) to lossy (compaction)" ([[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]])
- measured by [[Entities/Metric/peak|peak]] — "Compaction (trigger 180K) held the peak at 169,164 with a ~2,783-token summary" ([[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]])
- improved on by [[Entities/Concept/handoff-files|handoff files]] — "compaction alone could not support long tasks, so context resets with structured handoff files became essential" ([[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
