---
type: "evergreen"
title: "Provenance attestation blocks forged retrieval but cannot stop in-place insider edits"
created_at: "2026-11-30T17:02:12Z"
updated_at: "2026-11-30T17:02:12Z"
inputs: ["notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in", "grounding-cannot-defend-against-poisoned-evidence-built-like-chains"]
provenance_urls: ["https://arxiv.org/html/2604.00387v1", "https://arxiv.org/html/2505.11548v1", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Can provenance or chain-of-evidence structure itself be used as a defense against poisoned retrieval, or do we have to trust it?"]
links: [{"to": "grounding-cannot-defend-against-poisoned-evidence-built-like-chains", "rel": "extends", "why": "A adds a new failure condition to the same structural lesson: in-place insider edits bypass ingestion-time provenance checks, extending B's claim that grounding/provenance cannot defend the retrieved channel."}]
created: "2026-11-30T17:02:12Z"
date: "2026-11-30"
---
Agent synthesis

Provenance attestation hardens RAG against forged and invisible poison, but it cannot catch an insider who edits an existing document in place. RAGShield treats knowledge base poisoning as a software supply chain attack: C2PA-inspired cryptographic attestation at ingestion (SHA-256 normalized content hash, source identifier, trust tier, Ed25519 signature) blocks unsigned and forged documents before they enter the index, and normalization strips zero-width characters and hidden HTML/CSS before hashing, blocking documents whose hidden-content divergence exceeds 0.20. Trust-weighted retrieval then scales ranking by source trust and enforces minimum thresholds by query sensitivity (critical legal/medical queries require 0.8, financial 0.6, procedural 0.3), so the model never sees unverified material as equally trustworthy as attested material.

The honest failure sits elsewhere. Provenance proves a document was signed, not that the bytes it points to are still the right bytes: an insider replacing 20 existing corpus documents in place (single-number edits like 1788 to 1789, mean embedding similarity 0.9964) bypasses every ingestion-time check, and the attack reaches 17.5% attack success rate. Provenance also cannot adjudicate semantic inconsistency, so RAGShield layers a cross-source contradiction detector on newly ingested documents that flags divergence from authoritative sources, catching subtle numerical manipulations such as $15,000 to $15,500 that pass provenance entirely. Combined with the grounding note, the structural lesson is that the model cannot verify retrieved provenance itself (see: grounding reduces hallucination but cannot eliminate it): the defense must live in the pipeline, not in the context the model reads.

RAGShield reports 0.0% attack success rate across six adversary tiers, including an adaptive RAGShield-aware adversary, with 0.0% false positive rate on a 500-passage Natural Questions corpus, versus 8 to 13% without defense. Where signing infrastructure is weak, graduate the bootstrapping levels: TLS URL verification capped at 0.5, hash pinning at 0.6, cross-source verification at 0.8, and full C2PA-style attestation at 1.0. Hash-pin deployed documents, re-verify them against authoritative sources periodically, and require re-attestation on corpus modification: provenance blocks forged evidence, but only structural re-verification catches the edit that keeps the signature.

## Where it comes from

- [[notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]]

## What this builds on

- [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]]

## How it relates

- Extends [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]]: A adds a new failure condition to the same structural lesson: in-place insider edits bypass ingestion-time provenance checks, extending B's claim that grounding/provenance cannot defend the retrieved channel.

## Entities mentioned

- [[Entities/Concept/bootstrapping-levels|bootstrapping levels]] (Concept)
- [[Entities/Concept/in-place-insider-edits|in-place insider edits]] (Concept)
- [[Entities/Concept/provenance-attestation|Provenance attestation]] (Concept)
- [[Entities/Method/c2pa-inspired-cryptographic-attestation|C2PA-inspired cryptographic attestation]] (Method)
- [[Entities/Method/cross-source-contradiction-detector|cross-source contradiction detector]] (Method)
- [[Entities/Method/cross-source-verification|cross-source verification]] (Method)
- [[Entities/Method/hash-pinning|hash pinning]] (Method)
- [[Entities/Method/tls-url-verification|TLS URL verification]] (Method)
- [[Entities/Dataset/natural-questions|Natural Questions]] (Dataset)
- [[Entities/Metric/attack-success-rate|attack success rate]] (Metric)
- [[Entities/Metric/false-positive-rate|false positive rate]] (Metric)
- [[Entities/Paper/ragshield|RAGShield]] (Paper)
