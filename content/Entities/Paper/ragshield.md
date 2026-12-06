---
title: "RAGShield"
---

RAGShield is a paper proposing provenance-verified defense-in-depth against knowledge base poisoning in government retrieval-augmented generation systems, using cryptographic attestation at ingestion and trust-weighted retrieval.

**Type:** Paper  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]] — "Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems"
- [[Evergreen Notes/provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]] — "RAGShield treats knowledge base poisoning as a software supply chain attack"

## Relations

- contrasts with [[Entities/Tool/ragdefender|RAGDefender]] — "RAGShield reaches 0.0% ASR (95% CI [0.0%, 1.9%]) and 0.0% false positive rate, versus 8-13% ASR without defense, 7.5-12.5% for RAGDefender" ([[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]])
- contrasts with [[Entities/Tool/robustrag|RobustRAG]] — "RAGShield reaches 0.0% ASR (95% CI [0.0%, 1.9%]) and 0.0% false positive rate, versus 8-13% ASR without defense, 7.5-12.5% for RAGDefender, and 0-0.5% for RobustRAG" ([[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]])
- evaluated on [[Entities/Dataset/natural-questions|Natural Questions]] — "On a 500-passage Natural Questions corpus with 63 attack documents and 200 queries, RAGShield reaches 0.0% ASR" ([[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]])
- evaluated on [[Entities/Dataset/natural-questions|Natural Questions]] — "RAGShield reports 0.0% attack success rate across six adversary tiers, including an adaptive RAGShield-aware adversary, with 0.0% false positive rate on a 500-passage Natural Questions corpus" ([[Evergreen Notes/provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]])
- measured by [[Entities/Metric/asr|ASR]] — "RAGShield reaches 0.0% ASR (95% CI [0.0%, 1.9%]) and 0.0% false positive rate" ([[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]])
- measured by [[Entities/Metric/attack-success-rate|attack success rate]] — "RAGShield reports 0.0% attack success rate across six adversary tiers" ([[Evergreen Notes/provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]])
- measured by [[Entities/Metric/false-positive-rate|false positive rate]] — "RAGShield reaches 0.0% ASR (95% CI [0.0%, 1.9%]) and 0.0% false positive rate" ([[Source Notes/notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Notes on: RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]])
- measured by [[Entities/Metric/false-positive-rate|false positive rate]] — "RAGShield reports 0.0% attack success rate across six adversary tiers, including an adaptive RAGShield-aware adversary, with 0.0% false positive rate on a 500-passage Natural Questions corpus" ([[Evergreen Notes/provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]])
- has part [[Entities/Method/c2pa-inspired-cryptographic-attestation|C2PA-inspired cryptographic attestation]] — "RAGShield treats knowledge base poisoning as a software supply chain attack: C2PA-inspired cryptographic attestation at ingestion" ([[Evergreen Notes/provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]])
- has part [[Entities/Method/cross-source-contradiction-detector|cross-source contradiction detector]] — "RAGShield layers a cross-source contradiction detector on newly ingested documents" ([[Evergreen Notes/provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
