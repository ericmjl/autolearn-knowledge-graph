---
title: "CORTEX"
---

CORTEX is a post-hoc, token-level hallucination detection method for retrieval-augmented generation (RAG) that compares internal representations of a separate open-weight LLM under paired inputs with and without retrieved references, encoding the reference-induced delta as token-level features.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]] — "CORTEX is a post-hoc, token-level hallucination detection method for retrieval-augmented generation (RAG)."
- [[Evergreen Notes/token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag|Token-level reference deltas localize misreads sentence-level judges only flag]] — "CORTEX feeds the same answer to a separate open-weight LLM with and without the retrieved references"

## Relations

- evaluated on [[Entities/Dataset/hallurag|HalluRAG]] — "On RAGTruth and HalluRAG with Llama-3.1-8B, Qwen3-8B and Mistral-7B, CORTEX achieves the best token-level AP and AUROC in every setting" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])
- evaluated on [[Entities/Dataset/ragtruth|RAGTruth]] — "On RAGTruth and HalluRAG with Llama-3.1-8B, Qwen3-8B and Mistral-7B, CORTEX achieves the best token-level AP and AUROC in every setting" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])
- improves on [[Entities/Method/stochastic-regeneration-checkers|stochastic-regeneration checkers]] — "CORTEX's token-level detection costs one pass per generation for the delta features, versus N+1 calls for stochastic-regeneration checkers" ([[Evergreen Notes/token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag|Token-level reference deltas localize misreads sentence-level judges only flag]])
- measured by [[Entities/Metric/ap|AP]] — "CORTEX achieves the best token-level AP and AUROC in every setting (e.g. Qwen token-level AP 0.5940 and AUROC 0.9372 on RAGTruth)" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])
- measured by [[Entities/Metric/auroc|AUROC]] — "CORTEX achieves the best token-level AP and AUROC in every setting (e.g. Qwen token-level AP 0.5940 and AUROC 0.9372 on RAGTruth)" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])
- has part [[Entities/Method/contextual-residual|contextual residual]] — "CORTEX adds a contextual residual c_i = delta-h_i - sum of attention-weighted delta-h_j over preceding tokens" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])
- has part [[Entities/Method/label-persistence-smoothing|label-persistence smoothing]] — "CORTEX applies label-persistence smoothing (p_stay = 0.993 at token level, 0.930 at answer level)" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
