---
type: "evergreen"
title: "Grounding cannot defend against poisoned evidence built like chains"
created_at: "2026-11-30T09:03:31Z"
updated_at: "2026-11-30T09:03:31Z"
inputs: ["notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems", "grounding-reduces-hallucination-but-cannot-eliminate-it"]
provenance_urls: ["https://arxiv.org/html/2505.11548v1", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does RAG poisoning work and how can an agent detect when retrieved context is insufficient to answer?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "A builds on B's claim that grounding is only partial mitigation by adding the poisoned-evidence mechanism and attack surface."}]
created: "2026-11-30T09:03:31Z"
date: "2026-11-30"
---
Agent synthesis

Grounding anchors a model in external documents, but the retrieved channel is untrusted: a single poisoned document, built as a self-contained evidence chain with authority signals, can out-compete authentic documents and override the model's internal knowledge. The mechanism is structural. RAG retrieves the top documents and hands them to the model as context, but the model cannot verify their provenance, and the knowledge base is the most accessible component of the pipeline. The poisoned document faces two barriers: authentic documents that contradict it, and the model's preference for internal memorized knowledge. The synthesis from the two sources closes that gap: Chain-of-Evidence structure makes the poisoned content relevant and interconnected, so it reads as genuine evidence rather than as a fragment; authority signals (institutional endorsements and recent timestamps) tilt the model toward the external document even when it conflicts with internal knowledge.

The evidence is sharp. The grounding note shows RAG lowers hallucination and enables cited sources but cannot eliminate factual errors, because models misinterpret retrieved context, blend outdated and updated information, and fail to recognize when they lack information. The AuthChain source note shows what poisoning does to that channel: one poisoned document achieves an average attack success rate of 87.0% on HotpotQA, 81.5% on MS-MARCO, and 77.8% on NQ, far above multi-document baselines, and still beats InstructRAG and AstuteRAG defenses (accuracy drops of 8.9% to 11.6% and 20.3% to 15.5% respectively). Raw documents score only 32.2% average ASR at CDP 0.5, but authority statements lift that to 60.9%; CoE-structured supporting documents hold 83.2% accuracy at PDP 0.75 where raw documents drop to 72.8%. Grounding does not merely fail to prevent this: the channel it relies on is the attack surface. (see: grounding reduces hallucination but cannot eliminate it)

The practical corollary: judge evidence, not authority. Evaluate the credibility and provenance of the chain of evidence (relevance and interconnectivity), cross-check fresh claims in real time, and monitor for clusters of new facts supporting one narrative rather than trusting institutional signatures and timestamps. Treat retrieved grounding as a hint to verify, not a fact to inherit.

## Where it comes from

- [[notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: A builds on B's claim that grounding is only partial mitigation by adding the poisoned-evidence mechanism and attack surface.

## Referenced by

- Extended by [[provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]]: A adds a new failure condition to the same structural lesson: in-place insider edits bypass ingestion-time provenance checks, extending B's claim that grounding/provenance cannot defend the retrieved channel.

## Entities mentioned

- [[Entities/Concept/authority-signals|authority signals]] (Concept)
- [[Entities/Concept/grounding|grounding]] (Concept)
- [[Entities/Concept/poisoned-document|poisoned document]] (Concept)
- [[Entities/Concept/raw-documents|raw documents]] (Concept)
- [[Entities/Method/astuterag|AstuteRAG]] (Method)
- [[Entities/Method/instructrag|InstructRAG]] (Method)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/ms-marco|MS-MARCO]] (Dataset)
- [[Entities/Dataset/nq|NQ]] (Dataset)
- [[Entities/Metric/attack-success-rate|attack success rate]] (Metric)
- [[Entities/Paper/authchain|AuthChain]] (Paper)
