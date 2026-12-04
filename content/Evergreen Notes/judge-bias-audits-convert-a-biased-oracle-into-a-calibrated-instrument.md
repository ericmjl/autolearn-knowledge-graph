---
type: "evergreen"
title: "Judge bias audits convert a biased oracle into a calibrated instrument"
created_at: "2026-12-02T06:05:48Z"
updated_at: "2026-12-02T06:05:48Z"
inputs: ["notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing", "judge-selection-needs-discriminability-and-low-self-preference-not-reputation"]
provenance_urls: ["https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does the self-preference protocol look like in production: how do teams actually measure and gate judges with measured SPB numbers, and does family-mixing mitigation hold up when the judge and generator share an architecture?"]
links: [{"to": "judge-selection-needs-discriminability-and-low-self-preference-not-reputation", "rel": "extends", "why": "Note A builds on Note B’s discriminability/self-preference judge-selection claim and adds run-time audit gates, drift, and production protocol."}]
created: "2026-12-02T06:05:48Z"
date: "2026-12-02"
---
Agent synthesis

Judge bias audits turn a biased oracle into a calibrated instrument, and the gate has to re-run as the judge and the task drift together. The sampled judge note splits judge quality into discriminability and self-preference and finds that the strongest judges are not the fairest: LongCat-Flash-Chat scores pi=0.87 and beta=0.307, while DeepSeek-V3-0324 combines top-tier quality with beta=0.024. The source note adds the production protocol that makes those numbers hold: three audits run once per judge state, length-controlled pairs, position-swapped controls, and format-stripped comparisons, each exposing a separate bias floor. A flip rate above 10% on length-controlled pairs means raw length is a confound; the flip rate between A-then-B and B-then-A orderings is the position-bias floor, commonly 20-40% on close pairs; the delta between formatted and stripped renders measures how much the judge rewards presentation.

The synthesis is that discriminability screening gates the choice of judge at design time, but the audits gate whether the chosen judge still clears the bar at run time. Each bias is small alone, but across a six-week prompt-iteration loop they compose into a Goodhart machine: one team watched the judge score climb from 78% to 91% while shipping a prompt that simply produced longer, more formatted, more confident-sounding answers, and users hated it. The sampled note treats a same-family judge as the cheapest guard; the source note shows that an audit floor detects the failure even when the judge is the same family, the prompt is stable, and the score still rises. The judge itself drifts with provider updates, and the eval set drifts as traffic shifts, so the floor needs re-checking against a held-out human-preference panel refreshed quarterly.

Write the gate as three numbers: discriminability above the contrast bar, self-preference below the bound, and a measured bias floor that stays below threshold as the model and the workload age. (see: judge selection needs discriminability and low self-preference, not reputation) A score climb with an unchanged audit floor is real improvement; a score climb with a rising floor is reverse-engineering.

## Where it comes from

- [[notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]]

## What this builds on

- [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]

## How it relates

- Extends [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]: Note A builds on Note B’s discriminability/self-preference judge-selection claim and adds run-time audit gates, drift, and production protocol.

## Entities mentioned

- [[Entities/Concept/bias-floor|bias floor]] (Concept)
- [[Entities/Concept/discriminability|Discriminability]] (Concept)
- [[Entities/Concept/goodhart-machine|Goodhart machine]] (Concept)
- [[Entities/Concept/judge-bias-audits|Judge bias audits]] (Concept)
- [[Entities/Concept/position-bias-floor|position-bias floor]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Method/length-controlled-pairs|length-controlled pairs]] (Method)
- [[Entities/Tool/deepseek-v3-0324|DeepSeek-V3-0324]] (Tool)
- [[Entities/Tool/longcat-flash-chat|LongCat-Flash-Chat]] (Tool)
- [[Entities/Dataset/held-out-human-preference-panel|held-out human-preference panel]] (Dataset)
- [[Entities/Metric/flip-rate|flip rate]] (Metric)
