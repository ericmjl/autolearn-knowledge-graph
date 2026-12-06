---
title: "Freshness"
---

Freshness is a governance layer for RAG systems that tracks temporal validity of retrieved content, measured across content age, embedding lag, stale retrieval rate, and coverage drift.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]] — "Freshness is a governance layer that grounding and claim-level faithfulness cannot see."
- [[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]] — "Freshness is measured across four dimensions: content age, embedding lag, stale retrieval rate, and coverage drift"
- [[Evergreen Notes/software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment|Software agents are autonomous goal-directed entities acting on their environment]] — "so freshness has to be structural, carried by the loop rather than by the model"

## Relations

- contrasts with [[Entities/Concept/claim-level-faithfulness|Claim-level faithfulness]] — "Freshness is a governance layer that grounding and claim-level faithfulness cannot see." ([[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]])
- contrasts with [[Entities/Concept/grounding|grounding]] — "Freshness is a governance layer that grounding and claim-level faithfulness cannot see." ([[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]])
- depends on [[Entities/Concept/loop|loop]] — "so freshness has to be structural, carried by the loop rather than by the model" ([[Evergreen Notes/software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment|Software agents are autonomous goal-directed entities acting on their environment]])
- depends on [[Entities/Concept/upstream-metadata|upstream metadata]] — "Freshness scoring requires upstream metadata infrastructure" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- improves on [[Entities/Method/lint-pass|Lint pass]] — "The freshness source adds the piece the wiki's lint pass cannot provide" ([[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]])
- measured by [[Entities/Metric/corpus-drift|Corpus drift]] — "freshness scoring that tracks last_verified, updated_at, owner, and corpus drift across all pages" ([[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]])
- improved on by [[Entities/Tool/active-metadata-platforms|active metadata platforms]] — "Freshness scoring without active metadata is measurement without remediation. Without ownership fields, source-change monitoring, and certification workflows, the score declines but nothing fixes it; active metadata platforms close the loop by firing recertification events and pulling stale documents from retrieval." ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- has part [[Entities/Metric/content-age|content age]] — "Freshness is measured across four dimensions: content age, embedding lag, stale retrieval rate, and coverage drift" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- has part [[Entities/Metric/coverage-drift|Coverage drift]] — "Freshness is measured across four dimensions: content age, embedding lag, stale retrieval rate, and coverage drift" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- has part [[Entities/Metric/embedding-lag|embedding lag]] — "Freshness is measured across four dimensions: content age, embedding lag, stale retrieval rate, and coverage drift" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])
- has part [[Entities/Metric/stale-retrieval-rate|Stale retrieval rate]] — "Freshness is measured across four dimensions: content age, embedding lag, stale retrieval rate, and coverage drift" ([[Source Notes/notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|Notes on: LLM Knowledge Base Freshness Scoring: Metrics and Framework]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
