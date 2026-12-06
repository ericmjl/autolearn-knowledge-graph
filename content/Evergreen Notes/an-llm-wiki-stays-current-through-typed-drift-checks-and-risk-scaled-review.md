---
type: "evergreen"
title: "An LLM wiki stays current through typed drift checks and risk-scaled review"
created_at: "2026-12-06T01:05:47Z"
updated_at: "2026-12-06T01:05:47Z"
inputs: ["notes-on-llm-wiki-maintenance-drift-contradictions-and-review", "compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge"]
provenance_urls: ["https://www.glukhov.org/knowledge-management/knowledge-systems-architectures/compiled-knowledge/llm-wiki-maintenance-knowledge-drift/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["How should an LLM-compiled wiki stay current when sources change or go stale?"]
created: "2026-12-06T01:05:47Z"
date: "2026-12-06"
---
Agent synthesis

An LLM wiki stays current through typed drift checks and risk-scaled review, not through ingest alone. The compiled wiki exists to trade per-query retrieval for a persistent artifact, but that persistence is conditional: a compiled page rots the same as any other page, and a clean-looking page can be quietly wrong.

The mechanism comes from maintenance discipline rather than from a bigger index. According to the new source note, drift arrives in six typed forms: source drift when tools, policies, APIs, or vendors change; concept drift when terms shift meaning; terminology drift when one thing carries many names; decision drift when a past choice reads as current; citation drift when a claim no longer matches the source it cites; and structure drift when pages scatter, indexes lag, and orphans accumulate. Each type needs its own check. Structural lint catches broken links, orphan pages, duplicate titles, missing source sections, missing review dates, and current pages past their review threshold. Semantic checks go deeper, flagging claims without direct source support, old decisions presented as current, and pages that contradict newer sources, and the safe pattern is detect automatically, explain clearly, update deliberately, review risky changes.

The evidence runs one way. The compiled-wiki note shows the wiki trading per-query retrieval for a persistent artifact, with lint periodically flagging contradictions, stale claims, and gaps. The new source shows what that lint alone cannot see: a page can be well formatted, its links can work, its summary can sound balanced, while underneath it dropped facts, merged incompatible concepts, cited summaries instead of sources, or kept an old decision as if it still applied. Citation drift is the most dangerous of these because the citation stays in place after the claim around it changes, so the page still looks sourced. Review windows scale with page type: tool version pages every 30 to 90 days, pricing pages every 7 to 30 days, architecture principles every 6 to 18 months, source summaries only when the source changes, and historical decisions only when superseded. Low-risk changes like link fixes pass without human review; high-risk changes, including deleting claims, rewriting canonical pages, changing decision records, and resolving contradictions, should not.

Persistence is a maintenance-backed property, not a one-time ingest property; the wiki compounds knowledge or it compounds maintenance debt. Wire the loop in from day one: give every page a review status and a review-after date, run structural lint weekly and stale-page review monthly, review canonical pages quarterly, resolve contradictions claim by claim with a classification such as real contradiction, version difference, scope difference, terminology difference, or unresolved uncertainty, and inspect deletions in every diff, because clean prose often means details got dropped. Lint that stays wiki-to-wiki is not a fidelity check; pair it with claim-level verification against the raw source before the page can be trusted (see: compiled wiki trades per-query retrieval for persistent knowledge).

## Where it comes from

- [[notes-on-llm-wiki-maintenance-drift-contradictions-and-review|LLM Wiki Maintenance: Drift, Contradictions and Review]]

## What this builds on

- [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]]

## Entities mentioned

- [[Entities/Concept/citation-drift|citation drift]] (Concept)
- [[Entities/Concept/ingest-alone|ingest alone]] (Concept)
- [[Entities/Concept/llm-wiki|LLM Wiki]] (Concept)
- [[Entities/Concept/maintenance-debt|maintenance debt]] (Concept)
- [[Entities/Concept/review-windows|review windows]] (Concept)
- [[Entities/Concept/risk-scaled-review|risk-scaled review]] (Concept)
- [[Entities/Concept/typed-drift-checks|typed drift checks]] (Concept)
- [[Entities/Method/claim-level-verification|claim-level verification]] (Method)
- [[Entities/Method/semantic-checks|semantic checks]] (Method)
- [[Entities/Method/structural-lint|structural lint]] (Method)
