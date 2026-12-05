---
title: "EARS"
---

EARS is a method that reframes sub-agent abstention in centralized multi-agent systems as an inter-agent communication protocol, where a sub-agent returns a structured abstention category and rationale that the coordinator can act on. It calibrates LLM-as-a-Judge models on a human-annotated seed set and applies a unanimous-agreement ensemble of curation judges to production interactions.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]] — "EARS reframes sub-agent abstention in centralized multi-agent systems as an inter-agent communication protocol"

## Relations

- contrasts with [[Entities/Method/inference-time-judge-gating|inference-time judge gating]] — "inference-time gating costs roughly $90K per month for a single gemini-2.5-flash judge ($1.83M with four-judge consensus), while the one-time offline cost of EARS is $3,293" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- improves on [[Entities/Method/prompt-only-abstention|prompt-only abstention]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measured by [[Entities/Metric/pass-rate|pass rate]] — "Overall pass rate rises from 68.5% (baseline) to 70.5% with prompt-only abstention and 78.9% with EARS fine-tuning" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])
- measured by [[Entities/Concept/semantic-correctness|semantic correctness]] — "the gains for EARS concentrate in segmentation, where semantic correctness rises from 61.9% to 82.7%" ([[Source Notes/notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Notes on: EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
