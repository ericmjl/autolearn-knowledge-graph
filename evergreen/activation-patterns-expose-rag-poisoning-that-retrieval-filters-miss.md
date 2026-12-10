---
type: "evergreen"
title: "Activation patterns expose RAG poisoning that retrieval filters miss"
created_at: "2026-12-10T20:10:11Z"
updated_at: "2026-12-10T20:10:11Z"
inputs: ["notes-on-knowledge-database-or-poison-base-detecting-rag-poisoning-attack-through-llm-activations", "rag-poisoning-is-a-corpus-attack-not-a-model-failure"]
provenance_urls: ["https://arxiv.org/html/2411.18948v1", "https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How can RAG detect or avoid being misled by poisoned sources that retrieve factually correct but misleading documents?"]
---

# Activation patterns expose RAG poisoning that retrieval filters miss

Agent synthesis

RAG poisoning leaves a measurable signature in the activations of the LLM that generates the answer, so a detector can flag poisoned responses from inside the model without touching the retrieval layer.

The mechanism runs through the model's internals, not the retriever. Poisoned and clean retrievals push the same model through different internal states: the activations of the final token across all layers separate correct from poisoned answers, and the same pattern separates poisoned responses from hallucinations. RevPRAG reads that signal with a Siamese triplet network over normalized activations, trained on synthetic poisoned texts from three attack strategies. The signal is layer-local too: layers 0 to 5 alone reach more than 97% TPR with FPRs below 7%, while the deepest layers degrade.

According to [[notes-on-knowledge-database-or-poison-base-detecting-rag-poisoning-attack-through-llm-activations|the detection source]], the detector reaches roughly 98% TPR with FPRs near 1% across Natural Questions, HotpotQA and MS-MARCO, on five LLMs and four retrievers. Trained on any two datasets and tested on the third, it holds 98-98.8% TPR with FPRs below 8%; the gap is narrower on NQ and wider on MS-MARCO. Poisoned and hallucinated responses separate cleanly, 98.7% TPR on NQ with a 0.8% FPR for Llama3-8B, and the same pattern holds across the three text-generation attacks.

This extends [[rag-poisoning-is-a-corpus-attack-not-a-model-failure|the corpus-attack note]] along an axis it leaves open. In that note, the attack is grounded in the knowledge base and the defense lives at the ingestion boundary, with provenance and validation upstream. The activation detector reads the response, where the attack is already visible, and stays effective against any injection strategy without modifying the RAG workflow.

Keep the boundary defenses and add an activation-based detector on the response path, tuned on the first few layers and re-trained when the model changes.

## Where it comes from

- [[notes-on-knowledge-database-or-poison-base-detecting-rag-poisoning-attack-through-llm-activations|Knowledge Database or Poison Base? Detecting RAG Poisoning Attack through LLM Activations Thanks: *Corresponding Authors: Profs. Ping Chen and Xiaoyan Sun.]]

## What this builds on

- [[rag-poisoning-is-a-corpus-attack-not-a-model-failure|RAG poisoning is a corpus attack, not a model failure]]
