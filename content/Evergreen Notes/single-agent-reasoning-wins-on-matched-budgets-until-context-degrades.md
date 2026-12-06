---
type: "evergreen"
title: "Single-agent reasoning wins on matched budgets until context degrades"
created_at: "2026-11-29T02:02:07Z"
updated_at: "2026-11-29T02:02:07Z"
inputs: ["notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal", "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays"]
provenance_urls: ["https://arxiv.org/html/2604.02460v1", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"]
refutation_status: "untested"
answers_questions: ["How do practitioners measure the single-agent baseline capability-saturation threshold in practice, and when should a team add coordination?"]
links: [{"to": "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays", "rel": "supports", "why": "Both notes independently converge on the same boundary: measure the single-agent baseline first and add coordination only under specific task/context conditions."}]
created: "2026-11-29T02:02:07Z"
date: "2026-11-29"
---
Agent synthesis

A single-agent system beats multi-agent coordination on matched thinking-token budgets, until effective context utilization degrades enough that structured decomposition becomes a filtering and verification advantage. The mechanism is information-theoretic: multi-agent systems pass messages through a channel, and the Data Processing Inequality says those messages carry strictly less information about the answer than the full context a single agent sees, so a message-passing decomposition cannot beat the ideal single pass. In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop, SAS matched or beat Sequential, Debate, Parallel-roles, Ensemble, and Subtask-parallel at every budget above 100 tokens while consuming far fewer thinking tokens, and the 1k-2k budget band was already close to the 5k-10k average. The crossover comes from context degradation: when tokens are masked or substituted at heavy levels (alpha=0.7), Sequential MAS becomes clearly better than SAS, because a structured multi-step pipeline filters and decomposes corrupted context better than a degraded single pass, while deletion and distractor-injection show only a weaker or non-existent advantage. Failure modes also differ by architecture: SAS anchors tightly to the question's lexical cues and sometimes drops the gold span in its final answer, while Sequential MAS over-explores and canvasses about twice as many entities, surfacing the gold more often but losing it at extraction. Read together with the task-decomposition rule, the boundary is not agent count or architecture sophistication but effective context utilization under matched compute: budget the single agent first and measure its baseline, then add coordination only when context is long, noisy, or corrupted, or when the task structure genuinely decomposes into independent sub-steps (see: budget-matched baselines and scaffold accounting separate coordination gains from sampling effects).

## Where it comes from

- [[notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]]

## What this builds on

- [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]

## How it relates

- Supports [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]: Both notes independently converge on the same boundary: measure the single-agent baseline first and add coordination only under specific task/context conditions.

## Entities mentioned

- [[Entities/Concept/context-degradation|context degradation]] (Concept)
- [[Entities/Concept/data-processing-inequality|Data Processing Inequality]] (Concept)
- [[Entities/Concept/effective-context-utilization|effective context utilization]] (Concept)
- [[Entities/Concept/sas|SAS]] (Concept)
- [[Entities/Concept/thinking-tokens|thinking tokens]] (Concept)
- [[Entities/Method/sequential|Sequential]] (Method)
- [[Entities/Tool/deepseek-r1-distill-llama|DeepSeek-R1-Distill-Llama]] (Tool)
- [[Entities/Tool/gemini-2.5|Gemini 2.5]] (Tool)
- [[Entities/Tool/qwen3|Qwen3]] (Tool)
- [[Entities/Dataset/frames|FRAMES]] (Dataset)
- [[Entities/Dataset/musique-4-hop|MuSiQue 4-hop]] (Dataset)
