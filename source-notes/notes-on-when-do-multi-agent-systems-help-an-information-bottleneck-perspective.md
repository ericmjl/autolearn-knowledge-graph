---
type: "source-note"
title: "Notes on: When Do Multi-Agent Systems Help? An Information Bottleneck Perspective"
raw: "when-do-multi-agent-systems-help-an-information-bottleneck-perspective"
url: "https://www.alphaxiv.org/abs/2607.16133"
created_at: "2026-12-18T19:02:40Z"
updated_at: "2026-12-18T19:02:40Z"
---

# Notes on: When Do Multi-Agent Systems Help? An Information Bottleneck Perspective

- Source: [[when-do-multi-agent-systems-help-an-information-bottleneck-perspective]]
- Link: <https://www.alphaxiv.org/abs/2607.16133>

## What it says

Wendi Yu and colleagues argue that LLM-powered multi-agent systems and single-agent systems differ in how much context each holds: a single-agent system keeps its full reasoning trace in one shared context, while a multi-agent system keeps isolated local contexts joined by bounded relay messages. Under infinite relay bandwidth the two can simulate each other, so the nontrivial advantage of multi-agent design comes only from bounded relays, where compression trades redundancy reduction against loss of task-relevant information. The authors formalize this as an information bottleneck controlled by an effective parameter beta that shifts with model capability, and validate the picture with 18 controlled experiments across five benchmarks and three model scales. MAS consistently helps when relays are near-sufficient, especially for weaker models; gains shrink or reverse when relays incur information loss, especially for stronger models that can already extract useful information from redundant context.

## Claims drawn from this source

- **SAS keeps the full trace in one shared context; MAS keeps isolated local contexts joined by bounded relay messages.** The key observation: a single-agent system accumulates its full reasoning trace in one shared context, while a multi-agent system uses isolated local contexts connected by bounded relay messages.
- **Under infinite relay bandwidth, any SAS can be simulated by a MAS.** With infinite relay bandwidth, any single-agent system can be simulated by a multi-agent system that transmits the full upstream context.
- **Bounded relays create an information bottleneck controlled by an effective parameter beta.** Compression introduces a trade-off between reducing redundant context and losing task-relevant information, formalized as an information bottleneck controlled by beta, which captures how the balance shifts with model capability.
- **MAS gains arise when context reduction outweighs relay information loss.** The authors show that MAS gains arise when context reduction outweighs relay information loss.
- **MAS helps most with near-sufficient relays and weaker models; gains shrink or reverse with information-losing relays and stronger models.** Across 18 controlled experiments on five benchmarks and three model scales, MAS consistently helps when relays are near-sufficient, especially for weaker models. MAS gains shrink or reverse when relays incur information loss, especially for stronger models that can already extract useful information from redundant context.
