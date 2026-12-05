---
title: "escalate"
---

Escalate is one of four responses to failure classes, used for irreversible actions or repeated failures past a threshold.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "escalate for irreversible actions or repeated failures past a threshold"

## Relations

- contrasts with [[Entities/Method/fail-loud|fail loud]] — "escalate for irreversible actions or repeated failures past a threshold; fail loud when none of the above will help, and emit the error rather than swallow it." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])
- contrasts with [[Entities/Concept/retry|Retry]] — "Retry for transient errors on safe-to-repeat operations; reprompt for bad model output on healthy infrastructure, with its own bounded budget separate from retries; escalate for irreversible actions or repeated failures past a threshold; fail loud when none of the above will help, and emit the error rather than swallow it." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
