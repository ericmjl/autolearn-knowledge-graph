---
type: "source-note"
title: "Notes on: PassiveQA: A Three-Action Framework for Epistemically Calibrated Question Answering via Supervised Finetuning"
raw: "passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via"
url: "https://arxiv.org/html/2604.04565v1"
created_at: "2026-12-30T00:01:26Z"
updated_at: "2026-12-30T00:01:26Z"
---

# Notes on: PassiveQA: A Three-Action Framework for Epistemically Calibrated Question Answering via Supervised Finetuning

- Source: [[passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via]]
- Link: <https://arxiv.org/html/2604.04565v1>

## What it says

PassiveQA frames the question-answering decision as three-action routing (Answer, Ask, Abstain) over an explicit information state, instead of letting every query fall through to a fluent answer. The paper argues that standard and enhanced RAG systems plateau at 34-38% decision accuracy with below 14% Abstain recall because the default to answer generation is encoded in pretraining, and that only training-time alignment (LoRA finetuning on a decision-weighted knowledge graph) breaks the ceiling.

## Claims drawn from this source

- **Enhanced RAG does not fix epistemic failure.** An enhanced pipeline with semantic chunking, hybrid retrieval, cross-encoder reranking, and self-reflection achieved a 51.7% hallucination rate, higher than the 42.7% baseline it was meant to improve.
- **Inference-time routing plateaus.** Across three progressively stronger RAG architectures, decision accuracy plateaus at 34-38% and Abstain recall stays below 14%, with the model defaulting to Answer regardless of the information state.
- **Ask and Abstain are distinct actions.** A missing variable recoverable through dialogue triggers Ask; missing information that no user clarification will help triggers Abstain. The two are indistinguishable to a confidence-score threshold, which collapses them.
- **Finetuning breaks the ceiling.** A LoRA-adapted Mistral-7B-Instruct planner finetuned on a decision-weighted knowledge graph reached 55.6% macro F1, a 20.3 pp gain over the best inference-time architecture (v3: 35.3%) and 28.9 pp over the standard baseline (26.7%).
- **Abstain recall rises under training.** Abstain recall rises from 13.3% to 58.1% with 100% structured output compliance across 5,218 test samples, and the hallucination rate falls from 42.7% to 33.8%.
- **Training data is balanced toward passive actions.** The raw merged set is 65.1% Answer skewed, so the final training distribution was shifted to Answer 49.9% / Ask 28.9% / Abstain 21.2%, with dialogue-level splits to prevent contamination.
- **The claim is narrow by design.** Results hold under a compute-constrained regime (2 epochs over 9,000 samples, 26% of the available 34K finetuning set), so the numbers establish a conservative lower bound, and the Ask deficit (32.6% F1) is partly explained by token-budget truncation.
