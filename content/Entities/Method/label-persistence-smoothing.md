---
title: "label-persistence smoothing"
---

Label-persistence smoothing is a technique that aligns raw token scores with span-shaped annotations by modeling neighboring labels as persisting and marginalizing over span-consistent labels via forward-backward.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]] — "CORTEX applies label-persistence smoothing (p_stay = 0.993 at token level, 0.930 at answer level)"
- [[Evergreen Notes/token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag|Token-level reference deltas localize misreads sentence-level judges only flag]] — "its label-persistence smoothing step aligns raw token scores with the span-shaped annotations humans actually write"

## Relations

- part of [[Entities/Method/cortex|CORTEX]] — "CORTEX applies label-persistence smoothing (p_stay = 0.993 at token level, 0.930 at answer level)" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
