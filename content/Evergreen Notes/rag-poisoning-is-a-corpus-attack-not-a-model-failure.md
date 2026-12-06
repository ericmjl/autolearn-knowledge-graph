---
type: "evergreen"
title: "RAG poisoning is a corpus attack, not a model failure"
created_at: "2026-12-02T19:02:03Z"
updated_at: "2026-12-02T19:02:03Z"
inputs: ["notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses", "grounding-reduces-hallucination-but-cannot-eliminate-it"]
provenance_urls: ["https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does RAG poisoning differ from ordinary retrieval misinterpretation, and can a guardrail distinguish them?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "A builds on B’s partial-mitigation limit and adds the poisoning-specific mechanism and data-pipeline defense."}]
created: "2026-12-02T19:02:03Z"
date: "2026-12-02"
---
Agent synthesis

RAG poisoning is a corpus attack, not a model failure. The clean model is not the problem: an adversary plants semantically optimized documents in the knowledge base, the retriever ranks them by semantic similarity rather than trustworthiness, and the model dutifully presents the planted lie as grounded truth, often with a citation that makes it look more credible.

The mechanism separates poisoning from ordinary retrieval misinterpretation. A misread chunk misleads because the retriever matched weakly or stale; a poisoned chunk wins the match by design, denser in query-matching terms than the legitimate document it impersonates. Both look identical to the model, which is exactly why the grounding note's partial mitigation fails here: grounding lowers hallucination but cannot tell an authoritative chunk from a planted one, and a plausible lie with no instructions in it is invisible to guardrails that strip injected instructions. The defense lives in the data pipeline, not the model: source authentication, ingestion validation, provenance, and detection filters like RAGuard, plus the OWASP LLM04 and LLM08 categories, treat the retrieval layer as the attack surface.

The evidence in the source notes splits the same idea. The new source note shows one poisoned text per query can flip a targeted answer (CorruptRAG), that training poisoning (baked into weights) and prompt injection (hijacks instructions, not facts) are distinct categories, and that trigger-based and agent-memory poisoning extend the corruption across time. The grounding note shows the same partial-mitigation limit for benign retrieval. Together they imply that a confident, cited answer is only as trustworthy as the corpus that produced it, and the failure moves the moment the corpus changes hands.

Pin source authentication and ingestion validation at the boundary, treat a confident cited answer as unverifiable without provenance, and re-check the retrieval layer whenever the corpus or the source set changes. A re-check that trusts the grounding alone certifies the past.

## Where it comes from

- [[notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: A builds on B’s partial-mitigation limit and adds the poisoning-specific mechanism and data-pipeline defense.

## Entities mentioned

- [[Entities/Concept/data-pipeline|data pipeline]] (Concept)
- [[Entities/Concept/grounding|grounding]] (Concept)
- [[Entities/Concept/model-failure|model failure]] (Concept)
- [[Entities/Concept/ordinary-retrieval-misinterpretation|ordinary retrieval misinterpretation]] (Concept)
- [[Entities/Concept/rag-poisoning|RAG poisoning]] (Concept)
- [[Entities/Concept/training-poisoning|training poisoning]] (Concept)
- [[Entities/Method/detection-filters|detection filters]] (Method)
- [[Entities/Method/ingestion-validation|ingestion validation]] (Method)
- [[Entities/Method/prompt-injection|prompt-injection]] (Method)
- [[Entities/Method/source-authentication|source authentication]] (Method)
- [[Entities/Tool/raguard|RAGuard]] (Tool)
- [[Entities/Paper/corruptrag|CorruptRAG]] (Paper)
