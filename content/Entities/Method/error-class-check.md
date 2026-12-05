---
title: "error-class check"
---

An error-class check backs off on 429 and 503 responses but refuses to retry 400, 422, schema rejections, or auth failures.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "The article lays out a tool-level classification (idempotent versus non-idempotent), an error-class check that backs off on 429 and 503 but refuses to retry 400, 422, schema rejections, or auth failures"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
