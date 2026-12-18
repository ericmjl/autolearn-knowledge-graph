---
type: "raw-source"
title: "When Do Multi-Agent Systems Help? An Information Bottleneck Perspective"
url: "https://www.alphaxiv.org/abs/2607.16133"
url_aliases: []
url_sha256: "813f95aa1ac665c8"
fetched_at: "2026-12-18T19:02:11Z"
fetch_status: "ok"
added: "2026-12-18T19:02:11Z"
---

# When Do Multi-Agent Systems Help? An Information Bottleneck Perspective

- What this is: Web page from Alphaxiv, by Wendi Yu; Lianhao Zhou; Xiangjue Dong; Sai Sudarshan Barath; Declan Staunton; Byung-Jun Yoon; Xiaoning Qian; James Caverlee; Shuiwang Ji, dated 2026-12-07.
- Topics it supports: [[Agent design patterns]], [[Context, memory and tools]]
- Why you kept it: How does the supervisor pattern's information bottleneck affect interdependent multi-agent tasks versus parallel independent ones?
- Link: <https://www.alphaxiv.org/abs/2607.16133>

---

Submitted 07 Dec 2026
When Do Multi-Agent Systems Help? An Information Bottleneck Perspective
Abstract
LLM powered multi-agent systems (MAS) have emerged as a promising paradigm for complex tasks. However, their advantages over single-agent systems (SAS) remain unclear, with performance varying inconsistently across settings. Here, we provide an information bottleneck perspective on elucidating the differences between MAS and SAS. Specifically, our key observation is that a SAS accumulates its full reasoning trace in one shared context, while a MAS uses isolated local contexts connected by bounded relay messages. We show that, under infinite relay bandwidth, any SAS can be simulated by a MAS that transmits the full upstream context. Thus, the nontrivial advantage of MAS arises under bounded relays, where compression introduces a fundamental trade-off: reducing redundant context can improve efficiency, but may also incur loss of task-relevant information. We formalize this trade-off as an information bottleneck controlled by an effective parameter \(\beta\), which captures how the balance shifts with model capability, and shows that MAS gains arise when context reduction outweighs relay information loss. We conduct 18 controlled experiments across five benchmarks and three model scales to validate our theoretical studies. We observe that MAS consistently helps when relays are near-sufficient, especially for weaker models. In contrast, MAS gains shrink or reverse when relays incur information loss, especially for stronger models that can already extract useful information from redundant context and thus gain little from compression. Our study shows that multi-agent design is fundamentally an information-bottleneck optimization problem. This perspective explains when bounded inter-agent communication helps or hurts.
AI Overview
No overview yet. Generate one to research the paper and explain its contribution.
Audio
Audio summary
Generate an ~8 minute deep dive into this paper's concept and methodology.
