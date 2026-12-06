---
title: "EARS"
---

EARS is a method that reframes sub-agent abstention in centralized multi-agent systems as an inter-agent communication protocol, where a sub-agent returns a structured abstention category and rationale that the coordinator can act on. It calibrates LLM-as-a-Judge models on a human-annotated seed set and applies a unanimous-agreement ensemble of curation judges to production interactions.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]] — "EARS reframes sub-agent abstention in centralized multi-agent systems as an inter-agent communication protocol"
- [[Evergreen Notes/structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]] — "EARS reframes abstention as an inter-agent protocol, returning a taxonomy category"

## Relations

- contrasts with [[Entities/Method/inference-time-judge-gating|inference-time judge gating]] — "inference-time gating costs roughly $90K per month for a single gemini-2.5-flash judge ($1.83M with four-judge consensus), while the one-time offline cost of EARS is $3,293" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- evaluated on [[Entities/Tool/e-commerce-bi-assistant|e-commerce BI assistant]] — "In the e-commerce BI assistant, 23.8% of customer segmentation queries required abstention while fewer than 2% of analytics queries did; EARS lifts the overall pass rate from 68.5% to 78.9%" ([[Evergreen Notes/structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]])
- improves on [[Entities/Method/prompt-only-abstention|prompt-only abstention]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measured by [[Entities/Metric/pass-rate|pass rate]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measured by [[Entities/Metric/pass-rate|pass rate]] — "EARS lifts the overall pass rate from 68.5% to 78.9%" ([[Evergreen Notes/structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]])
- measured by [[Entities/Concept/semantic-correctness|semantic correctness]] — "the gains for EARS concentrate in segmentation, where semantic correctness rises from 61.9% to 82.7%" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measured by [[Entities/Concept/semantic-correctness|semantic correctness]] — "EARS lifts the overall pass rate from 68.5% to 78.9%, lifts segmentation semantic correctness from 61.9% to 82.7%" ([[Evergreen Notes/structured-abstention-rationales-turn-judge-refusal-into-a-coordination-signal|Structured abstention rationales turn judge refusal into a coordination signal]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
