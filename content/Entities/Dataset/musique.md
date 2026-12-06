---
title: "MuSiQue"
---

MuSiQue is a multi-hop question-answering dataset used to evaluate decomposition, retrieval, verification, and multi-agent reasoning.

**Type:** Dataset  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Evergreen Notes/a-passing-sufficiency-gate-can-be-an-edit-detector|A passing sufficiency gate can be an edit detector]] — "On MuSiQue, the trained readouts are edit-dominated"
- [[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]] — "With MuSiQue's gold decomposition, entailment on a later hop rises from 0.546, chance, to 0.840"
- [[Source Notes/notes-on-chaincheck-near-perfect-evidence-sufficiency-scores-can-conceal-sensitivity-to|Notes on: ChainCheck: Near-Perfect Evidence-Sufficiency Scores Can Conceal Sensitivity to Construction Artifacts Paired Conditional Contrasts that Expose an Evaluation Confound]] — "Trained readouts are edit-dominated on MuSiQue."
- [[Source Notes/notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|Notes on: Multi-Hop RAG: When Decomposing Questions Beats Retrieving Once · Groundy]] — "across MuSiQue, 2WikiMultiHopQA and HotpotQA"
- [[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD."
- [[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]] — "Across Qwen3-30B-A3B, DeepSeek-R1-Distill-Llama-70B, and Gemini 2.5 Flash/Pro on FRAMES and MuSiQue 4-hop, SAS is the best-performing system"
- [[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]] — "A pilot on the four-hop stratum of MuSiQue"

## Relations

- used to evaluate [[Entities/Method/deft-rag|DeFT-RAG]] — "According to the authors, DeFT-RAG achieves the best accuracy among thirteen baselines with both gpt-4o-mini and Qwen3.6 as the backbone across MuSiQue, 2WikiMultiHopQA and HotpotQA" ([[Source Notes/notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|Notes on: Multi-Hop RAG: When Decomposing Questions Beats Retrieving Once · Groundy]])
- used to evaluate [[Entities/Method/entailment-scoring|entailment scoring]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD." ([[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]])
- used to evaluate [[Entities/Tool/llama-3.1-8b-instant|llama-3.1-8b-instant]] — "Across 47 executions on the four-hop stratum of MuSiQue with llama-3.1-8b-instant" ([[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]])
- used to evaluate [[Entities/Tool/qwen3|Qwen3]] — "Under masking and substitution corruption at alpha=0.7 for Qwen3 on MuSiQue, Sequential MAS clearly beats SAS" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- used to evaluate [[Entities/Concept/sas|SAS]] — "Across Qwen3-30B-A3B, DeepSeek-R1-Distill-Llama-70B, and Gemini 2.5 Flash/Pro on FRAMES and MuSiQue 4-hop, SAS is the best-performing system" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- has part [[Entities/Dataset/four-hop-stratum|four-hop stratum]] — "A pilot on the four-hop stratum of MuSiQue" ([[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
