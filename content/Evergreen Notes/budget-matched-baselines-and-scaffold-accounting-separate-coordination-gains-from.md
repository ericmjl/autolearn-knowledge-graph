---
type: "evergreen"
title: "Budget-matched baselines and scaffold accounting separate coordination gains from sampling effects"
created_at: "2026-11-29T00:04:43Z"
updated_at: "2026-11-29T00:04:43Z"
inputs: ["notes-on-more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test", "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays"]
provenance_urls: ["https://arxiv.org/html/2611.17610v1", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["Does error amplification in multi-agent systems generalize beyond financial reasoning and planning, and how do engineering teams measure task decomposability in practice?"]
links: [{"to": "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays", "rel": "extends", "why": "A builds on B's task-property/baseline-strength boundary and adds scaffold accounting, equal-compute baselines, and an audit protocol."}]
created: "2026-11-29T00:04:43Z"
date: "2026-11-29"
---
Agent synthesis

Real gains from multi-agent coordination survive only when the baseline receives equal compute and the scaffold tax is accounted for, not when the system is judged against a single greedy pass. The mechanism is accounting: N agents across T rounds consume roughly N times T times the test tokens of a single pass, echoed message histories shrink each agent's effective reasoning budget, and much of the reported accuracy climb is variance reduction from repeated sampling rather than communication. The PACE synthesis of nine studies and 516 unique configurations found multi-agent systems trailing sample-matched or budget-matched baselines by a mean of -0.042 across 474 contrasts, with the sampling gap negative in every study that reports both baselines. The scaling evidence behind the existing design rule still stands, and the two results fit together: decomposition decides the sign of the gain, while baseline strength decides whether the effect is visible. An orchestrator earns its keep on parallelizable financial reasoning where agents analyze revenue trends, cost structures, and market comparisons at once, while every multi-agent variant degraded 39-70% on sequential planning, and tool use saturates once baseline single-agent accuracy reaches roughly 45%. Read together, the rule becomes an audit protocol rather than a single diagnostic: classify the task's decomposition, dependency structure, and tool density, allocate the single-agent baseline equal thinking tokens or sample count, and subtract scaffold-echoed tokens from both systems' effective reasoning budget. Teams that judge an architecture against a greedy pass re-measure the sampling effect, not coordination, and reports that give a greedy-pass-only baseline overstate gains. Error amplification (17.2x in independent parallel agents, contained to 4.4x by an orchestrator) and scaffold dilution travel in the same direction: heavy coordination correlates with wasted tokens on tasks that do not decompose. Adopt the six-dimension resource vector (thinking tokens, total tokens, cost, latency, samples, scaffolding) and the four-category baseline ladder for every architecture decision, report gains against a sample-matched baseline, and reserve multi-agent topologies for tasks with genuinely partitioned evidence, independent parallel tools, or sandboxed execution states (see: task properties, not agent count, decide when multi-agent complexity pays).

## Where it comes from

- [[notes-on-more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test|More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs]]

## What this builds on

- [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]

## How it relates

- Extends [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]: A builds on B's task-property/baseline-strength boundary and adds scaffold accounting, equal-compute baselines, and an audit protocol.

## Entities mentioned

- [[Entities/Concept/baseline-strength|baseline strength]] (Concept)
- [[Entities/Concept/budget-matched-baselines|budget-matched baselines]] (Concept)
- [[Entities/Concept/decomposition|decomposition]] (Concept)
- [[Entities/Concept/greedy-pass|greedy pass]] (Concept)
- [[Entities/Concept/independent-parallel-agents|independent parallel agents]] (Concept)
- [[Entities/Concept/multi-agent-coordination|multi-agent coordination]] (Concept)
- [[Entities/Concept/multi-agent-systems|multi-agent systems]] (Concept)
- [[Entities/Concept/scaffold-tax|scaffold tax]] (Concept)
- [[Entities/Concept/scaffolding|scaffolding]] (Concept)
- [[Entities/Method/orchestrator|orchestrator]] (Method)
- [[Entities/Method/six-dimension-resource-vector|six-dimension resource vector]] (Method)
- [[Entities/Paper/pace-synthesis|PACE synthesis]] (Paper)
