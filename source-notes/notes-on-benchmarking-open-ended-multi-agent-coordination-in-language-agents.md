---
type: "source-note"
title: "Notes on: Benchmarking Open-Ended Multi-Agent Coordination in Language Agents"
raw: "benchmarking-open-ended-multi-agent-coordination-in-language-agents"
url: "https://arxiv.org/html/2606.08340"
created_at: "2026-12-14T20:04:06Z"
updated_at: "2026-12-14T20:04:06Z"
---

# Notes on: Benchmarking Open-Ended Multi-Agent Coordination in Language Agents

- Source: [[benchmarking-open-ended-multi-agent-coordination-in-language-agents]]
- Link: <https://arxiv.org/html/2606.08340>

## What it says

The paper introduces alem, a JAX-based benchmark for open-ended multi-agent coordination built on Craftax-like dynamics, and evaluates 13 zero-shot LLMs against trained MARL baselines. Coordination difficulty is modulated by a single parameter alpha over a spectrum from long-range handovers to simultaneous joint action, with soft specialisation and an explicit communication channel. Zero-shot LLM teams remain far from solving it, averaging ~6% normalised return, and the failures are not uniform: coordination is a distinct bottleneck from base-task competence. Communication is the largest contributor, memory and reasoning help when they support multi-step planning, and mixed heterogeneous teams coordinate worse than homogeneous ones.

## Claims drawn from this source

- **Coordination is a distinct bottleneck from base-task competence.** GPT-5.4-High reaches the second-highest Base% across difficulties (14.1%, 10.0%, 11.8%) but its Coord.% is far lower (7.0%, 4.0%, 4.2%), lagging smaller models such as Gemma-4-26B-A4B-it on Hard with non-overlapping 95% CIs.
- **Zero-shot LLM agents remain far from solving multi-agent coordination.** On Hard, LLMs average only 6.2% Total%; the top model, Gemini-3.1-Pro-High, reaches 17.5% Coord.%, comparable to MARL agents trained for one billion environment steps (17.6%), while a human pilot scored 22.1% Total% after only 455 of 10,000 steps.
- **Communication is the largest contributor to coordination.** Removing communication drops Gemini-3.1-Pro-High from 17.5 to 5.3 Coord.% and Gemma-4-31B-it from 8.8 to 3.8 Coord.%, while Base% changes little (Gemini 13.8 to 11.6, Gemma 7.3 to 8.3).
- **Memory helps when it is used for multi-step planning.** Removing scratchpad memory lowers Gemini-3.1-Pro-High's mean Coord.% from 17.5 to 13.1 while Base% stays nearly unchanged (13.8 to 13.6); Gemma-4-31B-it barely changes, and Gemini plans more often in its scratchpad (68.7% of entries contain an ordered plan vs 32.5% for Gemma).
- **Reasoning supports both coordination and base progress.** Reducing reasoning to the lowest setting lowers Gemini-3.1-Pro-High's Coord.% from 17.5 to 9.7 and Base% from 13.8 to 10.3, and Gemma-4-31B-it's Coord.% from 8.8 to 5.5 and Base% from 7.3 to 4.6.
- **Heterogeneous teams coordinate worse but build more base progress.** All six mixed-model teams on Hard scored below their homogeneous baseline on Coord.% by 3.3 percentage points on average, while five of six scored higher on Base% with a mean gain of 1.1 points; role assignment matters, with Gemini as miner scoring 8.6 Coord.% versus 5.0 as warrior.
- **Aggregate performance stays nearly flat across difficulty.** LLM Total% remains around 6% on Easy, Medium, and Hard; on synchronised hard tasks only Gemini-3.1-Pro-High reaches 18% coverage versus 9% for the next best models, and most LLMs fail to progress beyond Basic achievements at any difficulty.
