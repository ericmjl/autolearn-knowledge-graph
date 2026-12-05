---
title: "naive retry logic"
---

Naive retry logic is a try/except with a loop and a sleep copied from flaky-HTTP answers; it fails where agents mutate state and can turn one failed action into duplicate charges, duplicate emails or repeated webhook fires.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "Daniel Usvyat argues that naive retry logic, a try/except with a loop and a sleep copied from flaky-HTTP answers, fails exactly where agents mutate state."

## Relations

- contrasts with [[Entities/Concept/timeout|timeout]] — "A timeout tells you the response did not arrive, not that the work did not happen. Timeouts are ambiguous by nature. Naive retry logic collapses that ambiguity into 'it failed, try again', which is exactly the interpretation that causes duplicate side effects." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
