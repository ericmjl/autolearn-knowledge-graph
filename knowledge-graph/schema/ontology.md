# Knowledge Graph Schema — Agentic Engineering & Data Science

## Domain Restriction (MANDATORY)
This knowledge graph is scoped to **agentic engineering** and **agentic data science**.

### Allowed domains
- Agent design patterns (workflows, chaining, routing, orchestrator-workers, evaluator-optimizer, agent loops)
- Agent infrastructure (context management, memory, harness design, tool interfaces, MCP)
- Agent economics (token costs, cost-aware design, efficiency)
- Agent quality (eval systems, benchmarks, feedback loops, comprehension debt)
- Agent security (lethal trifecta, sandboxing, trust boundaries)
- Agentic data science (RAG, retrieval, knowledge graphs for agents, multi-agent coordination)
- Loop engineering and iterative agent improvement

### Banned concepts (never create nodes for these)
- "Evergreen notes" or any note-taking methodology — this is a meta-concept about the knowledge system, not an agentic engineering concept
- "Knowledge representation" as a standalone concept — too abstract; only concrete agent-relevant representations (e.g., "agent memory schemas") are allowed
- Zettelkasten, Roam, Obsidian, or any PKM tool/methodology
- Generic software engineering concepts with no specific agentic angle

If a concept is not clearly about building, evaluating, deploying, or researching AI agents, do not add it.

## Versioning
Each schema revision is tagged. The runtime always loads the latest but keeps a change-log.

## Node Types

### Concept
A discrete idea, technique, pattern, or principle. This is the backbone of the graph.
- `id`: string (slugified label)
- `label`: string (human readable)
- `tags`: [string] (domain tags: "agentic-engineering", "data-science", etc.)
- `source_note_id`: string (fk → EvergreenNote.id) — which wiki note introduced this concept

### EvergreenNote
A file in `evergreen/`. An Agent synthesis note: one claim that combines **two or more inputs**
(SourceNotes and/or other EvergreenNotes). Never a restatement of a single source.
- `inputs`: string[] — stems of the SourceNotes / EvergreenNotes it synthesizes (length >= 2)
- `merged_from`: string[] — old wiki slugs folded into this note during the 2026-11-20 dedupe
- `id`: string
- `title`: string
- `created_at`: ISO8601
- `updated_at`: ISO8601
- `provenance_url`: string[] — URLs of raw articles this note was derived from
- `llm_verified`: boolean — whether the LLM cross-checked claims online
- `refutation_status`: "untested" | "supported" | "refuted" | "mixed"

### SourceNote
A file in `source-notes/notes-on-<raw stem>.md`. What ONE raw source says: a summary and the claims drawn from it.
- `id`: string (file stem, always starts with `notes-on-`)
- `raw`: string — stem of the raw source file
- `url`: string

### RawArticle
A source article pulled from the web, stored as `raw/<stem>.md` (frontmatter, four lines, captured text).
- `id`: string (`raw-` + file stem)
- `fetch_status`: "ok" | "thin" | "unreachable" | "not-fetched"
- `url`: string
- `title`: string
- `fetched_at`: ISO8601
- `hash_sha256`: string — content fingerprint for dedup
- `domain`: string

### ResearchQuestion
A user-submitted question awaiting the pipeline.
- `id`: string
- `question`: string
- `submitted_at`: ISO8601
- `status`: "queued" | "processing" | "answered"
- `answer_note_id`: string (fk → EvergreenNote, nullable)

## Edge Types

### DERIVED_FROM
Concept ←→ RawArticle — concept was extracted from this article
- `reasoning`: string — why this text implies the concept

### SUPPORTS
EvergreenNote | SourceNote → Concept — note provides evidence for this concept

### CONTRADICTS
EvergreenNote → Concept — note challenges or refutes this concept.
EvergreenNote → EvergreenNote | SourceNote (with `relation: "contradicts"` and `why`) — typed link, see below.

