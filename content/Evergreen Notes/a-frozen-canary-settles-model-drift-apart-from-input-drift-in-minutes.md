---
type: "evergreen"
title: "A frozen canary settles model drift apart from input drift in minutes"
created_at: "2026-12-05T17:07:33Z"
updated_at: "2026-12-05T17:07:33Z"
inputs: ["notes-on-monitoring-judge-drift", "monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest"]
provenance_urls: ["https://www.shipwithjev.com/blog/judge-drift-monitoring", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["How do teams operationalize a frozen drift zone after a weekly independent-judge check flags low agreement across slices?"]
created: "2026-12-05T17:07:33Z"
date: "2026-12-05"
---
Agent synthesis

A frozen canary set, re-run on a fixed schedule with pinned questions, separates model drift from input drift in minutes. The distribution signals tell you that something moved, not what moved. The canary settles it with one comparison: if canary verdicts move while nothing in the config changed, the model moved; if the canary holds steady while production shifts, the inputs moved.

According to the drift source, verdict distribution shift is the first alarm and the least specific; probability shape watches the uncertain band and the median top-choice probability while labels hold steady; escalation rate, watched on both edges, is the single most useful signal, because a rise means the questions and reality diverge while a fall toward zero usually means the gate broke, a threshold was edited, or inputs went empty and started producing confident nonsense; input statistics catch upstream breakage before you blame the model; and human-audit agreement is the only signal that measures correctness rather than change. Every one of those points at a location. The canary settles the location question in minutes.

The cost argument for skipping the canary does not survive the receipts: 500 emails classified for 3.5 cents, as reported, so a daily canary of that size is pennies a month. Seed it from the gold set so it carries human labels, and it doubles as a daily accuracy check. The diagnosis order is cheapest first: diff the config (question drift is self-inflicted and the fastest to confirm), check input statistics (empty rates, lengths, sources), then the canary, then concentration in one source or segment, then the humans who know the business. Resist the urge to auto-correct: silently re-tuning thresholds to restore last month's verdict mix erases real change along with the drift. Open an incident, decide deliberately, and add the surfaced cases to the eval set.

According to the monthly calibration-cadence note, teams re-pin in parallel and freeze low-agreement slices as drift zones, but without a frozen canary those zones are unfalsifiable labels: the check cannot say whether the judge rotted or the traffic shifted. The canary makes the drift zone a named decision with a named cause, which is the missing instrument the calendar cannot supply (see: monthly calibration cadence with a quarterly refreshed gold set keeps LLM judges honest). Seed the canary from the gold set, run it daily or weekly, and freeze a slice only after the cause is named.

## Where it comes from

- [[notes-on-monitoring-judge-drift|Monitoring Judge Drift]]

## What this builds on

- [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]]

## Entities mentioned

- [[Entities/Concept/drift-zones|drift zones]] (Concept)
- [[Entities/Concept/input-drift|input drift]] (Concept)
- [[Entities/Concept/model-drift|Model drift]] (Concept)
- [[Entities/Concept/probability-shape|probability shape]] (Concept)
- [[Entities/Concept/verdict-distribution-shift|verdict distribution shift]] (Concept)
- [[Entities/Method/canary|canary]] (Method)
- [[Entities/Dataset/gold-set|gold set]] (Dataset)
- [[Entities/Metric/escalation-rate|escalation rate]] (Metric)
- [[Entities/Metric/human-audit-agreement|human-audit agreement]] (Metric)
