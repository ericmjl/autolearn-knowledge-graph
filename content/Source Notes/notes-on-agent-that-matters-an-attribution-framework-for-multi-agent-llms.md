---
type: "source-note"
title: "Notes on: Agent That Matters: An Attribution Framework for Multi-Agent LLMs"
raw: "agent-that-matters-an-attribution-framework-for-multi-agent-llms"
url: "https://iclr.cc/virtual/2026/10016292"
created_at: "2026-12-01T03:01:53Z"
updated_at: "2026-12-01T03:01:53Z"
created: "2026-12-01T03:01:53Z"
date: "2026-12-01"
---
- Archived full text: [[agent-that-matters-an-attribution-framework-for-multi-agent-llms|Full archived text, with credits]]
- Link: <https://iclr.cc/virtual/2026/10016292>

## What it says

The paper quantifies individual agent contributions in LLM-based multi-agent systems (MAS) by framing collaboration as a cooperative game, decomposing system utility into principled contribution scores. Evaluating MetaGPT on HumanEval and MBPP, it finds the Product Manager acts as a dominant veto player while the QA Engineer shows negligible or negative marginal impact. It shows leave-one-out (LOO) attribution is a reliable proxy for Shapley and Banzhaf values in hierarchical MAS, and demonstrates that in-context ablation via introspective removal fails as a faithful substitute for exact removal while increasing token usage.

## Claims drawn from this source

- **Quantifying individual agent contributions is critical for optimizing architectural efficiency and mitigating functional redundancy in MAS.** Quantifying individual agent contributions in LLM-based multi-agent systems (MAS) is critical for optimizing architectural efficiency and mitigating functional redundancy.
- **MAS collaboration is formalized as a cooperative game that decomposes system utility into principled contribution scores.** We therefore introduce a game-theoretic attribution framework that formalizes MAS collaboration as a cooperative game, enabling the decomposition of system utility into principled contribution scores.
- **In MetaGPT on HumanEval and MBPP, the Product Manager is a dominant veto player while the QA Engineer has negligible or negative marginal impact.** Through the empirical evaluation of MetaGPT on the HumanEval and MBPP benchmarks, we identify the Product Manager as a dominant veto player, while the QA Engineer exhibits negligible or negative marginal impact.
- **In hierarchical MAS, leave-one-out attribution is a reliable proxy for Shapley and Banzhaf values.** Our results show that in hierarchical MAS, Leave-One-Out (LOO) attribution serves as a reliable proxy for more complex axiomatic estimators like Shapley and Banzhaf values.
- **In-context ablation via introspective removal fails as a faithful substitute for exact removal and increases token usage.** Finally, we demonstrate that in-context ablation via introspective removal fails as a faithful substitute for exact removal and increases token usage by a significant amount.

## Entities mentioned

- [[Entities/Concept/cooperative-game|cooperative game]] (Concept)
- [[Entities/Concept/exact-removal|exact removal]] (Concept)
- [[Entities/Concept/product-manager|Product Manager]] (Concept)
- [[Entities/Concept/qa-engineer|QA Engineer]] (Concept)
- [[Entities/Method/banzhaf|Banzhaf]] (Method)
- [[Entities/Method/in-context-ablation|in-context ablation]] (Method)
- [[Entities/Method/loo|LOO]] (Method)
- [[Entities/Method/shapley|Shapley]] (Method)
- [[Entities/Tool/metagpt|MetaGPT]] (Tool)
- [[Entities/Dataset/humaneval|HumanEval]] (Dataset)
- [[Entities/Dataset/mbpp|MBPP]] (Dataset)
- [[Entities/Paper/agent-that-matters|Agent That Matters]] (Paper)