### Typed links between notes (v2.1)
Written in evergreen frontmatter as `links: [{"to": STEM, "rel": REL, "why": SENTENCE}]`, read "this note REL `to`".
`kg_sync.py` re-derives these edges from frontmatter on every sync; they are never edited in graph.json.

| rel | edge | meaning |
|---|---|---|
| supports | CORROBORATES | independent evidence for the target's claim (named CORROBORATES because SUPPORTS already means note → Concept) |
| extends | EXTENDS | builds on the target and adds a condition, mechanism or scope |
| contradicts | CONTRADICTS | cannot both be true as stated |
| supersedes | SUPERSEDES | replaces the target with newer or stronger evidence |

`kg.py write-evergreen` and the guard reject links whose target does not exist, whose rel is unknown, that point
at the note itself, or whose `why` is shorter than 20 characters.

### Status marks (nightly lint only)
Frontmatter keys `status` (current | disputed | superseded | stale-review), `status_reason`, `status_at`,
`superseded_by`, `disputed_with`, `refutation_status`, `last_checked_at`. Only `kg.py mark` / `unmark`
(called by the nightly lint) set them; the guard reverts any change the hourly agent makes to them.
The site shows disputed and superseded marks publicly as a callout plus a `status/*` tag.

### RELATED_TO
Concept ↔ Concept — semantic relationship between two concepts
- `relationship_type`: string (e.g. "is_a", "depends_on", "complements", "conflicts_with", "enables")
- `confidence`: float 0-1
- `reasoning_path`: string — the hypothesized reasoning that connects these nodes

### PART_OF
Concept → Concept — hierarchical composition (e.g., "prompt chaining" is part of "workflow orchestration")

### SUMMARIZES
SourceNote → RawArticle — the source note describes this raw source (derived from the `raw` field)

### SYNTHESIZES
EvergreenNote → SourceNote | EvergreenNote — one edge per entry in the evergreen's `inputs` (at least 2)

### GENERATED_FROM (deprecated 2026-11-20)
EvergreenNote ←→ [Concept, Concept] — from the old concept-pair job. Replaced by SYNTHESIZES.

### ANSWERS
EvergreenNote → ResearchQuestion

## Schema Evolution Rules
1. New node/edge types require evidence: at least 3 instances before permanent addition.
2. Deprecated types are kept with `"deprecated": true` flag + migration path.
3. Confidence scores on edges must be recalculated whenever connected notes are updated.
4. Ontology changes logged in `schema/schema-changelog.md`.

## Changelog
- 2026-07-11 v1.0 — Initial schema designed. Nodes: Concept, EvergreenNote, RawArticle, ResearchQuestion. Edges: DERIVED_FROM, SUPPORTS, CONTRADICTS, RELATED_TO, PART_OF, GENERATED_FROM, ANSWERS.
- 2026-07-12 v1.1 — Added domain restriction. Banned "Evergreen notes" as a Concept node. Banned note-taking/PKM methodologies. Only agentic engineering and agentic data science concepts allowed.
- 2026-11-20 v2.0 — Restructured to the Learn Anything layout (Index, MOCs/, raw/, source-notes/, evergreen/). Added SourceNote node type and SUMMARIZES / SYNTHESIZES edges. EvergreenNote now requires 2+ inputs. Near-duplicate notes merged; single-source claims moved into source notes. GENERATED_FROM deprecated. graph.json is generated by `pipeline/kg_sync.py`.
- 2026-12-01 v2.1 — Typed links between notes (CORROBORATES, EXTENDS, CONTRADICTS note→note, SUPERSEDES) from evergreen frontmatter `links`, and lint-owned status marks. Retrieval and lint indexes (LanceDB, and the graph index via llamabot LadybugGraphStore) live in `~/.cache/kg-wiki` and are rebuilt from the markdown; they are never the source of truth.
