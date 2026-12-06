---
title: "hallucination"
---

Hallucination is a failure mode where a model produces unsupported content; grounding and retrieval can reduce it but cannot eliminate it.

**Type:** Concept  
**Also called:** hallucinations  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]] — "hallucination persists, but faithfulness turns vague trust in the documents into a per-claim number with a where-to-fix payload."
- [[Evergreen Notes/grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]] — "Grounding reduces hallucination but only holds up when hallucination is scored against an explicit failure taxonomy rather than trusted as a default."
- [[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]] — "Grounding reduces hallucination but cannot eliminate it or detect uncertainty."
- [[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]] — "reduces hallucination and error propagation"
- [[Source Notes/notes-on-deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context|Notes on: Deeper insights into retrieval augmented generation: The role of sufficient context]] — "RAG paradoxically reduces abstention and increases hallucination"
- [[Source Notes/notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|Notes on: LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality]] — "improving consistency and reducing hallucinations"
- [[Source Notes/notes-on-mastering-rag-8-failure-modes-to-evaluate-before-going-to-production-splunk|Notes on: Mastering RAG: 8 Failure Modes to Evaluate Before Going to Production \| Splunk]] — "Hallucination has six patterns to watch for."
- [[Source Notes/notes-on-retrieval-augmented-generation-wikipedia|Notes on: Retrieval-augmented generation (Wikipedia)]] — "RAG reduces hallucinations but does not eliminate them."
- [[Evergreen Notes/production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]] — "The grounding note scores hallucination per failure mode"
- [[Evergreen Notes/rag-grounds-generation-but-does-not-eliminate-factual-errors|RAG grounds generation but does not eliminate factual errors]] — "RAG reduces hallucinations"
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "RAG reduces hallucinations and retraining cost but cannot eliminate them"

## Relations

- measured by [[Entities/Metric/context-adherence|Context Adherence]] — "The new evidence replaces that binary with a 0-to-1 Context Adherence score for closed-domain hallucination" ([[Evergreen Notes/grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]])
- measured by [[Entities/Metric/context-adherence|Context Adherence]] — "Context Adherence measures closed-domain hallucination (0 to 1)" ([[Source Notes/notes-on-mastering-rag-8-failure-modes-to-evaluate-before-going-to-production-splunk|Notes on: Mastering RAG: 8 Failure Modes to Evaluate Before Going to Production \| Splunk]])
- improved on by [[Entities/Concept/rag|RAG]] — "RAG reduces hallucinations but does not eliminate them." ([[Source Notes/notes-on-retrieval-augmented-generation-wikipedia|Notes on: Retrieval-augmented generation (Wikipedia)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
