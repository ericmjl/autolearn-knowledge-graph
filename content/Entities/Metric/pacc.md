---
title: "pAcc"
---

pAcc is the pairwise accuracy measure used to compare LLMs and context strategies; it can drop below Plain LLM when fixed context injects noise.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]] — "its pAcc sometimes drops below Plain LLM"
- [[Source Notes/notes-on-benchmarking-llms-and-llm-based-agents-in-practical-vulnerability-detection-for-code|Notes on: Benchmarking LLMs and LLM-based Agents in Practical Vulnerability Detection for Code Repositories]] — "ReAct agents win on pairwise accuracy (pAcc) across all prompting strategies"

## Relations

- measures [[Entities/Method/cot|CoT]] — "CoT instructions like 'Solve this problem step by step' and pairwise few-shot examples improve pAcc by 1.26% to 17.76% for LLM variants" ([[Source Notes/notes-on-benchmarking-llms-and-llm-based-agents-in-practical-vulnerability-detection-for-code|Notes on: Benchmarking LLMs and LLM-based Agents in Practical Vulnerability Detection for Code Repositories]])
- measures [[Entities/Method/dep-aug|Dep-Aug]] — "Dep-Aug's fixed Top-5 similarity-ranked context can inject noise, which is why its pAcc sometimes drops below Plain LLM." ([[Evergreen Notes/adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]])
- measures [[Entities/Method/react|ReAct]] — "ReAct agents win on pairwise accuracy (pAcc) across all prompting strategies" ([[Source Notes/notes-on-benchmarking-llms-and-llm-based-agents-in-practical-vulnerability-detection-for-code|Notes on: Benchmarking LLMs and LLM-based Agents in Practical Vulnerability Detection for Code Repositories]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
