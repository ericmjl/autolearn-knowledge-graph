---
type: "source-note"
title: "Notes on: LLM Wiki Maintenance: Drift, Contradictions and Review"
raw: "llm-wiki-maintenance-drift-contradictions-and-review"
url: "https://www.glukhov.org/knowledge-management/knowledge-systems-architectures/compiled-knowledge/llm-wiki-maintenance-knowledge-drift/"
created_at: "2026-12-06T01:02:56Z"
updated_at: "2026-12-06T01:02:56Z"
created: "2026-12-06T01:02:56Z"
date: "2026-12-06"
---
- Archived full text: [[llm-wiki-maintenance-drift-contradictions-and-review|Full archived text, with credits]]
- Link: <https://www.glukhov.org/knowledge-management/knowledge-systems-architectures/compiled-knowledge/llm-wiki-maintenance-knowledge-drift/>

## What it says

Keeping a compiled LLM wiki trustworthy needs an explicit maintenance loop, not just good ingest. The source names six drift types (source, concept, terminology, decision, citation, structure), each with its own check, and pairs structural lint with semantic claim-level review so that contradictions surface before they become polished. Every page carries a review status, review windows scale with page type (tool versions 30-90 days, pricing 7-30 days, architecture principles 6-18 months, source summaries only when the source changes), and high-risk changes (deleting claims, rewriting canonical pages, changing decision records, resolving contradictions) get human review rather than silent agent rewrites.

## Claims drawn from this source

- **An LLM wiki can look clean while being wrong.** The pages may be well formatted, the links may work, the summaries may sound balanced. Underneath that neat surface, the system may have dropped critical facts, merged incompatible concepts, cited summaries instead of sources, or preserved an old decision as if it still applied.
- **Drift is typed, not one thing.** Source drift, concept drift, terminology drift, decision drift, citation drift, and structure drift each require different checks, from recording source dates and linking superseded pages to glossary discipline, citation support checks, and orphan-page lint.
- **Citation drift is the most serious failure mode.** A page cites a source, but the claim no longer matches what the source says after a rewrite, and the citation still looks in place. That creates false confidence, so claim-level citation support must be checked and paragraphs flagged when they cite sources that do not support them.
- **Stale-page review uses page-type-specific windows.** Tool version pages get 30 to 90 days, pricing or availability pages 7 to 30 days, architecture principles 6 to 18 months, historical decision records only when superseded, glossary pages 3 to 12 months, source summaries only when the source changes, and comparison pages 30 to 180 days. A page without a review date is a page that will eventually lie quietly.
- **Structural checks run first, and semantic checks report instead of rewriting.** Structural lint looks at broken internal links, orphan pages, duplicate titles, missing source sections, missing review dates, and stale current pages. Semantic checks look at claims without direct support, incompatible claims, old decisions presented as current, and pages that contradict newer sources, and the safe pattern is detect automatically, explain clearly, update deliberately, review risky changes.
- **Contradictions are compared claim by claim, not by vibes.** The workflow extracts claims from pages, finds related pages through links, backlinks, aliases, and search, groups claims by subject, and classifies conflicts as real contradictions, version differences, scope differences, terminology differences, or unresolved uncertainty. The report includes conflicting claims, pages involved, source references, date or version context, likely explanation, suggested resolution, and whether human review is required.
- **Git diffs are the review surface for generated knowledge.** A generated wiki needs reviewable change history. Reviewers should inspect deletions, because LLMs often remove details while making prose cleaner, and clean prose is not always better knowledge.
- **Review depth scales with risk.** Low-risk changes like broken link fixes and typo correction do not need human review. High-risk changes, including deleting claims, rewriting canonical pages, changing decision records, and resolving contradictions, should get human review.

## Entities mentioned

- [[Entities/Concept/citation-drift|citation drift]] (Concept)
- [[Entities/Concept/contradictions|contradictions]] (Concept)
- [[Entities/Concept/high-risk-changes|high-risk changes]] (Concept)
- [[Entities/Concept/human-review|human review]] (Concept)
- [[Entities/Concept/low-risk-changes|low-risk changes]] (Concept)
- [[Entities/Concept/maintenance-loop|maintenance loop]] (Concept)
- [[Entities/Concept/page-type-specific-windows|page-type-specific windows]] (Concept)
- [[Entities/Concept/stale-page-review|stale-page review]] (Concept)
- [[Entities/Method/claim-level-citation-support|claim-level citation support]] (Method)
- [[Entities/Method/semantic-claim-level-review|semantic claim-level review]] (Method)
- [[Entities/Method/structural-lint|structural lint]] (Method)
- [[Entities/Tool/git-diffs|Git diffs]] (Tool)
