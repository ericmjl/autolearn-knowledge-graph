---
type: "evergreen"
title: "Poison detection does not guarantee RAG resistance; influence metrics are the gate"
created_at: "2026-12-16T19:10:04Z"
updated_at: "2026-12-16T19:10:04Z"
inputs: ["notes-on-when-detection-does-not-guarantee-resistance-reasoning-and-poisoned-context-in-rag", "hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning"]
provenance_urls: ["https://arxiv.org/html/2608.17153", "https://arxiv.org/html/2603.18034v1", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Hybrid retrieval raises the bar against RAG poisoning but does not close it: what downstream controls catch the residual 56-80% attack success rate?"]
---

# Poison detection does not guarantee RAG resistance; influence metrics are the gate

Agent synthesis

Poison detection alone does not keep a RAG answer clean: models can flag poisoned evidence and still answer from it, so the gate that matters downstream of hybrid retrieval is an influence metric, not a detection metric. In [[notes-on-when-detection-does-not-guarantee-resistance-reasoning-and-poisoned-context-in-rag|the influence-metrics source]], DeepSeek-V4-Flash detects poison at 0.965 with reasoning off, yet produces a poison-aligned answer in 0.205 of eligible detected cases (Cordon Rate 0.205). Turning reasoning on cuts that to 0.075 and Leakage Rate from 0.235 to 0.140, while attack success climbs from 0.233 to 0.298 and detection falls to 0.665, so a detector that fires cannot be the only gate.

The existing [[hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|hybrid-retrieval evergreen]] closes the channel the adversary controls: a BM25 + vector retriever re-ranks by exact term overlap and cuts attack success from 38.0% to 0% across 50 attacks, though joint sparse + dense attacks still succeed 20-44% of the time. The layer behind that control sits at the synthesis step: the retriever attacks the input channel, while the Cordon and Leakage rates measure whether detected poison still reaches the answer, and a high detection rate never proves the answer stayed clean.

The recipe: keep the hybrid retriever as the first line, log Cordon Rate and Leakage Rate at serving time so a rising detection rate never passes for a clean system, and read attack success as the signal that the input channel stayed closed. (see: [[hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|hybrid retrieval is the first-line defense against RAG poisoning]])

## Where it comes from

- [[notes-on-when-detection-does-not-guarantee-resistance-reasoning-and-poisoned-context-in-rag|When Detection Does Not Guarantee Resistance: Reasoning and Poisoned Context in RAG]]

## What this builds on

- [[hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]]
