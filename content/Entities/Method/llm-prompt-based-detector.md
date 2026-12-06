---
title: "LLM prompt-based detector"
---

An LLM prompt-based detector is a method that scores each sentence 0 to 1 for context-grounding by asking a separate LLM, and beats other methods on precision within one LLM call.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "An LLM prompt-based detector scores each sentence 0 to 1 for context-grounding and beats other methods on precision within one LLM call."
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "The LLM prompt-based detector scored 0.75 accuracy and 0.94 precision at one LLM call"

## Relations

- contrasts with [[Entities/Method/semantic-similarity|semantic similarity]] — "Unlike the semantic similarity detector, whose cost is proportional to the number of sentences in the context and response, the LLM prompt-based detector uses a single LLM call regardless of length" ([[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "The LLM prompt-based detector scored 0.75 accuracy and 0.94 precision at one LLM call" ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])
- measured by [[Entities/Metric/precision|precision]] — "An LLM prompt-based detector scores each sentence 0 to 1 for context-grounding and beats other methods on precision within one LLM call." ([[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]])
- measured by [[Entities/Metric/precision|precision]] — "The LLM prompt-based detector scored 0.75 accuracy and 0.94 precision at one LLM call" ([[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
