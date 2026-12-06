---
title: "RAG poisoning"
---

RAG poisoning is an integrity attack on a retrieval corpus: adversarial documents rank above legitimate sources and mislead a model into attacker-chosen or misleading answers.

**Type:** Concept  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Evergreen Notes/dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]] — "hybrid retrieval is the first-line defense against RAG poisoning"
- [[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]] — "RAG poisoning can also mislead models into retrieving factually correct but misleading sources."
- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "Hybrid retrieval is the first-line architectural defense against RAG poisoning"
- [[Source Notes/notes-on-retrieval-augmented-generation-wikipedia|Notes on: Retrieval-augmented generation (Wikipedia)]] — "RAG poisoning can mislead models."
- [[Source Notes/notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|Notes on: What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]] — "RAG poisoning is an integrity attack on the retrieval corpus, not the model"
- [[Evergreen Notes/rag-grounds-generation-but-does-not-eliminate-factual-errors|RAG grounds generation but does not eliminate factual errors]] — "RAG poisoning can mislead models into retrieving factually correct but misleading sources"
- [[Evergreen Notes/rag-poisoning-is-a-corpus-attack-not-a-model-failure|RAG poisoning is a corpus attack, not a model failure]] — "RAG poisoning is a corpus attack, not a model failure."

## Relations

- contrasts with [[Entities/Concept/model-failure|model failure]] — "RAG poisoning is a corpus attack, not a model failure." ([[Evergreen Notes/rag-poisoning-is-a-corpus-attack-not-a-model-failure|RAG poisoning is a corpus attack, not a model failure]])
- contrasts with [[Entities/Method/prompt-injection|prompt-injection]] — "RAG poisoning is distinct from prompt injection and training poisoning." ([[Source Notes/notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|Notes on: What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]])
- contrasts with [[Entities/Concept/training-poisoning|training poisoning]] — "Training poisoning corrupts the model before ship; prompt injection hijacks instructions while RAG poisoning corrupts facts." ([[Source Notes/notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|Notes on: What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
