---
title: "ToT"
---

Tree of Thoughts (ToT) is a framework for language-model inference that generalizes Chain of Thought prompting by exploring coherent units of text as intermediate problem-solving steps.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]] — "FoT (Huawei Noah's Ark Lab) does not claim that adding more ToT leaf nodes helps"
- [[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]] — "instead of the single-pass reasoning of CoT or ToT"
- [[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]] — "The source introduces Tree of Thoughts (ToT), a framework for language-model inference"

## Relations

- contrasts with [[Entities/Tool/gpt-4|GPT-4]] — "including 74% success with ToT versus 4% for GPT-4 with chain-of-thought prompting on Game of 24" ([[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]])
- evaluated on [[Entities/Dataset/game-of-24|Game of 24]] — "Game of 24 rises from 4.38% (CoT) and 74.00% (ToT b=5) to 96.84% with 8 activated subtrees" ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])
- evaluated on [[Entities/Dataset/game-of-24|Game of 24]] — "Experiments on Game of 24, Creative Writing, and Mini Crosswords show ToT significantly enhances problem-solving abilities." ([[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]])
- improves on [[Entities/Method/chain-of-thought-prompting|Chain-of-thought prompting]] — "The source introduces Tree of Thoughts (ToT), a framework for language-model inference that generalizes Chain of Thought prompting by exploring coherent units of text" ([[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]])
- improves on [[Entities/Method/cot|CoT]] — "CoT gives the reasoning scaffold, ToT adds multi-path exploration with self-evaluation and backtracking, lifting Game of 24 from 4% (CoT) to 74%." ([[Evergreen Notes/diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]])
- contrasts with [[Entities/Method/forest-of-thought|Forest-of-Thought]] — "Forest-of-Thought (FoT), from Huawei Noah's Ark Lab, scales test-time compute by combining multiple reasoning trees (ToT or MCTSr based) behind sparse activation, dynamic self-correction, and consensus-guided decision-making, instead of the single-pass reasoning of CoT or ToT." ([[Source Notes/notes-on-forest-of-thought-scaling-test-time-compute-for-enhancing-llm-reasoning|Notes on: Forest-of-Thought: Scaling Test-Time Compute for Enhancing LLM Reasoning]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
