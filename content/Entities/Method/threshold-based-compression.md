---
title: "threshold-based compression"
---

Threshold-based compression is a fixed-threshold memory-compression approach that, on SWE-Bench Verified with a 32K budget, doubles total token usage (about 203.9% of baseline) and reduces resolve rates.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]] — "threshold-based compression doubles total token usage"

## Relations

- measured by [[Entities/Metric/total-token-usage|total token usage]] — "threshold-based compression doubles total token usage (about 203.9% of baseline)" ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])
- improved on by [[Entities/Method/swe-mem|SWE-MeM]] — "Codex CLI's static threshold-based compaction pays cache invalidation, information loss, and cascading compaction as costs. SWE-MeM replaces the fixed threshold with a learned compression policy" ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
