---
title: "Standard RAG"
---

Standard RAG is a retrieval method that decides how to retrieve at design time and uses a single context window; it is compared against CDD and agentic RAG and scores 15.0% under worst-case misconception injection.

**Type:** Method  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]] — "Standard RAG scores 15.0% while CDD scores 62.0%"
- [[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]] — "Standard RAG reaches 15.0%; CDD reaches 62.0% (±4.3%) under the same probe"
- [[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]] — "standard RAG, which decides how to retrieve at design time, fails on multi-hop questions"
- [[Evergreen Notes/sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]] — "Standard RAG cannot do this, because its one context window never gets a chance to re-check itself"

## Relations

- contrasts with [[Entities/Concept/agentic-rag|Agentic RAG]] — "standard RAG, which decides how to retrieve at design time, fails on multi-hop questions because a single vector search hands the model topically adjacent but factually useless chunks, while agentic RAG moves the retrieval decision to runtime" ([[Source Notes/notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Notes on: Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "Under worst-case misconception injection, Standard RAG reaches only 15.0% accuracy." ([[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]])
- measured by [[Entities/Metric/harmonic-mean|harmonic mean]] — "CDD scores 67.2% clean / 78.1% adversarial (72.23% harmonic mean) versus Standard RAG's 84.9% clean / 63.0% adversarial (72.33% harmonic mean)" ([[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]])
- improved on by [[Entities/Method/cdd|CDD]] — "Standard RAG scores 15.0% while CDD scores 62.0%" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
