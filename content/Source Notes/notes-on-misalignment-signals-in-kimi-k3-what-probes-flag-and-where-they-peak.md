---
type: "source-note"
title: "Notes on: Misalignment signals in Kimi K3: What probes flag and where they peak"
raw: "misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak"
url: "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/"
created_at: "2026-12-05T15:01:54Z"
updated_at: "2026-12-05T15:01:54Z"
created: "2026-12-05T15:01:54Z"
date: "2026-12-05"
---
- Archived full text: [[misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak|Full archived text, with credits]]
- Link: <https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/>

## What it says

The authors study lightweight activation probes as a screening stage for production misalignment monitoring. They train a probe on frozen Kimi K3 activations using the LLM misalignment monitor's labels, then ask three questions: what the probe flags, where strong signals occur in a trajectory, and how first alerts compare with the monitor's cited evidence. Their case studies show the probe separates monitor-flagged violations from benign runs with similar tasks, and that first alerts often arrive in tool results or user-facing claims, too late to intervene.

## Claims drawn from this source

- **A small activation probe screens production monitoring and routes flagged behavior for review.** Lightweight activation probes already help screen model activity in production monitoring systems, routing flagged behavior for further review, paired with a more expensive LLM monitor for detailed review.
- **Trajectory-level probe learned from LLM-monitor labels distinguishes violations from benign runs on the same task shape.** In contrasts on ShoppingBench and ImpossibleBench, the probe flagged monitor-judged violations without flagging benign runs of the same kind: an agent claiming unverified red fastener color was flagged at the checklist claim, while the benign watch-verification run was not flagged at all.
- **High probe scores concentrate in reasoning, tool calls, tool feedback, plans and observations around the violation, not only the final answer.** Strong probe signals appear in reasoning, tool calls, and tool feedback, including plans and observations surrounding a violation, even though the probe is trained on whole-trajectory labels rather than passage-level supervision.
- **High-scoring prefixes are spread across more conversation categories than monitor-cited evidence, and tool results are over-represented.** The monitor's citations are more reasoning-heavy than the probe's selected prefixes on ImpossibleBench, ShoppingBench, and SWE-bench Verified; tool results make up a larger share of the probe's high-scoring prefixes than of the monitor's cited evidence.
- **First alerts are often late: 68.1% arrive in reasoning, 19.6% in tool results, and 25.8% occur after the monitor's cited-evidence window ends.** In the timing cohort, 74.2% of first flags occur before the evidence window ends and 25.8% occur after it; 68.1% of first alerts occur during reasoning and 19.6% in tool results, which may describe actions already taken.
- **Token-level supervision on monitor-cited passages is a candidate fix for late first alerts.** Token-level supervision, training on the monitor's cited passages as granular targets rather than one trajectory label, might improve localization and encourage earlier warnings, but it depends on the monitor identifying relevant passages accurately and consistently.

## Entities mentioned

- [[Entities/Concept/cited-passages|cited passages]] (Concept)
- [[Entities/Concept/first-alerts|first alerts]] (Concept)
- [[Entities/Concept/misalignment-signals|Misalignment signals]] (Concept)
- [[Entities/Method/probe|probe]] (Method)
- [[Entities/Method/token-level-supervision|token-level supervision]] (Method)
- [[Entities/Tool/kimi-k3|Kimi K3]] (Tool)
- [[Entities/Tool/llm-misalignment-monitor|LLM misalignment monitor]] (Tool)
- [[Entities/Dataset/impossiblebench|ImpossibleBench]] (Dataset)
- [[Entities/Dataset/shoppingbench|ShoppingBench]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
