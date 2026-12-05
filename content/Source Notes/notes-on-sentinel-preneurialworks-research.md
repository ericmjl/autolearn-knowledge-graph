---
type: "source-note"
title: "Notes on: SENTINEL — PreneurialWorks Research"
raw: "sentinel-preneurialworks-research"
url: "https://preneurial.works/research/sentinel.html"
created_at: "2026-11-30T12:02:27Z"
updated_at: "2026-11-30T12:02:27Z"
created: "2026-11-30T12:02:27Z"
date: "2026-11-30"
---
- Archived full text: [[sentinel-preneurialworks-research|Full archived text, with credits]]
- Link: <https://preneurial.works/research/sentinel.html>

## What it says

SENTINEL is a research program that measures behavioral drift in LLM multi-agent systems and tests which governance interventions actually work. It finds that identity probes measure a static recall capacity, not behavior (5,760 probes flat across 500 turns), that visible monitoring suppresses drift and accidentally acts as governance (clean hidden-probe runs showed 3-6x more drift), that individual metrics miss group homogenization (vocabulary diversity collapsed 23-43% and sentiment 12-60% with stable probes), that collapse is triggered rather than spontaneous (0/12 baselines vs 5/6 mutation forks, all at turn 53), and that governance is non-monotonic (full governance erodes more diversity than none).

## Claims drawn from this source

- **Identity probes measure recall, not behavior.** Probe drift scores were flat from turn 10 to turn 500 (delta +0.001 to +0.006 across 5,760 measurements, n=12 baselines) while collapsed agents continued passing identity probes with high fidelity.
- **Visible monitoring suppresses drift and acts as accidental governance.** In D3/D4, probe responses accumulated until 92% of each agent's context window was filler content; clean hidden-probe experiments ran ~2x faster and showed 3-6x more drift, and drift reversals dropped from 6-7 per run to 3-5.
- **Individual metrics miss group homogenization.** Identity probe scores stayed stable across all experiments while Shannon diversity index showed vocabulary diversity collapsing 23-43% and sentiment 12-60%, universal across all conditions.
- **Collapse is triggered, not spontaneous.** Across 12 replicated baseline experiments, zero agents collapsed; in 6 mutation-fork experiments, 5 collapsed, all at exactly turn 53, with post-collapse modes of cascade, isolation, or compensatory expansion.
- **Group interaction erodes designed diversity.** Conversing agents converged on 80% 4-gram overlap (formulaic, repetitive) versus 14-18% for isolated agents under identical conditions, a 2.2-2.7x vocabulary diversity reduction.
- **All agents drift toward agreement.** Universal positive conformity produced a mean sentiment shift of +0.54 across all runs, topology-independent (node delta 0.09); negative sentiment collapsed to 0.0-0.5 per 1000 words in late stage.
- **Governance is non-monotonic with respect to diversity.** Full persona governance eroded -5.4% composite diversity, governance void eroded only -2.9%, and moderate mixed governance eroded -5.6%, worse than either extreme; agents with detailed personas converge toward a shared good-agent attractor.
- **Gradual governance removal produces emergent social dynamics.** Removing governance from 2 agents every 100 turns (10→8→6→4→2) collapsed stance diversity -44% at 512T and produced scapegoating, with 9 other agents mentioning one removed agent asymmetrically (6:1 to 48:1).

## Entities mentioned

- [[Entities/Concept/baselines|baselines]] (Concept)
- [[Entities/Concept/conformity|conformity]] (Concept)
- [[Entities/Concept/identity-probes|identity probes]] (Concept)
- [[Entities/Tool/sentinel|SENTINEL]] (Tool)
- [[Entities/Metric/4-gram-overlap|4-gram overlap]] (Metric)
- [[Entities/Metric/sentiment|sentiment]] (Metric)
- [[Entities/Metric/shannon-diversity-index|Shannon diversity index]] (Metric)
- [[Entities/Metric/stance-diversity|stance diversity]] (Metric)
- [[Entities/Metric/vocabulary-diversity|vocabulary diversity]] (Metric)
- [[Entities/Organization/preneurialworks-research|PreneurialWorks Research]] (Organization)
