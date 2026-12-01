---
title: "Agent That Matters: An Attribution Framework for Multi-Agent LLMs"
type: "raw-source"
url: "https://iclr.cc/virtual/2026/10016292"
author: "iclr.cc (no individual author named)"
publication: "iclr.cc"
published: "2017-01-01"
archived: "2026-12-01T03:01:26Z"
created: "2026-12-01T03:01:26Z"
date: "2026-12-01"
---

> [!quote] Original source
> **Author(s):** iclr.cc (no individual author named)  
> **Title:** Agent That Matters: An Attribution Framework for Multi-Agent LLMs  
> **Published in:** iclr.cc  
> **Date:** 2017-01-01  
> **Original:** <https://iclr.cc/virtual/2026/10016292>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-agent-that-matters-an-attribution-framework-for-multi-agent-llms|Source note]]
Themes: [[Agent economics]], [[Evals and agent quality]]
Why it was archived: Contribution attribution when agents merge rather than hand off linearly

## Archived text

Agent That Matters: An Attribution Framework for Multi-Agent LLMs

Abstract

Quantifying individual agent contributions in LLM-based multi-agent systems (MAS) is critical for optimizing architectural efficiency and mitigating functional redundancy. We therefore introduce a game-theoretic attribution framework that formalizes MAS collaboration as a cooperative game, enabling the decomposition of system utility into principled contribution scores. Through the empirical evaluation of MetaGPT on the HumanEval and MBPP benchmarks, we identify the Product Manager as a dominant veto player, while the QA Engineer exhibits negligible or negative marginal impact. Our results show that in hierarchical MAS, Leave-One-Out (LOO) attribution serves as a reliable proxy for more complex axiomatic estimators like Shapley and Banzhaf values. Finally, we demonstrate that in-context ablation via introspective removal fails as a faithful substitute for exact removal and increases token usage by a significant amount. Ultimately, these findings demonstrate that framing MAS as a cooperative game is a promising direction for credit assignment, providing a rigorous foundation for diagnosing architectural bottlenecks and optimizing resource allocation in complex multi-agent workflows.
