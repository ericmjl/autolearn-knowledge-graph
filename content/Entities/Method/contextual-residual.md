---
title: "contextual residual"
---

A contextual residual is a correction term added in CORTEX, equal to delta-h_i minus the sum of attention-weighted delta-h_j over preceding tokens, used to reduce false positives for tokens indirectly grounded through context.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]] — "CORTEX adds a contextual residual c_i = delta-h_i - sum of attention-weighted delta-h_j over preceding tokens"

## Relations

- part of [[Entities/Method/cortex|CORTEX]] — "CORTEX adds a contextual residual c_i = delta-h_i - sum of attention-weighted delta-h_j over preceding tokens" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
