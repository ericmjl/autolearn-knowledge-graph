---
type: "raw-source"
title: "Agent That Matters: An Attribution Framework for Multi-Agent LLMs"
url: "https://iclr.cc/virtual/2026/10016292"
url_aliases: []
url_sha256: "344de964df789391"
fetched_at: "2026-12-01T03:01:26Z"
fetch_status: "ok"
added: "2026-12-01T03:01:26Z"
---

# Agent That Matters: An Attribution Framework for Multi-Agent LLMs

- What this is: Web page from iclr.cc, dated 2017-01-01.
- Topics it supports: [[Agent economics]], [[Evals and agent quality]]
- Why you kept it: Contribution attribution when agents merge rather than hand off linearly
- Link: <https://iclr.cc/virtual/2026/10016292>

---

Agent That Matters: An Attribution Framework for Multi-Agent LLMs
Abstract
Quantifying individual agent contributions in LLM-based multi-agent systems (MAS) is critical for optimizing architectural efficiency and mitigating functional redundancy. We therefore introduce a game-theoretic attribution framework that formalizes MAS collaboration as a cooperative game, enabling the decomposition of system utility into principled contribution scores. Through the empirical evaluation of MetaGPT on the HumanEval and MBPP benchmarks, we identify the Product Manager as a dominant veto player, while the QA Engineer exhibits negligible or negative marginal impact. Our results show that in hierarchical MAS, Leave-One-Out (LOO) attribution serves as a reliable proxy for more complex axiomatic estimators like Shapley and Banzhaf values. Finally, we demonstrate that in-context ablation via introspective removal fails as a faithful substitute for exact removal and increases token usage by a significant amount. Ultimately, these findings demonstrate that framing MAS as a cooperative game is a promising direction for credit assignment, providing a rigorous foundation for diagnosing architectural bottlenecks and optimizing resource allocation in complex multi-agent workflows.
