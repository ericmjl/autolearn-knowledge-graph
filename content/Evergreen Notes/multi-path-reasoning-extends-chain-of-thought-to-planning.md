---
type: "evergreen"
title: "Multi-path reasoning extends chain-of-thought to planning"
created_at: "2026-11-21T03:02:24Z"
updated_at: "2026-11-21T03:02:24Z"
inputs: ["notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al", "notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models"]
provenance_urls: ["https://arxiv.org/abs/2201.11903", "https://arxiv.org/abs/2305.10601"]
refutation_status: "untested"
created: "2026-11-21T03:02:24Z"
date: "2026-11-21"
---
Agent synthesis

Chain-of-thought reasoning improves complex tasks, but deliberate multi-path exploration with lookahead and backtracking extends it to planning problems. Chain-of-thought prompting elicits intermediate reasoning steps that help large models on complex reasoning, while Tree of Thoughts generalizes that approach by treating coherent units of text as intermediate problem-solving steps and exploring multiple reasoning paths.

In "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)", generating a chain of thought significantly improves large language models on arithmetic, commonsense, and symbolic reasoning, with reasoning emerging naturally in sufficiently large models and strong GSM8K results. In "Tree of Thoughts: Deliberate Problem Solving with Large Language Models", standard token-level left-to-right decoding falls short when tasks require exploration, strategic lookahead, or pivotal early decisions; ToT lets models self-evaluate choices, look ahead, and backtrack, with significant gains on Game of 24, Creative Writing, and Mini Crosswords.

The reported Game of 24 comparison is especially direct: GPT-4 with chain-of-thought prompting solved only 4% of tasks, while ToT achieved 74% success. Together, the sources show that chain-of-thought supplies the reasoning scaffold, but deliberate multi-path search supplies the missing planning capability; neither source alone makes the full extension to planning as explicit.

## Where it comes from

- [[notes-on-chain-of-thought-prompting-elicits-reasoning-in-large-language-models-wei-et-al|Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]]
- [[notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Tree of Thoughts: Deliberate Problem Solving with Large Language Models]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[diversity-of-reasoning-paths-beats-deeper-search-in-one-tree|Diversity of reasoning paths beats deeper search in one tree]]: Note A builds on Note B’s CoT→ToT multi-path mechanism and adds a new budget/diversity condition.

## Entities mentioned

- [[Entities/Concept/chain-of-thought-2|chain of thought]] (Concept)
- [[Entities/Concept/multi-path-exploration|Multi-path exploration]] (Concept)
- [[Entities/Method/tree-of-thoughts|Tree of Thoughts]] (Method)
- [[Entities/Dataset/game-of-24|Game of 24]] (Dataset)
- [[Entities/Dataset/gsm8k|GSM8K]] (Dataset)
- [[Entities/Paper/chain-of-thought-prompting-elicits-reasoning-in-large-language-models|Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., Google, 2022)]] (Paper)
- [[Entities/Paper/tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Tree of Thoughts: Deliberate Problem Solving with Large Language Models]] (Paper)
- [[Entities/Organization/google|Google]] (Organization)
