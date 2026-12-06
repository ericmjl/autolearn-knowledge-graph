---
title: "semantic similarity"
---

Semantic similarity is a fast, cheap hallucination detector that uses cosine similarity between embeddings of context and answer, with 1 minus the similarity as the hallucination score.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]] — "Semantic similarity uses cosine similarity between embeddings of context and answer (1 minus the similarity as the hallucination score)."
- [[Evergreen Notes/reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|Reference datasets on a cadence turn static evals into a production watch]] — "semantic similarity to baseline outputs for each anchor"

## Relations

- contrasts with [[Entities/Method/llm-prompt-based-detector|LLM prompt-based detector]] — "Unlike the semantic similarity detector, whose cost is proportional to the number of sentences in the context and response, the LLM prompt-based detector uses a single LLM call regardless of length" ([[Source Notes/notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Notes on: Detect hallucinations for RAG-based systems \| Amazon Web Services]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
