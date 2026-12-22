---
type: "source-note"
title: "Notes on: RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation"
raw: "rag-safety-exploring-knowledge-poisoning-attacks-to-retrieval-augmented-generation"
url: "https://arxiv.org/abs/2507.08862"
created_at: "2026-12-22T08:03:01Z"
updated_at: "2026-12-22T08:03:01Z"
---

# Notes on: RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation

- Source: [[rag-safety-exploring-knowledge-poisoning-attacks-to-retrieval-augmented-generation]]
- Link: <https://arxiv.org/abs/2507.08862>

## What it says

The paper conducts a systematic investigation of data-poisoning attacks against KG-RAG (knowledge-graph-based RAG) systems. Prior work on RAG poisoning studied unstructured textual knowledge bases; this work fills the gap for KGs, which have unique vulnerabilities because their structure makes them editable and inference-chainable. Its attack strategy first identifies adversarial target answers, then inserts perturbation triples that complete misleading inference chains in the knowledge graph, raising the odds that KG-RAG methods retrieve and rely on the perturbations during generation. Experiments on two benchmarks and four recent KG-RAG methods show strong effectiveness in degrading performance even with minimal perturbations.

## Claims drawn from this source

- **KG-RAG systems have unique poisoning vulnerabilities.** Knowledge graphs present unique vulnerabilities due to their structured and editable nature, leaving KG-RAG security largely unexplored by earlier studies that focused exclusively on unstructured textual data sources.
- **The attack is practical and stealthy.** The authors propose a practical, stealthy attack setting that aligns with real-world implementation and enable real-world insertion of malicious information.
- **The attack works by perturbing inference chains.** The strategy first identifies adversarial target answers, then inserts perturbation triples to complete misleading inference chains in the knowledge graph, increasing the likelihood that KG-RAG methods retrieve and rely on these perturbations during generation.
- **Minimal perturbations degrade performance.** Extensive experiments on two benchmarks and four recent KG-RAG methods demonstrate strong effectiveness in degrading KG-RAG performance, even with minimal KG perturbations.
- **The attack probes internal stages and LLM robustness.** In-depth analyses understand the safety threats within the internal stages of KG-RAG systems and explore the robustness of LLMs against adversarial knowledge.
