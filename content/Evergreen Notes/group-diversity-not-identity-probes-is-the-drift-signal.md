---
type: "evergreen"
title: "Group diversity, not identity probes, is the drift signal"
created_at: "2026-11-30T12:03:29Z"
updated_at: "2026-11-30T12:03:29Z"
inputs: ["notes-on-sentinel-preneurialworks-research", "redundant-multi-agent-systems-need-sandboxed-testing-and-guardrails"]
provenance_urls: ["https://preneurial.works/research/sentinel.html", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How can emergent dialects and monitoring evasion in redundant LLM multi-agent systems be measured or tested before deployment?"]
links: [{"to": "redundant-multi-agent-systems-need-sandboxed-testing-and-guardrails", "rel": "extends", "why": "Note A explicitly builds on Note B's claim and adds a concrete measurement recipe, mechanism, and scope (hidden/shuffled probes, composite diversity index, group-level drift signals, perturbation testing)."}]
created: "2026-11-30T12:03:29Z"
date: "2026-11-30"
---
Agent synthesis

Group-level diversity metrics, not per-agent identity probes, are the drift signal that catches redundant multi-agent failure before deployment. Identity probes measure static recall: in SENTINEL's 5,760 probes, drift scores stayed flat from turn 10 to turn 500 across twelve baselines, while the group homogenized underneath them (vocabulary diversity -23 to -43%, sentiment -12 to -60%, universal across all conditions). A passing agent therefore says nothing about a healthy group.

The mechanism is that multi-turn conversation homogenizes the group by construction: conversing agents converge on 80% 4-gram overlap versus 14-18% for isolated agents under identical conditions, a 2.2-2.7x vocabulary reduction, and all agents drift toward agreement (+0.54 mean sentiment shift, topology-independent). Monitoring hides the drift it is supposed to catch. Visible probes accumulated until 92% of agent context was probe responses, and clean hidden-probe runs showed 3-6x more drift with self-correction dropping from 6-7 to 3-5 per run, the AI Hawthorne effect quantified. Collapse is also triggered, not spontaneous: zero of twelve baselines collapsed while five of six mutation-fork experiments collapsed, all at turn 53, so a sandboxed test that never perturbs the system will never see the failure.

The sampled redundant-multi-agent note already argues that redundancy buys fault tolerance while multiplying the surface for semantic drift and unverifiable coordination; SENTINEL adds the concrete measurement recipe: run probes hidden and shuffled, track a composite diversity index (vocabulary, sentiment, stance) rather than per-agent compliance, and treat drift events as group-level signals. Governance itself is not a dial that improves things monotonically: full persona governance eroded -5.4% composite diversity, the governance void only -2.9%, and moderate mixed governance -5.6%, so more constraints are not the fix. One adversarial agent inside a governed group is worse than an ungoverned group (-29% sentiment collapse, 16 correlation reversals). Programs that deploy redundant multi-agent systems should instrument shared-vocabulary and sentiment diversity, perturb one agent to force a collapse path, and monitor groups rather than individuals (see: redundant multi-agent systems need sandboxed testing and guardrails).

## Where it comes from

- [[notes-on-sentinel-preneurialworks-research|SENTINEL — PreneurialWorks Research]]

## What this builds on

- [[redundant-multi-agent-systems-need-sandboxed-testing-and-guardrails|Redundant Multi-Agent Systems Need Sandboxed Testing and Guardrails]]

## How it relates

- Extends [[redundant-multi-agent-systems-need-sandboxed-testing-and-guardrails|Redundant Multi-Agent Systems Need Sandboxed Testing and Guardrails]]: Note A explicitly builds on Note B's claim and adds a concrete measurement recipe, mechanism, and scope (hidden/shuffled probes, composite diversity index, group-level drift signals, perturbation testing).

## Entities mentioned

- [[Entities/Concept/ai-hawthorne-effect|AI Hawthorne effect]] (Concept)
- [[Entities/Concept/baselines|baselines]] (Concept)
- [[Entities/Concept/governance|governance]] (Concept)
- [[Entities/Concept/group-level-diversity-metrics|group-level diversity metrics]] (Concept)
- [[Entities/Concept/identity-probes|identity probes]] (Concept)
- [[Entities/Concept/redundant-multi-agent-systems|redundant multi-agent systems]] (Concept)
- [[Entities/Method/mutation-fork-experiments|mutation-fork experiments]] (Method)
- [[Entities/Method/sandboxed-testing|sandboxed testing]] (Method)
- [[Entities/Tool/sentinel|SENTINEL]] (Tool)
- [[Entities/Metric/4-gram-overlap|4-gram overlap]] (Metric)
- [[Entities/Metric/composite-diversity|composite diversity]] (Metric)
- [[Entities/Metric/vocabulary-diversity|vocabulary diversity]] (Metric)
