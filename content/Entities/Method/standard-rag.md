---
title: "Standard RAG"
---

Standard RAG is the baseline method compared with CDD in probes that elicit context-implied and parametric answers, isolate conflicts and test whether resolution traces change answers.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]] — "Standard RAG scores 15.0% while CDD scores 62.0%"
- [[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]] — "Standard RAG reaches 15.0%; CDD reaches 62.0% (±4.3%) under the same probe"

## Relations

- measured by [[Entities/Metric/accuracy|accuracy]] — "Under worst-case misconception injection, Standard RAG reaches only 15.0% accuracy." ([[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]])
- measured by [[Entities/Metric/harmonic-mean|harmonic mean]] — "CDD scores 67.2% clean / 78.1% adversarial (72.23% harmonic mean) versus Standard RAG's 84.9% clean / 63.0% adversarial (72.33% harmonic mean)" ([[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]])
- improved on by [[Entities/Method/cdd|CDD]] — "Standard RAG scores 15.0% while CDD scores 62.0%" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
