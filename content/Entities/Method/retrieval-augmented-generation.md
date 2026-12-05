---
title: "Retrieval-augmented generation"
---

Retrieval-augmented generation is a method where an LLM refers to a specified set of external documents before responding, supplementing static training data with domain-specific or updated content so the model sticks to facts.

**Type:** Method  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]] — "Retrieval-augmented generation works by having the LLM refer to a specified set of external documents before responding"
- [[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]] — ""Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" supplies"
- [[Source Notes/notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|Notes on: One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems]] — "The paper presents AuthChain, a single-document poisoning attack against Retrieval-Augmented Generation systems."
- [[Source Notes/notes-on-rag-wikipedia|Notes on: Rag - Wikipedia]] — "Retrieval-augmented generation, generative artificial intelligence with the addition of information retrieval capabilities."
- [[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]] — "Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems"

## Relations

- contrasts with [[Entities/Concept/recombination-activating-gene|recombination-activating gene]] — "Its agent-relevant content is exactly one entry: "Retrieval-augmented generation, generative artificial intelligence with the addition of information retrieval capabilities." The page also lists a distinct biology meaning, the recombination-activating gene and its RAG-1 and RAG-2 enzymes" ([[Source Notes/notes-on-rag-wikipedia|Notes on: Rag - Wikipedia]])
- depends on [[Entities/Method/neural-retriever|neural retriever]] — ""Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" supplies the external-memory side: large pre-trained models store factual knowledge but access it poorly, and pairing a parametric seq2seq model with a dense Wikipedia index accessed by a neural retriever yields more specific, diverse, and factual generation." ([[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]])
- improves on [[Entities/Concept/static-training-data|Static training data]] — "Retrieval-augmented generation works by having the LLM refer to a specified set of external documents before responding, supplementing static training data with domain-specific or updated content" ([[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
