---
type: "evergreen"
title: "Independent evidence, not agent count, sets the multi-agent ceiling"
created_at: "2026-12-08T15:09:34Z"
updated_at: "2026-12-08T15:09:34Z"
inputs: ["notes-on-paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective", "specialized-agents-fail-through-coordination-not-capability"]
provenance_urls: ["https://huggingface.co/papers/2606.02646", "https://www.splunk.com/en_us/blog/artificial-intelligence/multi-agent-system-failures.html", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["When does the coordination tax of specialist agents outweigh the gains of specialization, and is there a measurable threshold?"]
---

# Independent evidence, not agent count, sets the multi-agent ceiling

Agent synthesis

Independent evidence, not agent count, sets the ceiling a multi-agent team can reach. Agents that interact conform: their answers correlate instead of arriving as independent samples, so a roster of N agents carries fewer independent views than N suggests. [[notes-on-paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective|The Ringelmann source]] formalizes the split as a two-parameter law R(N) = N_eff/N = 1/(1+c(N-1)N^{-β}), where the exponent β classifies every configuration into a hard-ceiling regime (β = 0, saturating at 1/c), a sublinear regime (0 < β < 1), or a linear regime (β ≥ 1).

Dense debate lands homogeneous teams in the hard-ceiling regime. Thirty debating agents produce no more answer diversity than one on MMLU-Hard. On free-form math, dense peer influence collapses the answer-level regime from sublinear into hard-ceiling, while correctness-level fits stay hard-ceiling throughout. A noise placebo tracks self-correction, so the gain commonly attributed to debate comes from re-evaluation rather than from peer content. A single N ≤ 5 pilot predicts the N = 30 ceiling, and peer count and rounds enter the dynamics only through their product kτ, so spending interaction budget as rounds instead of peers buys no extra diversity.

[[specialized-agents-fail-through-coordination-not-capability|The sampled coordination evergreen]] names the same phenomenon without the numbers: inter-agent misalignment is the most common breakdown, context loss at every handoff erodes fidelity, and each added edge imports a failure the monolith never sees. The synthesis is that the qualitative tax it describes has a measurable shape. A homogeneous roster is a bet on independence that interaction does not deliver; roster length is not the instrument, the pair (c, β) fitted on a small pilot is. Only architectural diversity, meaning heterogeneous teams whose roles start from distinct priors, lowers c and escapes the hard ceiling. Communication-mode interventions do not, whatever the budget.

For the reader, measure pairwise agreement on a small pilot, fit (c, β), and stop adding agents when N_eff flattens rather than when the roster is full. When the ceiling bites, buy diversity of roles, not more rounds, and treat agent count as a cost to justify.

## Where it comes from

- [[notes-on-paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective|Paper page - The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size]]

## What this builds on

- [[specialized-agents-fail-through-coordination-not-capability|Specialized agents fail through coordination, not capability]]
