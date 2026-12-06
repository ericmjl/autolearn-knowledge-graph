---
type: "evergreen"
title: "Structured abstention rationales turn judge refusal into a coordination signal"
created_at: "2026-12-01T22:03:40Z"
updated_at: "2026-12-01T22:03:40Z"
inputs: ["notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent", "recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures"]
provenance_urls: ["https://arxiv.org/html/2606.18668", "https://arxiv.org/html/2611.09291v1", "https://mlflow.org/articles/llm-judge-calibration/", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["What does 'better inputs' mean for a judge that abstains at scale, and how does abstention share track with observed failures?"]
links: [{"to": "recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures", "rel": "extends", "why": "Note A builds on Note B's evaluator-side abstention/input-evidence instinct and adds the EARS curation-and-calibration mechanism and sub-agent scope."}]
created: "2026-12-01T22:03:40Z"
date: "2026-12-01"
---
Agent synthesis

Abstention is a signal only when it carries the reason. A sub-agent that returns a bare "I cannot" hands the coordinator a dead end; EARS reframes abstention as an inter-agent protocol, returning a taxonomy category (Ambiguous Query, Insufficient Input, Missing Capability, Misrouting) plus a written rationale that the coordinator can act on, clarifying, rerouting, or falling back. According to the recalibrated-judges note, the same instinct comes from the evaluator side: a held-out score answers reliability questions, not whether the judge's inputs carry the evidence, and abstention share is the canary, because abstention at scale means the judge needs better inputs rather than a better prompt. Together they say that the fix for an abstaining system is not a stronger prompt but structured, validated, machine-actionable abstention signals.

The mechanism behind the better inputs is a curation-and-calibration loop, not more data. EARS builds a human-annotated seed set (600 solvable, 602 abstention queries) with dual annotation and adjudication, iteratively rewrites the judge prompt until category accuracy clears a threshold using a second LLM to analyze confusion patterns, and accepts only unanimous-ensemble labels across OpenAI, Claude, and Gemini. It then fine-tunes sub-agents on a 13.8K production interaction set mixing solvable and abstention examples, so the model learns both to execute supported requests and to recognize its execution boundary. The recalibrated-judges note runs the same shape on the evaluator side: balanced prompt edits scored by Scott's pi, selected on a separate validation split. The synthesis is that input improvement is itself a calibrated loop with abstention cases deliberately visible, not a prompt tweak applied to whatever happens to flow through.

The evidence is concentrated where abstention actually lives. In the e-commerce BI assistant, 23.8% of customer segmentation queries required abstention while fewer than 2% of analytics queries did; EARS lifts the overall pass rate from 68.5% to 78.9%, lifts segmentation semantic correctness from 61.9% to 82.7%, and beats the incumbent system in human evaluation (84% versus 71.5%). The cost asymmetry is the same story as the canary: a one-time offline curation cost of about $3,293 replaces ~$90K per month of inference-time judge gating on 10M queries. On the judge side, the informed teacher abstained on 12 of 13 hidden-test failures; the reference-free judge caught only 5 of 13. High abstention share means the inputs are missing the evidence, and the honest response is a better-instrumented judge, not a better prompt.

Instrument the abstention path as a first-class protocol: taxonomize failures, require a rationale, curate with consensus judges, fine-tune on structured abstention and solvable examples together, and read the abstention share as the falsifier of any holdout score (see: abstention at scale means the judge needs better inputs rather than a better prompt). Run the abstention canary before you trust a tuned threshold.

## Where it comes from

- [[notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]]

## What this builds on

- [[recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]]

## How it relates

- Extends [[recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]]: Note A builds on Note B's evaluator-side abstention/input-evidence instinct and adds the EARS curation-and-calibration mechanism and sub-agent scope.

## Entities mentioned

- [[Entities/Concept/reference-free-judge|Reference-free judge]] (Concept)
- [[Entities/Concept/semantic-correctness|semantic correctness]] (Concept)
- [[Entities/Method/ears|EARS]] (Method)
- [[Entities/Method/informed-teacher|informed teacher]] (Method)
- [[Entities/Tool/e-commerce-bi-assistant|e-commerce BI assistant]] (Tool)
- [[Entities/Dataset/13.8k-production-interaction-set|13.8K production interaction set]] (Dataset)
- [[Entities/Dataset/human-annotated-seed-set|human-annotated seed set]] (Dataset)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
