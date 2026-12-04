---
type: "evergreen"
title: "Judges need recalibration when their model, prompt, or product changes"
created_at: "2026-11-30T03:02:44Z"
updated_at: "2026-11-30T03:02:44Z"
inputs: ["notes-on-how-to-align-llm-judge-with-human-labels-a-hands-on-tutorial", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should a production faithfulness judge be re-calibrated after a model upgrade, and what triggers a re-calibration?"]
links: [{"to": "calibrated-judges-not-trusted-ones-keep-evaluation-honest", "rel": "extends", "why": "Note A builds on Note B's calibration/re-calibration loop and adds a broader trigger set: model, prompt, or product changes and drift alerts, not just upgrades."}]
created: "2026-11-30T03:02:44Z"
date: "2026-11-30"
---
Agent synthesis

Judges need recalibration when their model, prompt, or product changes. A judge generalizes human judgment only if it is re-aligned whenever the thing it judges, the thing it is made of, or the criteria it applies shifts. The mechanism is that an LLM judge is a lightweight classifier whose true accuracy depends on the exact combination of prompt, model, and task, so any change in that trio moves the failure rate of the gate. The Evidently tutorial shows the sensitivity: a basic prompt agreed with experts on only 67% of labels, refining the criteria lifted it to 96% accuracy and 92% recall, and adding one line to explain reasoning reached 98%. The same prompt degraded sharply on a cheaper model (GPT-3.5 Turbo) versus GPT-4o mini, because model and prompt must be tuned together.

According to the calibrated-judges note, the cadence and the guardrails are to screen for discriminability and self-preference, calibrate against human labels on a sample, gate on the before and after delta, re-run calibration on judge-model upgrades, and refresh the golden set against real production failures. A scheduled hold-out set and a fresh batch of failures close the loop when the product itself shifts under the same prompt and model. Together, the two sources turn recalibration from a calendar ritual into an event: any model, prompt, or product change, or a drift alert, triggers a fresh human-labeled sample and re-check. (see: judges need calibration against human labels and re-calibration after upgrades)

Provision human-labeled samples, gate on the before and after delta, re-run calibration when the judge model or prompt changes, and treat a hold-out set and fresh failures as the standing trigger.

## Where it comes from

- [[notes-on-how-to-align-llm-judge-with-human-labels-a-hands-on-tutorial|How to align LLM judge with human labels: a hands-on tutorial]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]

## How it relates

- Extends [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]: Note A builds on Note B's calibration/re-calibration loop and adds a broader trigger set: model, prompt, or product changes and drift alerts, not just upgrades.

## Entities mentioned

- [[Entities/Concept/discriminability|Discriminability]] (Concept)
- [[Entities/Concept/drift-alert|drift alert]] (Concept)
- [[Entities/Concept/held-out-set|held-out set]] (Concept)
- [[Entities/Concept/human-labels|Human labels]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/recalibration|recalibration]] (Method)
- [[Entities/Tool/gpt-3.5-turbo|GPT-3.5 Turbo]] (Tool)
- [[Entities/Tool/gpt-4o-mini|GPT-4o-mini]] (Tool)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/recall|recall]] (Metric)
- [[Entities/Paper/evidently-tutorial|Evidently tutorial]] (Paper)
