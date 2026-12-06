---
title: "Zero-effect success"
---

Zero-effect success is a failure mode where an agent run reports success while producing nothing usable, even though the call returns HTTP 200 and tokens are spent.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|Zero-effect success hides behind HTTP 200, so token counts and content length trip it]] — "Zero-effect success hides behind HTTP 200, so token counts and content length are the first tripwires."

## Relations

- measured by [[Entities/Metric/output-token-count|Output token count]] — "Log output token count as a metric on every response, flag runs where tokens are spent but the stripped response is empty or suspiciously small, and page on zero-effect success rather than only on crashes." ([[Evergreen Notes/zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|Zero-effect success hides behind HTTP 200, so token counts and content length trip it]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
