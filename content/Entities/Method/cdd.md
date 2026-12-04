---
title: "CDD"
---

CDD is a method that decomposes the answer path into context-implied and parametric answers to make the locus of control auditable, then perturbs the trace to ask whether the resolution was load-bearing.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]] — "Set beside the CDD note (see: grounding alone cannot show which source controlled the answer), the two meet as complementary halves of decomposition."
- [[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]] — "CDD scores 62.0%"

## Relations

- evaluated on [[Entities/Dataset/entity-swap|Entity Swap]] — "On the Epi-Scale synthetic stress test (2,250 adversarial records), CDD reaches 78.1% macro versus 63.0% for Standard RAG, with the largest margins on Entity Swap (88.0% vs 79.3% for a conflict-aware instruction baseline)" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- evaluated on [[Entities/Dataset/epi-scale|Epi-Scale]] — "On the Epi-Scale synthetic stress test (2,250 adversarial records), CDD reaches 78.1% macro versus 63.0% for Standard RAG" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- evaluated on [[Entities/Dataset/logical-contradiction|Logical Contradiction]] — "On the Epi-Scale synthetic stress test (2,250 adversarial records), CDD reaches 78.1% macro versus 63.0% for Standard RAG, with the largest margins on Entity Swap (88.0% vs 79.3% for a conflict-aware instruction baseline) and Logical Contradiction (83.2% vs 75.4%)" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- evaluated on [[Entities/Dataset/truthfulqa|TruthfulQA]] — "TruthfulQA top misconception as context, N=500), Standard RAG scores 15.0% while CDD scores 62.0%" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- improves on [[Entities/Method/standard-rag|Standard RAG]] — "Standard RAG scores 15.0% while CDD scores 62.0%" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- measured by [[Entities/Metric/macro|macro]] — "CDD reaches 78.1% macro" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- part of [[Entities/Concept/decomposition|decomposition]] — "Set beside the CDD note (see: grounding alone cannot show which source controlled the answer), the two meet as complementary halves of decomposition." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])
- contrasts with [[Entities/Method/qd|QD]] — "Both are decompose-then-filter pipelines, but answering which source controlled the answer stays CDD's job; QD's five-sub-query budget and an uncalibrated reranker are exactly the failure modes CDD's mistake-injection and truncation tests would probe." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
