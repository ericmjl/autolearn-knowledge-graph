---
title: "Stale retrieval rate"
---

Stale retrieval rate is a metric for freshness: the fraction of live queries returning a document whose embedding predates its latest update. It is the lagging indicator of corpus decay, surfacing after stale documents appear in live queries.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]] — "coverage drift is the leading indicator: it catches corpus decay before the stale documents surface in live queries, while stale retrieval rate is the lagging one."
- [[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]] — "stale retrieval rate (fraction of live queries returning a document whose embedding predates its latest update)"

## Relations

- contrasts with [[Entities/Metric/coverage-drift|Coverage drift]] — "Coverage drift is a leading indicator and stale retrieval rate is a lagging one" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- part of [[Entities/Concept/freshness|Freshness]] — "Freshness is measured across four dimensions: content age, embedding lag, stale retrieval rate, and coverage drift" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- contrasts with [[Entities/Metric/coverage-drift|Coverage drift]] — "coverage drift is the leading indicator: it catches corpus decay before the stale documents surface in live queries, while stale retrieval rate is the lagging one." ([[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
