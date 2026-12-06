---
title: "Gemini-2.5-Flash"
---

Gemini-2.5-Flash is a model used in evaluations and as a low-cost classifier or judge, with reported accuracy on adversarial records and roughly $4/mo classifier cost.

**Type:** Tool  
**Also called:** Gemini 2.0 Flash, Gemini 2.5 Flash  
**Mentioned in:** 8 notes

## Notes that mention it

- [[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]] — "Gemini-2.5-Flash accuracy"
- [[Evergreen Notes/model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]] — "The classifier must run on the cheapest capable model, Gemini 2.5 Flash at ~$4/mo versus Sonnet at ~$36/mo"
- [[Source Notes/notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Notes on: Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]] — "(Gemini-2.5-Flash)"
- [[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]] — "inference-time gating costs roughly $90K per month for a single gemini-2.5-flash judge"
- [[Source Notes/notes-on-llm-model-routing-cost-optimization-without-the-quality-hit|Notes on: LLM Model Routing: Cost Optimization Without the Quality Hit]] — "On Gemini 2.5 Flash the classifier costs ~$4/mo"
- [[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]] — "Gemini 2.0 Flash (18.2% vs 37.3% and 37.2%)"
- [[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]] — "41% to 9% for Gemini 2.0 Flash"
- [[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]] — "41% to 9% for Gemini 2.0 Flash"

## Relations

- contrasts with [[Entities/Tool/claude-family|Claude-family]] — "mistake injection drops Gemini-2.5-Flash accuracy from 78.1% to 28.0% (64.1% causal sensitivity), while Claude-family sensitivities fall in [-3%, +7%]" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- contrasts with [[Entities/Tool/sonnet|Sonnet]] — "The classifier must run on the cheapest capable model, Gemini 2.5 Flash at ~$4/mo versus Sonnet at ~$36/mo" ([[Evergreen Notes/model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]])
- measured by [[Entities/Metric/causal-sensitivity|causal sensitivity]] — "mistake injection drops Gemini-2.5-Flash accuracy from 78.1% to 28.0% (64.1% causal sensitivity)" ([[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]])
- measured by [[Entities/Metric/undetected-successful-attack-rate|undetected successful attack rate]] — "Self-incrimination reduces undetected successful attacks from 56% to 6% for GPT-4.1, 33% to 14% for GPT-4.1 mini, and 41% to 9% for Gemini 2.0 Flash" ([[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
