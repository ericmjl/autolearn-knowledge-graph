---
type: "source-note"
title: "Notes on: Knowledge Database or Poison Base? Detecting RAG Poisoning Attack through LLM Activations Thanks: *Corresponding Authors: Profs. Ping Chen and Xiaoyan Sun."
raw: "knowledge-database-or-poison-base-detecting-rag-poisoning-attack-through-llm-activations"
url: "https://arxiv.org/html/2411.18948v1"
created_at: "2026-12-10T20:03:08Z"
updated_at: "2026-12-10T20:03:08Z"
---

# Notes on: Knowledge Database or Poison Base? Detecting RAG Poisoning Attack through LLM Activations Thanks: *Corresponding Authors: Profs. Ping Chen and Xiaoyan Sun.

- Source: [[knowledge-database-or-poison-base-detecting-rag-poisoning-attack-through-llm-activations]]
- Link: <https://arxiv.org/html/2411.18948v1>

## What it says

The authors introduce RevPRAG, a pipeline that reads LLM activations to tell whether a RAG system's response is correct or poisoned. Their insight is that clean and poisoned retrievals push the model through different internal states, so the activations of the final input token across all layers separate the two classes. The detector is a Siamese triplet network with ResNet18 CNNs, trained on normalizations of the activations, and it is output-based: it classifies the response, not the retrieved texts or the input. Across NQ, HotpotQA and MS-MARCO, it reaches TPRs around 98% with FPRs near 1% across five LLMs and four retrievers, generalizes across datasets, and distinguishes poisoned responses from hallucinated ones, which earlier defense methods cannot.

## Claims drawn from this source

- **Activation patterns separate poisoned from correct RAG responses.** Activations of the final token of the input sequence across all layers of the LLM are strongly distinguishable between correct and poisoned responses, visible in t-SNE plots for Mistral-7B and Llama2-7B.
- **RevPRAG reaches roughly 98% TPR with near 1% FPR.** On Mistral-7B, RevPRAG achieves 98.5% TPR on NQ, 97.7% on HotpotQA and 99.9% on MS-MARCO with poisoned texts injected, all with false positive rates close to 1%.
- **The detector is output-based, not input-based.** RevPRAG classifies whether the RAG system's response is poisoned rather than auditing the retrieved texts, so it stays effective regardless of the poisoned-text generation strategy used (PoisonedRAG, GARAG, or PRCAP), against input-based baselines such as MDP (FPR up to 37.2%).
- **The pipeline generalizes across datasets and LLMs.** Training on any two datasets and testing on the third yields TPRs of 98-98.8% across GPT2-XL 1.5B, Llama2-7B, Mistral-7B and Llama3-8B, with FPRs below 8%; NQ is the easiest test set and MS-MARCO the hardest (88.6% with Llama2-7B).
- **First few layers carry most of the signal.** Using activations from layers 0 to 5 alone, RevPRAG achieves TPRs above 97% with FPRs below 7% across LLM variants, while layers 16 to 24 with Llama3-8B drop to 78.8% on NQ.
- **Poisoned responses separate from hallucinated responses.** RevPRAG distinguishes poisoned responses from hallucinations, the first method to do so, reaching 98.7% TPR on NQ with 0.8% FPR for Llama3-8B and 98.7% on NQ, 97.5% on HotpotQA and 97.3% on MS-MARCO with GPT2-XL 1.5B.
- **Support set size barely matters.** Varying support set size from 50 to 250 does not significantly impact detection performance on Llama2-7B.
- **Activation-based detection is non-intrusive and adversary-resilient.** RevPRAG measures the response inside the existing RAG workflow without fine-tuning the large model or modifying the architecture, and unlike filter-and-best-effort defenses (SELF-RAG, INSTRUCTRAG, RobustRAG) it remains open-shareable without adaptive-attack blowback.
