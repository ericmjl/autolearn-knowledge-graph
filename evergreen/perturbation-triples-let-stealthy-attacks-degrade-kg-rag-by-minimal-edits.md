---
type: "evergreen"
title: "Perturbation triples let stealthy attacks degrade KG-RAG by minimal edits"
created_at: "2026-12-22T08:12:35Z"
updated_at: "2026-12-22T08:12:35Z"
inputs: ["notes-on-rag-safety-exploring-knowledge-poisoning-attacks-to-retrieval-augmented-generation", "rag-poisoning-is-a-corpus-attack-not-a-model-failure"]
provenance_urls: ["https://arxiv.org/abs/2507.08862", "https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When RAG poisoning misleads a model into retrieving correct-but-misleading sources, what signals detect the poisoning before generation?"]
---

# Perturbation triples let stealthy attacks degrade KG-RAG by minimal edits

Agent synthesis

Perturbation triples let stealthy attacks degrade KG-RAG by minimal edits. An adversary identifies the target answer the system should give, then writes a few typed triples into the knowledge graph that complete a misleading inference chain; the method retrieves and relies on that chain during generation. The attacker edits the graph, not the documents, so the corruption travels along the typed chain rather than through whole documents.

According to [[notes-on-rag-safety-exploring-knowledge-poisoning-attacks-to-retrieval-augmented-generation|the KG-RAG source]], the setting is practical and stealthy, aligned with real-world implementation. Across two benchmarks and four recent KG-RAG methods, minimal KG perturbations degrade the retrieval and generation output, and analyses of the internal stages map the safety threats and the robustness of LLMs against adversarial knowledge.

This splits the poisoning story along a structural axis. In [[rag-poisoning-is-a-corpus-attack-not-a-model-failure|the corpus-attack note]], unstructured documents carry the corruption: a planted text ranks by similarity, overrides the model's internal knowledge, and the defense lives in the ingestion boundary. The KG case shows a different attack surface: an editable graph turns single triples into a misleading chain, and document-level filters do not catch it. The injection point sits in the graph itself, so provenance at ingestion, triple validation, and chain-level re-checks belong before any KG-RAG answer is trusted.

Pin provenance and validation at the knowledge-base boundary, then re-check the inference chain before trusting the answer: a confident chained answer reflects the triples that produced it, not independent verification.

## Where it comes from

- [[notes-on-rag-safety-exploring-knowledge-poisoning-attacks-to-retrieval-augmented-generation|RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation]]

## What this builds on

- [[rag-poisoning-is-a-corpus-attack-not-a-model-failure|RAG poisoning is a corpus attack, not a model failure]]
