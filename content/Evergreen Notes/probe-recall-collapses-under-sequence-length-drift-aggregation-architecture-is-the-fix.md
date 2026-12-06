---
type: "evergreen"
title: "Probe recall collapses under sequence-length drift; aggregation architecture is the fix"
created_at: "2026-12-01T07:02:15Z"
updated_at: "2026-12-01T07:02:15Z"
inputs: ["notes-on-probes-in-production", "high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers"]
provenance_urls: ["https://learnmechinterp.com/topics/probes-in-production/", "https://arxiv.org/html/2506.10805v1", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["How do high-recall activation probes degrade in accuracy as agent deployment contexts drift away from the training distribution?"]
links: [{"to": "high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers", "rel": "extends", "why": "A keeps B’s filter-stage claim but adds a new condition/mechanism: recall must match the deployment distribution, with aggregation architecture as the fix."}]
created: "2026-12-01T07:02:15Z"
date: "2026-12-01"
---
Agent synthesis

High-recall activation probes degrade under sequence-length distribution shift because fixed aggregation dilutes concentrated harmful signal, and the fix lives in the aggregation layer, not in recall tuning. A standard attention probe trained on short, clean sequences computes a softmax-weighted average over every token, so a few suspicious tokens in a long window drown in thousands of benign representations. Kramár et al. measured that failure directly: an 87.9% false-negative rate on long-context attacks, while the same short-context training regime scored well on same-distribution inputs. Probes also mishandle multi-turn fragments and last-token queries, where the harmful content sits deep in context and the last position does not represent it.

The production evidence pins the fix to hard-max-style aggregation. MultiMax replaces the softmax average with a per-head hard max and cuts long-context false negatives to 1.7%; Max of Rolling Means Attention (window 10, max across windows) hits 3.0%. Both keep short-context training, isolating the aggregation choice as the load-bearing decision under the same shift. Multi-layer concatenation (Cunningham et al. used all 46 layers of Gemma 3 27B), softmax-weighted loss that learns where the harmful content starts, and SWiM sliding-window smoothing (M=16) all compound the fix by stabilizing the signal before it reaches the classifier.

The sampled evergreen on 20-40% false-alarm filters reads this as the sharpest form of its own thesis. Its claim that probes belong in a filter stage, not at the pause gate, holds, but the filter is only honest when its recall envelope matches the deployment distribution. An 87.9% false-negative probe is not a filter, it is a coin flip; a 1.7% false-negative probe at 20-40% false-positive rate is a filter. Cascades then absorb the residual: route the uncertain middle band (about 5.5% of traffic at Anthropic, about 8% at Google) to the expensive classifier, and widen the band in safety-critical contexts where missed harm costs more than extra escalations. Training the probe on longer contexts is not the answer (a 22-fold cost increase), so the architecture must transfer from short to long.

Read against the runtime-policy note, the same honesty applies: the probe is a cheap, continuously running pre-gate, and its recall envelope must be a measured property of the deployed cascade, not a fixed constant of the model. Treat the 20-40% false-positive band as a quantity the cascade re-verifies as traffic drifts, not a number fixed at training time.

## Where it comes from

- [[notes-on-probes-in-production|Probes in Production]]

## What this builds on

- [[high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]]

## How it relates

- Extends [[high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]]: A keeps B’s filter-stage claim but adds a new condition/mechanism: recall must match the deployment distribution, with aggregation architecture as the fix.

## Entities mentioned

- [[Entities/Concept/false-negatives|false negatives]] (Concept)
- [[Entities/Concept/hard-max-style-aggregation|hard-max-style aggregation]] (Concept)
- [[Entities/Concept/sequence-length-drift|sequence-length drift]] (Concept)
- [[Entities/Method/activation-probes|activation probes]] (Method)
- [[Entities/Method/max-of-rolling-means-attention|Max of Rolling Means Attention]] (Method)
- [[Entities/Method/multi-layer-concatenation|Multi-layer concatenation]] (Method)
- [[Entities/Method/multimax|MultiMax]] (Method)
- [[Entities/Method/swim-sliding-window-smoothing|SWiM sliding-window smoothing]] (Method)
- [[Entities/Tool/gemma-3-27b|Gemma 3 27B]] (Tool)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
- [[Entities/Organization/google|Google]] (Organization)
