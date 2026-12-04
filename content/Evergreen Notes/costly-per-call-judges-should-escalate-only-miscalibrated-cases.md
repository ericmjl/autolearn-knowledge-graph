---
type: "evergreen"
title: "Costly per-call judges should escalate only miscalibrated cases"
created_at: "2026-12-03T16:01:41Z"
updated_at: "2026-12-03T16:01:41Z"
inputs: ["notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq", "per-call-judges-need-risk-calibrated-guardrails-not-just-cheap-evals"]
provenance_urls: ["https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do per-call judges handle the 5-10% residual failures on noisy RAG systems?"]
links: [{"to": "per-call-judges-need-risk-calibrated-guardrails-not-just-cheap-evals", "rel": "extends", "why": "A builds on B's complement claim and adds the escalation-band/cascade mechanism and evidence."}]
created: "2026-12-03T16:01:41Z"
date: "2026-12-03"
---
Agent synthesis

A cheap per-call judge is a filter, not a verdict: its value comes from routing the uncertain band to a frontier model, not from its own accuracy. The mechanism is a cascade. TrueIQ's guide describes the pattern: grade every output with a cheap calibrated decision model, forward only the items inside the escalation band to a frontier judge, and keep frontier accuracy at a fraction of the bill. Hightouch's November 2026 test is the evidence: sending only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5 reached 98.8% accuracy at $0.88 per 1,000 profiles on the easy set and 95.3% at $2.94 per 1,000 on the harder set, slightly above Opus alone at $5.39. Jev alone trailed at 89.1% with Opus at 95.1%.

Calibration is the precondition, not a nice-to-have. Most of Jev's errors clustered at middling confidence, which the 30-90% band catches. Luna made fewer errors on the easy set but many came at 90-100% confidence, so no threshold could rescue it. Red Hat's single-judge comparison found no advantage for decision models on binary safety labels (Jev did not beat an LLM judge, and a 200M-parameter classifier nearly matched the best result on prompt injection), which confirms the gain comes from the cascade and honest confidence, not from cheapness alone. The 2024 "Trust or Escalate" paper generalizes the pattern: cheaper judges first, stronger ones only when needed, with statistical guarantees of human agreement, in a Chatbot Arena subset where GPT-4 almost never reached 80% agreement.

The two sampled inputs do not make this synthesis together: the per-call-judges note treats per-call evals as the economic precondition but never states the routing discipline, and TrueIQ supplies the routing mechanism without arguing about high-stakes deployment. The synthesis is that the escalation band and the risk-calibrated guardrail are complements: the judge buys high-volume coverage, the band catches the cheap judge's middling-confidence mistakes, and the guardrail still catches the residual failures when false negatives matter more than cost (see: per-call judges need risk-calibrated guardrails, not just cheap evals).

Label 100 to 200 real outputs for the failure mode you care about, check that high-confidence buckets contain few errors, set the escalation band by widening it until accuracy matches the frontier judge alone, pin judge versions, revalidate on a schedule, and keep a guardrail layer for the high-stakes residual.

## Where it comes from

- [[notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|LLM Judge Model: Frontier, Small or Decision Model? | TrueIQ]]

## What this builds on

- [[per-call-judges-need-risk-calibrated-guardrails-not-just-cheap-evals|Per-call judges need risk-calibrated guardrails, not just cheap evals]]

## How it relates

- Extends [[per-call-judges-need-risk-calibrated-guardrails-not-just-cheap-evals|Per-call judges need risk-calibrated guardrails, not just cheap evals]]: A builds on B's complement claim and adds the escalation-band/cascade mechanism and evidence.

## Referenced by

- Extended by [[escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]]: Note B supplies the cascade/routing mechanism and evidence; Note A builds on it by adding the measured-error-rate-per-band setting, live re-derivation, and per-task-type thresholds.

## Entities mentioned

- [[Entities/Concept/calibration|calibration]] (Concept)
- [[Entities/Concept/escalation-band|escalation band]] (Concept)
- [[Entities/Method/cascade|cascade]] (Method)
- [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] (Tool)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Tool/jev|Jev]] (Tool)
- [[Entities/Tool/luna|Luna]] (Tool)
- [[Entities/Dataset/chatbot-arena|Chatbot Arena]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/human-agreement|human agreement]] (Metric)
- [[Entities/Paper/trust-or-escalate|Trust or Escalate]] (Paper)
- [[Entities/Organization/red-hat|Red Hat]] (Organization)
- [[Entities/Organization/trueiq|TrueIQ]] (Organization)
