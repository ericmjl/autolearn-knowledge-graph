---
title: "Retrieval-augmented generation"
---

Retrieval-augmented generation is a technique where an LLM refers to a specified set of external documents before responding, supplementing static training data with domain-specific or updated content.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]] — "Retrieval-augmented generation works by having the LLM refer to a specified set of external documents before responding"
- [[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]] — ""Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" supplies"

## Relations

- depends on [[Entities/Method/neural-retriever|neural retriever]] — ""Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" supplies the external-memory side: large pre-trained models store factual knowledge but access it poorly, and pairing a parametric seq2seq model with a dense Wikipedia index accessed by a neural retriever yields more specific, diverse, and factual generation." ([[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]])
- improves on [[Entities/Concept/static-training-data|Static training data]] — "Retrieval-augmented generation works by having the LLM refer to a specified set of external documents before responding, supplementing static training data with domain-specific or updated content" ([[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
