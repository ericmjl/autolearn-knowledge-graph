---
type: "evergreen"
title: "Frozen replay and falling human agreement catch judge drift the score cannot see"
created_at: "2026-11-30T02:02:19Z"
updated_at: "2026-11-30T02:02:19Z"
inputs: ["notes-on-evaluation-drift", "frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest"]
provenance_urls: ["https://arize.com/glossary/evaluation-drift/", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How do frozen reference sets combine with ensemble judges to detect drift, and what cadence works for high-stakes scoring?"]
links: [{"to": "frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest", "rel": "extends", "why": "Note A builds on Note B's frozen-reference/re-check mechanism and adds a new complementary-control framing: frozen replay plus falling human agreement/rising panel disagreement wired into the release gate."}]
created: "2026-11-30T02:02:19Z"
date: "2026-11-30"
---
Agent synthesis

Frozen replay and falling human agreement are the two signals that catch judge drift the headline score cannot see.

A judge can keep emitting confident, stable scores while it stops measuring what the team cares about, so validity has to be checked by replay rather than by watching the number. Pin the exact judge version and store it with every result; keep a frozen regression suite that rarely changes plus a rotating set refreshed from production records every few weeks; re-score a preserved sample with today's judge and configuration. The inputs are identical by construction, so any divergence is the instrument moving, not the traffic. That is the mechanism the sampled frozen-reference-sets evergreen already argues; the Arize source sharpens the cadence and adds the other half: a small labeled audit set scored on a fixed cadence where a falling scorer-to-human agreement rate is the clearest single signal, and a panel of judges whose rising disagreement rate flags a rubric that has become ambiguous before the score moves.

Run both together. The frozen replay answers whether the instrument moved; the agreement audit answers whether the human reference is still reachable; the disagreement rate shows the rubric getting ambiguous early, before agreement falls. Tie the refresh to the rate of change in product and traffic, not to a calendar default, and require immediate review of affected reference answers on any policy or corpus change. Neither the sampled note nor the Arize source says the two signals are complementary halves of one control, which is why this note exists. (see: frozen reference sets and scheduled re-checks keep drifting judges honest)

Pin the judge version, keep a frozen suite and a rotating set, re-score on a fixed cadence, and wire falling agreement and rising panel disagreement into the release gate.

## Where it comes from

- [[notes-on-evaluation-drift|Evaluation drift]]

## What this builds on

- [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Frozen reference sets and scheduled re-checks keep drifting judges honest]]

## How it relates

- Extends [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Trigger-based re-audits, not calendar re-checks, keep judges honest]]: Note A builds on Note B's frozen-reference/re-check mechanism and adds a new complementary-control framing: frozen replay plus falling human agreement/rising panel disagreement wired into the release gate.

## Entities mentioned

- [[Entities/Concept/judge-drift|judge drift]] (Concept)
- [[Entities/Concept/labeled-audit-set|labeled audit set]] (Concept)
- [[Entities/Concept/panel-of-judges|panel of judges]] (Concept)
- [[Entities/Method/frozen-replay|frozen replay]] (Method)
- [[Entities/Metric/disagreement-rate|disagreement rate]] (Metric)
- [[Entities/Metric/scorer-to-human-agreement-rate|scorer-to-human agreement rate]] (Metric)
- [[Entities/Organization/arize|Arize]] (Organization)
