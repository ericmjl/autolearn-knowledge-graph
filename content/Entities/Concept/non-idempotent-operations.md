---
title: "non-idempotent operations"
---

Non-idempotent operations mutate state cumulatively; they need an idempotency key or are genuinely unsafe to retry, and unsure tools are treated as non-idempotent until proven otherwise.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "Non-idempotent operations mutate state cumulatively and need an idempotency key, or they are genuinely unsafe to retry"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
