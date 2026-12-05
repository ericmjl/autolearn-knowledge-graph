---
title: "HotpotQA"
---

HotpotQA is a multi-hop question-answering dataset used to evaluate retrieval, verification, and reasoning systems.

**Type:** Dataset  
**Mentioned in:** 9 notes

## Notes that mention it

- [[Evergreen Notes/a-passing-sufficiency-gate-can-be-an-edit-detector|A passing sufficiency gate can be an edit detector]] — "In ChainCheck's crossed control on 2,214 HotpotQA pairs"
- [[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]] — "35.0 answer F1 / 28.1 EM on HotpotQA"
- [[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]] — "0.643 on HotpotQA"
- [[Evergreen Notes/grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]] — "one poisoned document achieves an average attack success rate of 87.0% on HotpotQA"
- [[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]] — "on HotpotQA and Fever"
- [[Source Notes/notes-on-agentv-rl-scaling-reward-modeling-with-agentic-verifier|Notes on: AgentV-RL: Scaling Reward Modeling with Agentic Verifier]] — "and HotpotQA (multi-hop QA, grounded by web retrieval), achieving superior performance on both."
- [[Source Notes/notes-on-chaincheck-near-perfect-evidence-sufficiency-scores-can-conceal-sensitivity-to|Notes on: ChainCheck: Near-Perfect Evidence-Sufficiency Scores Can Conceal Sensitivity to Construction Artifacts Paired Conditional Contrasts that Expose an Evaluation Confound]] — "on 2,214 HotpotQA pairs, a language-model scorer that never reads the chain reaches a nominal AUC of 0.997"
- [[Source Notes/notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|Notes on: One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems]] — "AuthChain reaches an average ASR of 87.0% on HotpotQA, 81.5% on MS-MARCO, and 77.8% on NQ, surpassing PRAG (21.7%-36.7%) and HRAG (31.0%-46.5%)."
- [[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD."

## Relations

- used to evaluate [[Entities/Tool/agentic-verifier-qwen3-4b|Agentic-Verifier-Qwen3-4B]] — "Agentic-Verifier-Qwen3-4B generalizes to LiveCodeBench (code, grounded by Python execution) and HotpotQA (multi-hop QA, grounded by web retrieval), achieving superior performance on both." ([[Source Notes/notes-on-agentv-rl-scaling-reward-modeling-with-agentic-verifier|Notes on: AgentV-RL: Scaling Reward Modeling with Agentic Verifier]])
- used to evaluate [[Entities/Paper/authchain|AuthChain]] — "The AuthChain source note shows what poisoning does to that channel: one poisoned document achieves an average attack success rate of 87.0% on HotpotQA" ([[Evergreen Notes/grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]])
- used to evaluate [[Entities/Paper/authchain|AuthChain]] — "AuthChain reaches an average ASR of 87.0% on HotpotQA, 81.5% on MS-MARCO, and 77.8% on NQ, surpassing PRAG (21.7%-36.7%) and HRAG (31.0%-46.5%)." ([[Source Notes/notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|Notes on: One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems]])
- used to evaluate [[Entities/Method/chaincheck|ChainCheck]] — "In ChainCheck's crossed control on 2,214 HotpotQA pairs" ([[Evergreen Notes/a-passing-sufficiency-gate-can-be-an-edit-detector|A passing sufficiency gate can be an edit detector]])
- used to evaluate [[Entities/Method/entailment-scoring|entailment scoring]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD." ([[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]])
- used to evaluate [[Entities/Method/per-chunk-verification|Per-chunk verification]] — "Per-chunk verification treats one chunk as a sufficient premise, but a multi-hop answer never has one: the paragraph carrying the answer is the one the question does not name, so entailment drops to 0.643 on HotpotQA" ([[Evergreen Notes/decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]])
- used to evaluate [[Entities/Paper/qd-for-rag|QD-for-RAG]] — "The QD-for-RAG paper shows that an LLM decomposing a multi-hop query into focused sub-queries, retrieving passages for each, and re-ranking the merged pool with an off-the-shelf cross-encoder reaches 87.2% Hits@10 and 0.635 MRR@10 on MultiHop-RAG and 35.0 answer F1 / 28.1 EM on HotpotQA, versus 31.3 F1 / 25.4 EM for naive RAG (+16.5% Hits@10 over the prior best)." ([[Evergreen Notes/decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]])
- used to evaluate [[Entities/Method/react|ReAct]] — "In "ReAct: Synergizing Reasoning and Acting in Language Models," this interleaving improves over strong baselines across question answering, fact verification, and interactive decision-making, produces more interpretable human-like trajectories, and on HotpotQA and Fever helps overcome hallucination and error propagation prevalent in chain-of-thought reasoning by interacting with a simple Wikipedia API." ([[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
