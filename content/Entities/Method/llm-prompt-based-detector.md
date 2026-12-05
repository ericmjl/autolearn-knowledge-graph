---
title: "LLM prompt-based detector"
---

An LLM prompt-based detector is a method that scores each sentence 0 to 1 for context-grounding using a separate LLM, and beats other methods on precision within one LLM call.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "An LLM prompt-based detector scores each sentence 0 to 1 for context-grounding and beats other methods on precision within one LLM call."

## Relations

- contrasts with [[Entities/Method/semantic-similarity|semantic similarity]] — "Unlike the semantic similarity detector, whose cost is proportional to the number of sentences in the context and response, the LLM prompt-based detector uses a single LLM call regardless of length" ([[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]])
- measured by [[Entities/Metric/precision|precision]] — "An LLM prompt-based detector scores each sentence 0 to 1 for context-grounding and beats other methods on precision within one LLM call." ([[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
