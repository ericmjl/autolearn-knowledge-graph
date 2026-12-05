---
title: "timeout"
---

A timeout is a signal that the response did not arrive; it does not mean the work did not happen, so timeouts are ambiguous by nature.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "A timeout tells you the response did not arrive, not that the work did not happen."

## Relations

- contrasts with [[Entities/Concept/naive-retry-logic|naive retry logic]] — "A timeout tells you the response did not arrive, not that the work did not happen. Timeouts are ambiguous by nature. Naive retry logic collapses that ambiguity into 'it failed, try again', which is exactly the interpretation that causes duplicate side effects." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
