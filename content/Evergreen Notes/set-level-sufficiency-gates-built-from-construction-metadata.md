---
type: "evergreen"
title: "Set-level sufficiency gates, built from construction metadata"
created_at: "2026-11-29T15:02:03Z"
updated_at: "2026-11-29T15:02:03Z"
inputs: ["notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval", "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval"]
provenance_urls: ["https://arxiv.org/html/2605.03534v1", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you build a multi-hop union-level sufficiency gold set that avoids atomic-question benchmark traps?"]
links: [{"to": "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval", "rel": "extends", "why": "Note A builds directly on Note B’s union-level argument and adds the construction-metadata mechanism, auditable aggregation, and stronger evidence."}]
created: "2026-11-29T15:02:03Z"
date: "2026-11-29"
---
Agent synthesis

Passage-level relevance gates certify a single passage against a single question, and in multi-hop retrieval that is precisely the wrong unit of inference: the answer sits in the union of evidence, so each passage can score relevant while the union misses a hop. Set-level sufficiency verification fixes this by treating the retrieved set as the verifiable object. A shared pair-level claim-evidence verifier scores every (claim, passage) pair as support, refute, or neutral; an auditable aggregator then folds those local distributions into coverage, relation strength, disagreement, conflict, and retrieval uncertainty, and only a Supported verdict unlocks the answer.

The evidence is strong but conditional. Calibrated SURE-RAG reaches 0.9075 Macro-F1 on HotpotQA-RAG v3, far above mean pooling (0.6516) and a GPT-4o judge (0.7284), while matching a strong concat cross-encoder with full auditability. At 30% coverage the unsafe-answer risk drops from 0.2588 to 0.1642, a 37% relative reduction. The benchmark survives artifact checks: the strongest shortcut baseline reaches only 0.6816 artifact ratio, no-oracle variants stay above pooling (0.8370 without construction-derived retrieval scores), counterfactual swaps succeed 0.9679 to 1.0, and calibration improves binary ECE from 0.0304 to 0.0198. This is exactly the trap atomic-question benchmarks fall into: HotpotQA-RAG v3 derives pair labels from construction metadata, removes one hop per variant, and keeps question groups disjoint across splits, so a false pass means the union is genuinely incomplete, not that the evaluator is confused by a composite evidence set.

The synthesis with the passage-level gates literature: relevance still answers a real question, but it certifies the wrong thing in multi-hop settings; sufficiency gates at the union level answer the question that determines whether answering is safe. The boundary is hard. On natural hallucination detection (HaluBench), the ranking reverses, with GPT-4o at 0.7389 unsafe-F1 against SURE-RAG's 0.3343, so controlled sufficiency verification is not a general hallucination detector. Gate on whether the full set supports the conclusion, build the gold set from construction metadata rather than answer-level labels, and validate against no-oracle checks before trusting the gate in production (see: passage-level sufficiency gates under-detect in multi-hop retrieval).

## Where it comes from

- [[notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]]

## What this builds on

- [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]

## How it relates

- Extends [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]: Note A builds directly on Note B’s union-level argument and adds the construction-metadata mechanism, auditable aggregation, and stronger evidence.

## Referenced by

- Extended by [[decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]]: A builds on B's set-level sufficiency gates and adds a hop-level decomposition/verification mechanism for natural text.

## Entities mentioned

- [[Entities/Concept/construction-metadata|construction metadata]] (Concept)
- [[Entities/Concept/passage-level-relevance-gates|Passage-level relevance gates]] (Concept)
- [[Entities/Concept/set-level-sufficiency-gates|Set-level sufficiency gates]] (Concept)
- [[Entities/Method/concat-cross-encoder|concat cross-encoder]] (Method)
- [[Entities/Method/mean-pooling|mean pooling]] (Method)
- [[Entities/Method/sure-rag|SURE-RAG]] (Method)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Dataset/halubench|HaluBench]] (Dataset)
- [[Entities/Dataset/hotpotqa-rag-v3|HotpotQA-RAG v3]] (Dataset)
- [[Entities/Metric/binary-ece|binary ECE]] (Metric)
- [[Entities/Metric/macro-f1|macro-F1]] (Metric)
- [[Entities/Metric/unsafe-f1|unsafe-F1]] (Metric)
