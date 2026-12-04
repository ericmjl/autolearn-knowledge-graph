---
title: "Codex CLI"
---

Codex CLI is a command-line tool that compacts context with a static threshold; its default 200,000-token threshold summarizes the whole context in one pass.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]] — "Codex CLI's static threshold-based compaction pays cache invalidation"
- [[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]] — "replacing the Codex CLI default of a 200,000-token threshold"

## Relations

- improved on by [[Entities/Method/swe-mem|SWE-MeM]] — "SWE-MeM trains agents to pick when and which span to compress, replacing the Codex CLI default of a 200,000-token threshold" ([[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
