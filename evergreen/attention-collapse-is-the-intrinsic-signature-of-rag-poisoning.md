---
type: "evergreen"
title: "Attention collapse is the intrinsic signature of RAG poisoning"
created_at: "2026-12-26T07:13:09Z"
updated_at: "2026-12-26T07:13:09Z"
inputs: ["notes-on-when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse", "activation-patterns-expose-rag-poisoning-that-retrieval-filters-miss"]
provenance_urls: ["https://arxiv.org/html/2608.06947", "https://arxiv.org/html/2411.18948v1", "https://aithinkerlab.com/rag-poisoning-attacks-risks-defenses/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does the activation-based RAG poisoning detector keep working when the attack strategy or model changes from the training mix?"]
---

# Attention collapse is the intrinsic signature of RAG poisoning

Agent synthesis

Attention collapse is the intrinsic signature of RAG poisoning, so an activation-based detector holds when the attack fails or the model changes, because the signal lives in the generator's attention path rather than in the attacker's text.

In [[notes-on-when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse|the D-SCAN source]], benign generations spread dispersed attention across the retrieved documents, while attacked generations concentrate attention on the poisoned document, dropping document-level attention entropy while raising its standard deviation. A blind-confidence finding seals the mechanism: poisoned samples show higher mean token probability and lower divergence across ten runs than clean samples, so perplexity- and consistency-based checks certify attacked output as normal. A linear classifier over token- and document-level attention features (entropy, variance, density, per-document density) detects attacks above 0.8 AUC even at a single sampling pass, on three multi-hop benchmarks.

The detector in [[activation-patterns-expose-rag-poisoning-that-retrieval-filters-miss|the activation-patterns note]] adds the cross-dataset result: trained on two datasets and tested on the third, it holds 98-98.8% TPR with FPRs below 8%, with the first few layers alone above 97% TPR. In [[notes-on-when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse|the D-SCAN source]], detection stays high even when the attack fails to change the final answer, and the signal does not grow with scale: Qwen2.5-7B outperforms its larger counterparts, because larger models trust retrieved context so strongly that the collapse separates less sharply.

Read the attention state, not the output text, when judging a poisoned response. Watch the first layers, where the collapse signal is strongest, and re-train the detector when the model changes.

## Where it comes from

- [[notes-on-when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse|When Context Bites: Detecting RAG Poisoning via Document-Level Attention Collapse]]

## What this builds on

- [[activation-patterns-expose-rag-poisoning-that-retrieval-filters-miss|Activation patterns expose RAG poisoning that retrieval filters miss]]
