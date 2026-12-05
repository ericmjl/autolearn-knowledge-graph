---
type: "evergreen"
title: "Per-question verification lift is brittle even when aggregate recall looks solved"
created_at: "2026-11-29T13:06:09Z"
updated_at: "2026-11-29T13:06:09Z"
inputs: ["notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation", "independent-verification-beats-shared-visibility-for-agent-quality"]
provenance_urls: ["https://ape.socialcatalystlab.org/verify", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How do per-question verification lift metrics hold up when the verifier and the ensemble use the same model family?"]
links: [{"to": "independent-verification-beats-shared-visibility-for-agent-quality", "rel": "extends", "why": "A builds on B’s independent-verification claim by adding a new caveat: per-question verdicts are noisy and reliability is not one axis."}]
created: "2026-11-29T13:06:09Z"
date: "2026-11-29"
---
Agent synthesis

Per-question verification lift is brittle even when aggregate recall looks solved. The sampled independent-verification note lifts a frontier ensemble from 83.3 to 93.4 on FACTS-Search by sending each question to a separate verifier that re-researches instead of re-inspecting; the new verifier-reliability report shows how brittle those per-question verdicts are. Adding a second error to the same paper drops per-defect recall by a median 4 points across 17 of 18 configurations, and mid-ranked configurations flip up to 28% of per-error outcomes between two identical runs.

The mechanism: reliability is not one axis. Recall, attribution, consistency, and calibration move independently. The report's best recall configuration (Codex 5.6 Sol, high, 99% recall) scores 0.72 AUROC on confidence discrimination, below the at-scale median of 0.74; Fable 5 med, at 96.0% recall, is the best discriminator at 0.85. Attribution lags detection too: among credited findings the correct chapter is named 93% of the time, with 18% of credited paper-code findings emitted as prose-table inconsistencies. An OR-rule ensemble reaches 99.3% at four members and 100% at fifteen, but it multiplies findings, and the validity of the combined set is not measured.

The sampled note treats per-question lift as the grading unit; this source shows the grading unit itself is noisy. A verifier chosen on pooled lift can fail a concentrated minority of questions exactly when errors pile up, which is when verification matters most. Grade the verifier on per-question lift, the compounding-error drop, the per-error flip rate, and confidence AUROC alongside aggregate recall. Keep the checker out of the shared scratchpad, but never treat its per-question verdicts as more reliable than the numbers suggest (see: independent verification beats shared visibility for agent quality).

## Where it comes from

- [[notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Verifying the Verifiers: Towards Autonomous Policy Evaluation]]

## What this builds on

- [[independent-verification-beats-shared-visibility-for-agent-quality|Independent verification beats shared visibility for agent quality]]

## How it relates

- Extends [[independent-verification-beats-shared-visibility-for-agent-quality|Independent verification beats shared visibility for agent quality]]: A builds on B’s independent-verification claim by adding a new caveat: per-question verdicts are noisy and reliability is not one axis.

## Referenced by

- Extended by [[choose-verifiers-by-decoupled-evidence-not-aggregate-recall|Choose verifiers by decoupled evidence, not aggregate recall]]: A builds on B’s per-question brittleness finding and adds the Verification Trap mechanism, premise-blindness, and a decoupled-evidence selection rule.

## Entities mentioned

- [[Entities/Concept/aggregate-recall|aggregate recall]] (Concept)
- [[Entities/Concept/attribution|attribution]] (Concept)
- [[Entities/Concept/confidence-discrimination|confidence discrimination]] (Concept)
- [[Entities/Concept/independent-verification|independent verification]] (Concept)
- [[Entities/Concept/per-question-verification-lift|per-question verification lift]] (Concept)
- [[Entities/Concept/shared-visibility|shared visibility]] (Concept)
- [[Entities/Method/or-rule-ensemble|OR-rule ensemble]] (Method)
- [[Entities/Tool/codex-5.6-sol|Codex 5.6 Sol]] (Tool)
- [[Entities/Tool/fable-5-med|Fable 5 med]] (Tool)
- [[Entities/Dataset/facts-search|FACTS-Search]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/per-error-flip-rate|per-error flip rate]] (Metric)
