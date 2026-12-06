---
title: "Output token count"
---

Output token count is a measure of tokens burned in a response, used as a canary independent of HTTP status to tell genuinely empty responses from ones that look empty but contain content.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Notes on: Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts]] — "Output token count is the canary independent of HTTP status."
- [[Evergreen Notes/zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|Zero-effect success hides behind HTTP 200, so token counts and content length trip it]] — "Log output token count as a metric on every response"

## Relations

- contrasts with [[Entities/Concept/http-status|HTTP status]] — "Output token count is the canary independent of HTTP status." ([[Source Notes/notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Notes on: Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts]])
- measures [[Entities/Concept/zero-effect-success|Zero-effect success]] — "Log output token count as a metric on every response, flag runs where tokens are spent but the stripped response is empty or suspiciously small, and page on zero-effect success rather than only on crashes." ([[Evergreen Notes/zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|Zero-effect success hides behind HTTP 200, so token counts and content length trip it]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
