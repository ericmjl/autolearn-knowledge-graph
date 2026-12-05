---
type: "source-note"
title: "Notes on: GitHub - bradduy/wiki-knowledge-compiler: Wiki Knowledge Compiler: Turn your documents into a personal LLM knowledge base"
raw: "github-bradduy-wiki-knowledge-compiler-wiki-knowledge-compiler-turn-your-documents-into-a"
url: "https://github.com/bradduy/wiki-knowledge-compiler"
created_at: "2026-12-04T10:01:29Z"
updated_at: "2026-12-04T10:01:29Z"
created: "2026-12-04T10:01:29Z"
date: "2026-12-04"
---
- Archived full text: [[github-bradduy-wiki-knowledge-compiler-wiki-knowledge-compiler-turn-your-documents-into-a|Full archived text, with credits]]
- Link: <https://github.com/bradduy/wiki-knowledge-compiler>

## What it says

The wiki-knowledge-compiler plugin builds a personal LLM knowledge base from raw documents as flat markdown files. It adds typed entity relationships, confidence scoring, supersession links, contradiction scoring by recency/authority/evidence, and retention decay where each page type (concepts, insights, drafts) has its own half-life in days. Confidence decays over time unless pages are accessed or reinforced, and /wiki-update applies the decay and computes quality scores after rebuilding indexes.

## Claims drawn from this source

- **Each page type has its own half-life.** Retention decay uses concepts at 180 days, insights at 60 days, and drafts at 30 days; decay applies unless pages are accessed or reinforced.
- **Access or reinforcement resets decay.** Confidence decays over time unless pages are accessed or reinforced, so usage and re-confirmation are the two resets on the half-life clock.
- **Confidence is scored and dated per page.** Every page carries confidence (high/medium/low) based on how many sources support it, a verified date for last confirmation, and an authority tag (primary/secondary/commentary).
- **Contradictions are scored, not overwritten.** When sources disagree, both sides are scored by recency, authority, and evidence count; the stronger claim supersedes the weaker and close calls are flagged for human review.
- **Supersession links old to new without deleting.** When new information replaces an old claim, the old page is marked superseded with a link to what replaced it; nothing is deleted.
- **Quality scoring grades every page 0-100.** Pages are scored 0-100 across five dimensions (frontmatter, citations, freshness, relationships, content), graded A-F, and pages below 60 are flagged during /wiki-update and /wiki-audit.
- **Crystallization folds 3+ sources into digests.** When the wiki synthesizes three or more sources, it auto-generates a digest capturing the question, answer, sources, key connections, and lessons.

## Entities mentioned

- [[Entities/Concept/confidence-scoring|confidence scoring]] (Concept)
- [[Entities/Concept/contradiction-scoring|contradiction scoring]] (Concept)
- [[Entities/Concept/digests|digests]] (Concept)
- [[Entities/Concept/half-life|half-life]] (Concept)
- [[Entities/Concept/personal-llm-knowledge-base|personal LLM knowledge base]] (Concept)
- [[Entities/Concept/retention-decay|retention decay]] (Concept)
- [[Entities/Concept/supersession-links|supersession links]] (Concept)
- [[Entities/Method/crystallization|crystallization]] (Method)
- [[Entities/Tool/wiki-audit|/wiki-audit]] (Tool)
- [[Entities/Tool/wiki-update|/wiki-update]] (Tool)
- [[Entities/Tool/wiki-knowledge-compiler|wiki-knowledge-compiler]] (Tool)
- [[Entities/Metric/quality-score|quality score]] (Metric)
