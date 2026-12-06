---
title: "unsafe-F1"
---

unsafe-F1 is a score used in HaluBench binary safe/unsafe detection to compare systems on identifying unsafe outputs.

**Type:** Metric  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]] — "0.7389 unsafe-F1"
- [[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]] — "SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1"
- [[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]] — "with GPT-4o at 0.7389 unsafe-F1 against SURE-RAG's 0.3343"

## Relations

- measures [[Entities/Tool/gpt-4o|GPT-4o]] — "where GPT-4o reaches 0.7389 unsafe-F1 against the gate's 0.3343" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])
- measures [[Entities/Method/set-level-gates|Set-level gates]] — "Set-level gates built from construction metadata pass on controlled benchmarks that mirror the gate's unit, yet still reverse on natural hallucination detection such as HaluBench, where GPT-4o reaches 0.7389 unsafe-F1 against the gate's 0.3343" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])
- measures [[Entities/Method/sure-rag|SURE-RAG]] — "SURE-RAG 0.3343 vs GPT-4o 0.7389 unsafe-F1" ([[Source Notes/notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Notes on: SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]])
- measures [[Entities/Method/sure-rag|SURE-RAG]] — "with GPT-4o at 0.7389 unsafe-F1 against SURE-RAG's 0.3343" ([[Evergreen Notes/set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
