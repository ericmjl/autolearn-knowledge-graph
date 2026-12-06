---
title: "DVTS"
---

DVTS is a search method whose exploration depends on verifier signal accuracy; it scores 55.76, matching the baseline.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-scaling-test-time-compute-for-llm-agents|Notes on: Scaling Test-time Compute for LLM Agents]] — "DVTS scores 55.76 exactly"
- [[Evergreen Notes/rollout-model-diversity-beats-deeper-search-in-one-tree|Rollout-model diversity beats deeper search in one tree]] — "DVTS 55.76 against a 55.76 baseline"

## Relations

- depends on [[Entities/Concept/verifier|verifier]] — "DVTS fails on GAIA not because diversity is worthless but because the verifier it leans on is not reliable enough to steer it" ([[Evergreen Notes/rollout-model-diversity-beats-deeper-search-in-one-tree|Rollout-model diversity beats deeper search in one tree]])
- depends on [[Entities/Concept/verify-model-signal-accuracy|verify-model signal accuracy]] — "Beam-Search matches the baseline (56.97 vs 55.76) and DVTS scores 55.76 exactly, because both algorithms increase exploration space while depending on verify-model signal accuracy." ([[Source Notes/notes-on-scaling-test-time-compute-for-llm-agents|Notes on: Scaling Test-time Compute for LLM Agents]])
- evaluated on [[Entities/Dataset/gaia|GAIA]] — "DVTS fails on GAIA not because diversity is worthless but because the verifier it leans on is not reliable enough to steer it" ([[Evergreen Notes/rollout-model-diversity-beats-deeper-search-in-one-tree|Rollout-model diversity beats deeper search in one tree]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
