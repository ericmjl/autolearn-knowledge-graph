---
title: "SURE-RAG"
---

SURE-RAG is a method for retrieval-augmented generation that treats evidence sufficiency as a set-level property rather than a per-passage entailment score.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]] — "SURE-RAG treats evidence sufficiency in retrieval-augmented generation as a set-level property rather than a per-passage entailment score."

## Relations

- contrasts with [[Entities/Tool/gpt-4o|GPT-4o]] — "SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- evaluated on [[Entities/Dataset/halubench|HaluBench]] — "On HaluBench binary safe/unsafe detection the ranking reverses (SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- evaluated on [[Entities/Dataset/hotpotqa-rag-v3|HotpotQA-RAG v3]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 (raw 0.8951) on HotpotQA-RAG v3" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- improves on [[Entities/Method/deberta-mean-pooling|DeBERTa mean-pooling]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 (raw 0.8951) on HotpotQA-RAG v3, well above DeBERTa mean-pooling (0.6516)" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/macro-f1|macro-F1]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 (raw 0.8951)" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/risk-30|Risk@30]] — "At 30% coverage, SURE-RAG reaches Risk@30 of 0.1642" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/unsafe-f1|unsafe-F1]] — "SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
