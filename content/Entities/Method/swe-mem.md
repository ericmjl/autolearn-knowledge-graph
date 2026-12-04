---
title: "SWE-MeM"
---

SWE-MeM is a learned compression policy that trains agents to pick when and which span of a trajectory to compress, replacing fixed-threshold compaction.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]] — "SWE-MeM replaces the fixed threshold with a learned compression policy"
- [[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]] — "SWE-MeM trains agents to pick when and which span to compress"

## Relations

- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "On SWE-Bench Verified with a 32K budget, threshold-based compression doubles total token usage (about 203.9% of baseline) and reduces resolve rates, while SWE-MeM achieves the highest resolve rate with fewer total tokens than the uncompressed baseline." ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])
- improves on [[Entities/Tool/codex-cli|Codex CLI]] — "SWE-MeM trains agents to pick when and which span to compress, replacing the Codex CLI default of a 200,000-token threshold" ([[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]])
- improves on [[Entities/Method/threshold-based-compression|threshold-based compression]] — "Codex CLI's static threshold-based compaction pays cache invalidation, information loss, and cascading compaction as costs. SWE-MeM replaces the fixed threshold with a learned compression policy" ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])
- measured by [[Entities/Metric/resolve-rate|resolve rate]] — "while SWE-MeM achieves the highest resolve rate with fewer total tokens" ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
