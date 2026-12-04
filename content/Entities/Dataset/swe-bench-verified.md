---
title: "SWE-Bench Verified"
---

SWE-Bench Verified is a software-engineering benchmark used to measure agent resolve rates and pass rates.

**Type:** Dataset  
**Also called:** SWE-Bench  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "over 96 percent of SWE-Bench no-interaction cases show the reasoning never mentioning the solution at all."
- [[Evergreen Notes/capability-evals-climb-regression-suites-hold-the-line|Capability evals climb; regression suites hold the line]] — "citing SWE-Bench Verified rising from 30% to above 80%"
- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "SWE-Bench Verified from 75.6% to 78.0%"
- [[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]] — "On SWE-Bench Verified with a 32K budget"
- [[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]] — "reaches 60.2% resolve on SWE-Bench Verified at 32K"

## Relations

- used to evaluate [[Entities/Tool/4b-verifier|4B verifier]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2% and SWE-Bench Verified from 75.6% to 78.0%" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- used to evaluate [[Entities/Method/learned-policy|learned policy]] — "The learned policy, proactive triggers plus selective span compression, reaches 60.2% resolve on SWE-Bench Verified at 32K" ([[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]])
- used to evaluate [[Entities/Method/swe-mem|SWE-MeM]] — "On SWE-Bench Verified with a 32K budget, threshold-based compression doubles total token usage (about 203.9% of baseline) and reduces resolve rates, while SWE-MeM achieves the highest resolve rate with fewer total tokens than the uncompressed baseline." ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
