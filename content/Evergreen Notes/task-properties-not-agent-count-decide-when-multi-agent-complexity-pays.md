---
type: "evergreen"
title: "Task properties, not agent count, decide when multi-agent complexity pays"
created_at: "2026-11-28T08:01:54Z"
updated_at: "2026-11-29T01:03:51Z"
inputs: ["notes-on-towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work", "simple-composable-patterns-beat-complex-frameworks", "notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab"]
provenance_urls: ["https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"]
refutation_status: "untested"
answers_questions: ["What evidence should trigger adding complexity over a simple composable pattern in agentic systems — when does framework machinery measurably pay?", "What is the measurable decision boundary for choosing a single well-crafted agent over a specialist swarm?"]
links: [{"to": "simple-composable-patterns-beat-complex-frameworks", "rel": "extends", "why": "A keeps B’s “add complexity only when it pays” rule but adds a more specific mechanism/scope: baseline capability headroom, decomposability, and tool density determine whether coordination helps."}]
created: "2026-11-28T08:01:54Z"
date: "2026-11-28"
---
Agent synthesis

Task properties, not agent count, decide when multi-agent complexity pays. The MIT Media Lab controlled study (Nature Machine Intelligence, 2026) holds task prompts, tools, and per-system compute budgets constant while varying coordination structure and model capability: across 260 configurations spanning six benchmarks, five architectures, and three LLM families, single-agent baseline strength is the most robust predictor of whether coordination helps. Baselines above a ~45% capability-saturation threshold predict zero-to-negative gains, and the threshold matches the sign of the multi-agent effect in 94% of validation configurations on SWE-bench Verified and Terminal-Bench. According to the Google Research scaling study, the task-level evidence is that parallelizable structured domains such as Finance Agent reach +80.8% with centralized coordination, while sequential PlanCraft planning degrades 39-70% across variants. Independent agents amplify errors 17.2x vs 4.4x for centralized coordination, an orchestrator that acts as a validation bottleneck, and the predictive model picks the right architecture in 87% of held-out configurations. Read together, the boundary is set by decomposability, tool density, and the baseline's headroom above the threshold, not by agent count or coordination sophistication (see: specialized agents fail through coordination, not capability). Measure the single-agent baseline first; add coordination only where the task decomposes and the baseline leaves room.

## Where it comes from

- [[notes-on-towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work|Towards a science of scaling agent systems: When and why agent systems work]]
- [[notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Capable language models can outgrow the benefits of collaboration – MIT Media Lab]]

## What this builds on

- [[simple-composable-patterns-beat-complex-frameworks|Simple composable patterns beat complex frameworks]]

## How it relates

- Extends [[simple-composable-patterns-beat-complex-frameworks|Simple composable patterns beat complex frameworks]]: A keeps B’s “add complexity only when it pays” rule but adds a more specific mechanism/scope: baseline capability headroom, decomposability, and tool density determine whether coordination helps.

## Referenced by

- Extended by [[budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from|Budget-matched baselines and scaffold accounting separate coordination gains from sampling effects]]: A builds on B's task-property/baseline-strength boundary and adds scaffold accounting, equal-compute baselines, and an audit protocol.
- Supported by [[single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]]: Both notes independently converge on the same boundary: measure the single-agent baseline first and add coordination only under specific task/context conditions.

## Entities mentioned

- [[Entities/Concept/capability-saturation-threshold|capability-saturation threshold]] (Concept)
- [[Entities/Concept/decomposability|decomposability]] (Concept)
- [[Entities/Concept/independent-agents|independent agents]] (Concept)
- [[Entities/Method/centralized-coordination|centralized coordination]] (Method)
- [[Entities/Tool/finance-agent|Finance Agent]] (Tool)
- [[Entities/Dataset/plancraft|PlanCraft]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/terminal-bench|Terminal-Bench]] (Dataset)
- [[Entities/Paper/google-research-scaling-study|Google Research scaling study]] (Paper)
- [[Entities/Paper/mit-media-lab-controlled-study|MIT Media Lab controlled study]] (Paper)
- [[Entities/Organization/google-research|Google Research]] (Organization)
- [[Entities/Organization/mit-media-lab|MIT Media Lab]] (Organization)
