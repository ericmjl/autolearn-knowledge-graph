---
type: "evergreen"
title: "Hybrid retrieval is the first-line defense against RAG poisoning"
created_at: "2026-12-02T18:02:21Z"
updated_at: "2026-12-02T18:02:21Z"
inputs: ["notes-on-semantic-chameleon-corpus-dependent-poisoning-attacks-and-defenses-in-rag-systems", "grounding-reduces-hallucination-but-cannot-eliminate-it"]
provenance_urls: ["https://arxiv.org/html/2603.18034v1", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What defenses exist against RAG poisoning, where retrieval returns factually correct but misleading sources?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "Note A builds on Note B's partial-mitigation claim by adding a concrete adversarial failure mode, a retrieval-layer fix, and a practical recipe."}]
created: "2026-12-02T18:02:21Z"
date: "2026-12-02"
---
Agent synthesis

Hybrid retrieval is the first-line architectural defense against RAG poisoning, and it works because it attacks the retrieval channel, not the model. The grounding note shows that RAG anchors responses in external documents and lowers hallucination, yet the model can still misread or ignore retrieved context, so grounding is a partial mitigation, not a guarantee. The new evidence adds a concrete failure mode and a concrete fix: poisoned documents are designed to be retrieved for specific malicious queries while staying dormant on benign ones, and pure vector retrieval cannot distinguish them. A hybrid BM25 + vector retriever re-ranks by exact term overlap, which the gradient-guided optimizer cannot control, cutting attack success from 38.0% to 0% across all 50 attacks.

The synthesis is that grounding's missing guarantee is a retrieval-layer guarantee. The grounding note says the model can still answer without recognizing missing information; the new evidence says the retrieved documents themselves can be adversarial while factually plausible, and the fix that removes this failure is a retrieval architecture change at the layer the adversary actually controls. Strong safety training narrows the gap (Claude Sonnet 4.6 shows only 6.7% safety violations) but never closes it (GPT-5.3 still succumbs to 47% of attacks), so retrieval-level defense must precede any model-level one.

The evidence is corpus-dependent: detection difficulty varies 13-62x between technical and general corpora, naive attacks optimized for one corpus fail completely on another, and joint sparse + dense optimization (20-44% success) shows hybrid retrieval is a raised bar, not a wall. The practical recipe: deploy hybrid retrieval with alpha <= 0.5, monitor query pattern differential for sensitive-vs-benign asymmetry, re-evaluate against your own corpus, and pair model-level safety checks with retrieval-level controls. (see: grounding reduces hallucination but cannot eliminate it)

## Where it comes from

- [[notes-on-semantic-chameleon-corpus-dependent-poisoning-attacks-and-defenses-in-rag-systems|Semantic Chameleon: Corpus-Dependent Poisoning Attacks and Defenses in RAG Systems]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: Note A builds on Note B's partial-mitigation claim by adding a concrete adversarial failure mode, a retrieval-layer fix, and a practical recipe.

## Entities mentioned

- [[Entities/Concept/rag-poisoning|RAG poisoning]] (Concept)
- [[Entities/Method/hybrid-bm25-+-vector-retriever|hybrid BM25 + vector retriever]] (Method)
- [[Entities/Method/hybrid-retrieval|hybrid retrieval]] (Method)
- [[Entities/Method/joint-sparse-+-dense-optimization|joint sparse + dense optimization]] (Method)
- [[Entities/Method/pure-vector-retrieval|pure vector retrieval]] (Method)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/gpt-5.3|GPT-5.3]] (Tool)
- [[Entities/Metric/attack-success|attack success]] (Metric)
- [[Entities/Metric/safety-violations|safety violations]] (Metric)
