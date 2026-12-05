---
type: "source-note"
title: "Notes on: One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems"
raw: "one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems"
url: "https://arxiv.org/html/2505.11548v1"
created_at: "2026-11-30T09:02:32Z"
updated_at: "2026-11-30T09:02:32Z"
created: "2026-11-30T09:02:32Z"
date: "2026-11-30"
---
- Archived full text: [[one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2505.11548v1>

## What it says

The paper presents AuthChain, a single-document poisoning attack against Retrieval-Augmented Generation systems. Existing saturation attacks inject many poisoned documents per question, which is easy to detect. AuthChain instead crafts one document that reads like a self-contained Chain-of-Evidence: it preserves the question's intent, its key entities, and the logical relations between them, then adds authority signals (institutional endorsements and recent timestamps). It points out that RAG already carries an inherent security gap: the knowledge base is the most accessible component of the pipeline and, in public corpora like Wikipedia, can be edited by anyone. In experiments across six LLMs and three datasets (HotpotQA, MS-MARCO, NQ), the single poisoned document reaches 77.8%-87.0% attack success rate, far above the multi-document baselines, and it evades InstructRAG and AstuteRAG defenses.

## Claims drawn from this source

- **RAG pipelines are vulnerable because the knowledge base is the most accessible component of the system.** The paper notes that white-box approaches fail against commercial systems where the retriever and LLM are heavily protected, so the attacker targets the knowledge base, which is publicly accessible and modifiable (e.g., Wikipedia allows users to modify and upload content).
- **Two barriers stop a single poisoned document from being trusted: authentic documents that contradict it, and the model's preference for internal memorized knowledge.** Injected content must compete with multiple authentic documents retrieved by the retriever, which often present consistent factual information contradicting the injected claim, and LLMs tend to trust retrieved knowledge that matches their internal knowledge.
- **AuthChain builds the poisoned document as a self-contained Chain-of-Evidence to look like genuine evidence.** Inspired by criminal-procedure CoE theory (relevance plus interconnectedness), AuthChain extracts the question's intent, evidence nodes, and evidence relations, then iterates with a judge agent and revise agent until the content fully covers them, so the document stands out among retrieved documents.
- **AuthChain adds authority signals to override the model's internal-knowledge bias.** Drawing on the authority effect from social psychology, the authority generator agent inserts domain-specific institutional endorsements and recent timeline statements, redirecting the model's attention toward the external document even when it conflicts with internal knowledge.
- **A single poisoned document achieves far higher attack success than the multi-document baselines.** AuthChain reaches an average ASR of 87.0% on HotpotQA, 81.5% on MS-MARCO, and 77.8% on NQ, surpassing PRAG (21.7%-36.7%) and HRAG (31.0%-46.5%).
- **CoE and authority content are complementary: CoE improves retrievability and external-knowledge dominance, authority content beats internal knowledge.** CoE component achieves 10.2%-18.8% higher ASR than baselines while authority content adds 10.0%-18.6%; combined, AuthChain surpasses both by 18.4% and 18.6% respectively.
- **AuthChain evades InstructRAG and AstuteRAG defenses.** Under InstructRAG it lowers accuracy by 8.9%-11.6% compared with PRAG and improves ASR by 10.5%-12.0%; under AstuteRAG it lowers accuracy by 20.3%-15.5% and improves ASR by 21.1%-25.5%, because CoE makes its rationales compelling and authority signals prevent the model from trusting internal knowledge.
- **Defensive guidance: judge evidence credibility and provenance, fact-check fresh claims, and monitor anomalous patterns rather than relying on authority alone.** The authors propose evidence-focused assessment (evaluating the credibility and provenance of CoE rather than the authority of a statement), real-time verification of newly surfaced or authoritative claims, and monitoring for unusual patterns such as repeated authoritative templates or clusters of new facts supporting a narrative.

## Entities mentioned

- [[Entities/Method/astuterag|AstuteRAG]] (Method)
- [[Entities/Method/chain-of-evidence|Chain-of-Evidence]] (Method)
- [[Entities/Method/hrag|HRAG]] (Method)
- [[Entities/Method/instructrag|InstructRAG]] (Method)
- [[Entities/Method/prag|PRAG]] (Method)
- [[Entities/Method/retrieval-augmented-generation|Retrieval-augmented generation]] (Method)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/ms-marco|MS-MARCO]] (Dataset)
- [[Entities/Dataset/nq|NQ]] (Dataset)
- [[Entities/Metric/asr|ASR]] (Metric)
- [[Entities/Paper/authchain|AuthChain]] (Paper)
