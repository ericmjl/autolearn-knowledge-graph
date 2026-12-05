---
title: "ToT"
---

ToT is a tree-based reasoning method with leaf nodes, used as a baseline for test-time compute scaling and compared against CoT and FoT.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]] — "FoT (Huawei Noah's Ark Lab) does not claim that adding more ToT leaf nodes helps"
- [[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]] — "instead of the single-pass reasoning of CoT or ToT"

## Relations

- evaluated on [[Entities/Dataset/game-of-24|Game of 24]] — "Game of 24 rises from 4.38% (CoT) and 74.00% (ToT b=5) to 96.84% with 8 activated subtrees" ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])
- improves on [[Entities/Method/cot|CoT]] — "CoT gives the reasoning scaffold, ToT adds multi-path exploration with self-evaluation and backtracking, lifting Game of 24 from 4% (CoT) to 74%." ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])
- contrasts with [[Entities/Method/forest-of-thought|Forest-of-Thought]] — "Forest-of-Thought (FoT), from Huawei Noah's Ark Lab, scales test-time compute by combining multiple reasoning trees (ToT or MCTSr based) behind sparse activation, dynamic self-correction, and consensus-guided decision-making, instead of the single-pass reasoning of CoT or ToT." ([[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
