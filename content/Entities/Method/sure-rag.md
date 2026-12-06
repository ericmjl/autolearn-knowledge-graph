---
title: "SURE-RAG"
---

SURE-RAG is a method for retrieval-augmented generation that treats evidence sufficiency as a set-level property, aggregating local claim-evidence support into a Supported/Refuted/Insufficient decision.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]] — "SURE-RAG treats evidence sufficiency in retrieval-augmented generation as a set-level property rather than a per-passage entailment score."
- [[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 on HotpotQA-RAG v3"

## Relations

- contrasts with [[Entities/Tool/gpt-4o|GPT-4o]] — "SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- evaluated on [[Entities/Dataset/halubench|HaluBench]] — "On HaluBench binary safe/unsafe detection the ranking reverses (SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- evaluated on [[Entities/Dataset/halubench|HaluBench]] — "On natural hallucination detection (HaluBench), the ranking reverses, with GPT-4o at 0.7389 unsafe-F1 against SURE-RAG's 0.3343" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])
- evaluated on [[Entities/Dataset/hotpotqa-rag-v3|HotpotQA-RAG v3]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 (raw 0.8951) on HotpotQA-RAG v3" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- evaluated on [[Entities/Dataset/hotpotqa-rag-v3|HotpotQA-RAG v3]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 on HotpotQA-RAG v3" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])
- improves on [[Entities/Method/deberta-mean-pooling|DeBERTa mean-pooling]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 (raw 0.8951) on HotpotQA-RAG v3, well above DeBERTa mean-pooling (0.6516)" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- improves on [[Entities/Tool/gpt-4o|GPT-4o]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 on HotpotQA-RAG v3, far above mean pooling (0.6516) and a GPT-4o judge (0.7284)" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])
- improves on [[Entities/Method/mean-pooling|mean pooling]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 on HotpotQA-RAG v3, far above mean pooling (0.6516)" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])
- measured by [[Entities/Metric/macro-f1|macro-F1]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 (raw 0.8951)" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/macro-f1|macro-F1]] — "Calibrated SURE-RAG reaches 0.9075 Macro-F1 on HotpotQA-RAG v3" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])
- measured by [[Entities/Metric/risk-30|Risk@30]] — "At 30% coverage, SURE-RAG reaches Risk@30 of 0.1642" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/unsafe-f1|unsafe-F1]] — "SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measured by [[Entities/Metric/unsafe-f1|unsafe-F1]] — "with GPT-4o at 0.7389 unsafe-F1 against SURE-RAG's 0.3343" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])
- contrasts with [[Entities/Tool/gpt-4o|GPT-4o]] — "with GPT-4o at 0.7389 unsafe-F1 against SURE-RAG's 0.3343" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
