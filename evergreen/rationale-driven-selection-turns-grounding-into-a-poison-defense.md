---
type: "evergreen"
title: "Rationale-driven selection turns grounding into a poison defense"
created_at: "2026-12-18T00:12:02Z"
updated_at: "2026-12-18T00:12:02Z"
inputs: ["notes-on-ranking-free-rag-replacing-re-ranking-with-selection-in-rag-for-sensitive-domains", "grounding-cannot-defend-against-poisoned-evidence-built-like-chains"]
provenance_urls: ["https://arxiv.org/html/2505.16014", "https://arxiv.org/html/2505.11548v1", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you detect Chain-of-Evidence structured poisoning that out-competes authentic documents without breaking the grounding signal?"]
---

# Rationale-driven selection turns grounding into a poison defense

Agent synthesis

Rationale-driven evidence selection turns the grounding channel into a defense rather than an attack surface. A DPO-tuned LLM generates query-aligned rationales, the Evidence Chunk Selection Engine pairs each rationale with the most similar chunk and applies statistical elbow detection to pick the cutoff, and a verifier re-checks the selected set against the same rationales. In [[notes-on-ranking-free-rag-replacing-re-ranking-with-selection-in-rag-for-sensitive-domains|the METEORA source]], instruction-violation flags account for 87% of detected adversarial content, factual violations contribute under 10%, and the verifier stays conservative (flags only above 90% confidence). The headline numbers: 13.41% higher recall, 21.05% higher precision without expansion, 80% fewer evidence chunks, 33.34% higher answer accuracy, and 4.4x improvement in adversarial robustness.

A single poisoned document built as a self-contained chain of evidence with authority signals out-competes authentic documents: 87.0% average attack success rate on HotpotQA, 81.5% on MS-MARCO, and 77.8% on NQ, according to [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|the grounding note]]. The synthesis is a detection change, not a defense upgrade. In [[notes-on-ranking-free-rag-replacing-re-ranking-with-selection-in-rag-for-sensitive-domains|the METEORA source]], one poisoned claim has to survive the rationale-consistency check: the verifier asks whether each chunk is consistent with its rationale, so a poisoned document that reads as a clean evidence chain now faces a structured contradiction test. The grounding channel stops being an attack surface to trust and becomes a channel to interrogate (see: [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|grounding cannot defend against poisoned evidence built like chains]]).

Keep the rationale the primary artifact, not the rank. A relevance score says nothing about whether a chunk is consistent with the reasoning that selected it; a poisoned chunk can look relevant and still fail the rationale check. Judge the chain of evidence, not just the document, and let the verifier's 90%-confidence gate decide what enters generation.

## Where it comes from

- [[notes-on-ranking-free-rag-replacing-re-ranking-with-selection-in-rag-for-sensitive-domains|Ranking Free RAG: Replacing Re-ranking with Selection in RAG for Sensitive Domains]]

## What this builds on

- [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]]
