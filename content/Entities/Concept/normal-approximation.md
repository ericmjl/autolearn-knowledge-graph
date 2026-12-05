---
title: "normal approximation"
---

The normal approximation is a statistical approximation that fails for small per-class counts or proportions near 0 or 1, producing intervals that can fall below zero or above one.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]] — "the normal approximation fails exactly when n is small"
- [[Source Notes/notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Notes on: Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]] — "Use Wilson intervals, not the normal approximation, on small per-class counts."

## Relations

- contrasts with [[Entities/Method/wilson-interval|Wilson interval]] — "the normal approximation fails exactly when n is small or the proportion near 0 or 1; a Wilson interval stays inside [0, 1]" ([[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]])
- contrasts with [[Entities/Method/wilson-interval|Wilson interval]] — "Use Wilson intervals, not the normal approximation, on small per-class counts." ([[Source Notes/notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Notes on: Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
