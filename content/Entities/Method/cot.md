---
title: "CoT"
---

CoT is a chain-of-thought reasoning method that gives LLMs a step-by-step reasoning scaffold and can improve pairwise accuracy.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]] — "CoT gives the reasoning scaffold, ToT adds multi-path exploration"
- [[Source Notes/notes-on-benchmarking-llms-and-llm-based-agents-in-practical-vulnerability-detection-for-code|Notes on: Benchmarking LLMs and LLM-based Agents in Practical Vulnerability Detection for Code Repositories]] — "CoT instructions like 'Solve this problem step by step'"
- [[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]] — "instead of the single-pass reasoning of CoT or ToT"

## Relations

- evaluated on [[Entities/Dataset/game-of-24|Game of 24]] — "Game of 24 rises from 4.38% (CoT) and 74.00% (ToT b=5) to 96.84% with 8 activated subtrees" ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])
- measured by [[Entities/Metric/pacc|pAcc]] — "CoT instructions like 'Solve this problem step by step' and pairwise few-shot examples improve pAcc by 1.26% to 17.76% for LLM variants" ([[Source Notes/notes-on-benchmarking-llms-and-llm-based-agents-in-practical-vulnerability-detection-for-code|Notes on: Benchmarking LLMs and LLM-based Agents in Practical Vulnerability Detection for Code Repositories]])
- contrasts with [[Entities/Method/forest-of-thought|Forest-of-Thought]] — "Forest-of-Thought (FoT), from Huawei Noah's Ark Lab, scales test-time compute by combining multiple reasoning trees (ToT or MCTSr based) behind sparse activation, dynamic self-correction, and consensus-guided decision-making, instead of the single-pass reasoning of CoT or ToT." ([[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]])
- improved on by [[Entities/Method/tot|ToT]] — "CoT gives the reasoning scaffold, ToT adds multi-path exploration with self-evaluation and backtracking, lifting Game of 24 from 4% (CoT) to 74%." ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
