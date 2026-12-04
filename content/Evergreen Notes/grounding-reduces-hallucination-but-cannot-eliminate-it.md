---
type: "evergreen"
title: "Grounding reduces hallucination but cannot eliminate it"
created_at: "2026-11-21T03:02:24Z"
updated_at: "2026-11-21T03:02:24Z"
inputs: ["notes-on-retrieval-augmented-generation-wikipedia", "notes-on-large-language-model-wikipedia"]
provenance_urls: ["https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
created: "2026-11-21T03:02:24Z"
date: "2026-11-21"
---
Agent synthesis

Grounding reduces hallucination but cannot eliminate it or detect uncertainty. Retrieval-augmented generation works by having the LLM refer to a specified set of external documents before responding, supplementing static training data with domain-specific or updated content and helping the model stick to facts. This is the mechanism behind the claim: the model is anchored to supplied sources rather than relying solely on pre-existing training knowledge.

The evidence comes from "Retrieval-augmented generation (Wikipedia)": RAG reduces hallucinations and the need for frequent retraining, and enables cited sources for verification, but it does not eliminate factual errors. Models can misinterpret retrieved context, merge outdated and updated information, and fail to recognize when they lack sufficient information to answer reliably; RAG poisoning can also mislead models into retrieving factually correct but misleading sources. "Large language model (Wikipedia)" adds that biased or inaccurate training data degrades output reliability, so the underlying model remains fallible even when grounded.

Together, the two sources show that grounding is a partial mitigation, not a guarantee: it lowers hallucination and retraining cost by anchoring responses in external documents, yet the model can still misread, blend, or ignore that context and answer without recognizing missing information. No single source captures both the benefit and the limit of grounding; the combination does.

## Where it comes from

- [[notes-on-retrieval-augmented-generation-wikipedia|Retrieval-augmented generation (Wikipedia)]]
- [[notes-on-large-language-model-wikipedia|Large language model (Wikipedia)]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]: Note A takes the grounding note’s partial-mitigation claim and adds a new mechanism/scope: claim-level faithfulness scoring against retrieved context.
- Extended by [[grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]]: Note A explicitly builds on Note B's known limit of grounding and adds a new diagnostic mechanism (decomposition plus trace perturbation) to determine which source controlled the answer.
- Extended by [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]]: A builds on B's claim that grounding is only partial mitigation by adding the poisoned-evidence mechanism and attack surface.
- Extended by [[grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]]: Note A builds on Note B’s partial-mitigation claim by adding concrete pre-model controls and fail-closed conditions.
- Extended by [[grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]]: Note A builds on Note B's partial-mitigation claim by adding a per-failure-mode scoring mechanism, evaluators, tests, and a regression dataset.
- Extended by [[hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]]: Note A builds on Note B's partial-mitigation claim by adding a concrete adversarial failure mode, a retrieval-layer fix, and a practical recipe.
- Extended by [[rag-poisoning-is-a-corpus-attack-not-a-model-failure|RAG poisoning is a corpus attack, not a model failure]]: A builds on B’s partial-mitigation limit and adds the poisoning-specific mechanism and data-pipeline defense.
- Extended by [[sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]]: Note A builds on Note B’s limit of grounding by adding a sentence-level detection layer and a recommendation for checking grounded answers.
- Extended by [[sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]]: Note A builds on Note B by adding a sufficiency-gate mechanism that detects the missing-information gap grounding leaves open.

## Entities mentioned

- [[Entities/Concept/factual-errors|Factual errors]] (Concept)
- [[Entities/Concept/grounding|grounding]] (Concept)
- [[Entities/Concept/hallucination|hallucination]] (Concept)
- [[Entities/Concept/rag-poisoning|RAG poisoning]] (Concept)
- [[Entities/Concept/static-training-data|Static training data]] (Concept)
- [[Entities/Concept/uncertainty|Uncertainty]] (Concept)
- [[Entities/Method/retrieval-augmented-generation|Retrieval-augmented generation]] (Method)
- [[Entities/Tool/llm|LLM]] (Tool)
