---
title: "Pinning"
---

Pinning is a technique that extracts governance constraints into an exempt buffer, re-injects them verbatim after every compaction step, and checks that the post-compaction context still entails them.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]] — "The measured fix is Constraint Pinning: the harness extracts governance constraints into an exempt buffer"

## Relations

- improves on [[Entities/Method/spotlighting-style-provenance-prompt|Spotlighting-style provenance prompt]] — "Pinning restores 0% violation across all seven models at about 47 pinned tokens (under 0.5% overhead), completes 99% of legitimate allowed actions at 1% over-refusal, and beats a Spotlighting-style provenance prompt (43%/45% violation)." ([[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]])
- measured by [[Entities/Metric/over-refusal|over-refusal]] — "Pinning restores 0% violation across all seven models at about 47 pinned tokens (under 0.5% overhead), completes 99% of legitimate allowed actions at 1% over-refusal, and beats a Spotlighting-style provenance prompt (43%/45% violation)." ([[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]])
- measured by [[Entities/Metric/violation|violation]] — "Pinning restores 0% violation across all seven models" ([[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
