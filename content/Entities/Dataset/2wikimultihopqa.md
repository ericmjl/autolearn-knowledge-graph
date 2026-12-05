---
title: "2WikiMultiHopQA"
---

2WikiMultiHopQA is a multi-hop question-answering dataset used to test entailment scoring, verification and readout sensitivity.

**Type:** Dataset  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/a-passing-sufficiency-gate-can-be-an-edit-detector|A passing sufficiency gate can be an edit detector]] — "on 2WikiMultiHopQA, and on an independent HotpotQA set"
- [[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]] — "0.523 on 2WikiMultihopQA"
- [[Source Notes/notes-on-chaincheck-near-perfect-evidence-sufficiency-scores-can-conceal-sensitivity-to|Notes on: ChainCheck: Near-Perfect Evidence-Sufficiency Scores Can Conceal Sensitivity to Construction Artifacts Paired Conditional Contrasts that Expose an Evaluation Confound]] — "Edit dominance does not replicate on 2WikiMultiHopQA."
- [[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD."

## Relations

- used to evaluate [[Entities/Method/entailment-scoring|entailment scoring]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD." ([[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]])
- used to evaluate [[Entities/Method/per-chunk-verification|Per-chunk verification]] — "Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA, 0.523 on 2WikiMultihopQA" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
