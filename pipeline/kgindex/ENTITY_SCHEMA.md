# Entity layer schema (phase 1 prototype, branch `entity-layer`)

The wiki's graph today is note-level: notes (evergreens, source notes, raw sources) are nodes, and typed
links between notes (`extends`, `contradicts`, `supersedes`, `supports`) are edges. There is also an older
`Concept` layer in `knowledge-graph/data/graph.json` (143 concepts, linked to notes by `supports_concept` /
`derived_from`), but those concepts have no relations to each other and no quotes.

The entity layer adds the missing piece: the things the notes talk about (methods, tools, papers, people,
organizations, datasets, concepts) as nodes, typed relations between those things, and a verbatim quote from
a note behind every node and every relation.

## Source of truth

Markdown and JSON in the repo, never the Ladybug file:

| file | holds |
|---|---|
| `knowledge-graph/entities/extractions/<note-stem>.json` | raw extractor output for one note, after the quote check: entities, relations, what was dropped and why, model, prompt version, token usage, seconds |
| `knowledge-graph/entities/aliases.json` | reviewable alias map: canonical entity id -> type, display name, aliases, review status |
| Ladybug file (`~/.cache/kg-wiki/ladybug-entities/`) | derived index, rebuilt from the two files above |

The entity layer does not write into the live note graph store (`~/.cache/kg-wiki/ladybug`). Phase 2b decided on a
separate Ladybug storage path, `~/.cache/kg-wiki/ladybug-entities/` (see "Phase 2b decisions" below).

## Nodes

All nodes live in llamabot's `Entity` node table. `label` is the node type. LadybugGraphStore resolves a
relation endpoint by **name only**, so entity names carry an `ent:` prefix and can never collide with a note
stem or a legacy concept id. The display name is in `properties.display`.

| label | what it is | examples |
|---|---|---|
| `Concept` | an idea, principle, problem or property | cognitive debt, verifier drift, context rot |
| `Method` | a technique, algorithm, pattern or prompting strategy | ReAct, chain-of-thought prompting, stratified search |
| `Tool` | software, a library, a framework, a product or a model | marimo, LanceDB, GPT-4o, MCP |
| `Paper` | a paper, article or other source document | LLM Wiki v2: What Breaks at Scale |
| `Person` | a named person | Lilian Weng |
| `Organization` | a company, lab or group | Anthropic, Thinking Machines |
| `Dataset` | a dataset or benchmark | JitVul, GSM8K, SWE-bench |
| `Metric` | a measure used to score something (added in phase 2a; never a Method) | kappa, accuracy, F1, pass@1 |

Note nodes (`evergreen`, `source-note`, `raw`) keep their current names (the stem).

Not included: a `Claim` node type. Evergreen notes already are claims, and the nightly lint already compares
them, so claim nodes would duplicate notes. Revisit if a use case needs sub-note claims.

Node properties: `display`, `aliases` (list), `description` (one line from the extractor, optional),
`mentions` (number of notes that mention it).

## Edges

One `Relation` rel table, with the edge type in `r.relation` (same as today).

### Entity -> entity relations

| relation | source -> target | reading |
|---|---|---|
| `uses` | Method/Tool -> Tool/Method/Dataset | the source uses or is built on the target |
| `improves_on` | Method/Tool -> Method/Tool | the source does better than, or extends, the target |
| `part_of` | anything -> anything | the source is a component or stage of the target |
| `proposed_by` | Method/Concept/Tool/Dataset/Paper -> Person/Organization | who introduced it |
| `evaluated_on` | Method/Tool -> Dataset | tested or measured on that benchmark or dataset |
| `contrasts_with` | anything -> anything | set against each other, or an alternative (symmetric) |
| `depends_on` | anything -> anything | the source needs the target to work |

### Provenance edges

| relation | source -> target | properties |
|---|---|---|
| `mentioned_in` | entity -> note | `quote` (verbatim from the note), `surface` (the name as written) |
| `asserted_in` | entity -> note | `quote`, `relation`, `other` (the other endpoint of the asserted relation) |

Ladybug edges cannot point at other edges, so "this relation is asserted in this note" is stored twice:
as a list in the relation's own properties, and as `asserted_in` edges from both endpoints to the note.
The relation properties are:

```json
{"evidence": [{"note": "<stem>", "quote": "<verbatim>", "kind": "evergreen|source-note"}]}
```

`mentioned_in` and `asserted_in` are not walked by `neighbors()` today, because that traversal only follows
note links. Entity queries use their own Cypher (see the README examples planned for phase 2).

## Quote check

Every extracted entity and relation carries a `quote`. The quote must appear in the note text after
normalizing whitespace, curly quotes, dashes and markdown emphasis (`**`, backticks). An entity or relation
whose quote is not found is dropped and recorded under `dropped` in the extraction file. A relation is also
dropped if either endpoint is not one of the entities extracted from the same note.

## Canonicalization

1. Normalize: lowercase, strip punctuation and articles, collapse spaces, drop a trailing plural `s`.
2. Alias map: if the normalized name is a canonical name or alias in `aliases.json`, use that id.
3. Otherwise compare with existing entities of a compatible type:
   - string similarity (difflib ratio on the normalized names),
   - embedding cosine (nomic-embed-text-v1.5 via fastembed on CPU, document prefix).
   Auto-merge only when both agree (string >= 0.90 and cosine >= 0.92) or the string match is near-exact
   (>= 0.97). Pairs that pass only one test are written to `aliases.json` as `merge_candidates` for review.
4. Version or size suffixes block a merge: `GPT-4o` and `GPT-4o-mini` stay separate.

## Phase 2a additions

- **Metric type.** A name such as kappa, accuracy, F1, reliability, AUROC, pass@k or WorstLift is retyped to `Metric`
  after extraction (`retitle_type`). Metrics are never Methods.
- **Wiki-note titles are not Papers.** A `Paper` whose name matches the title of an evergreen note is retyped to
  `Concept`. Source-note titles (external sources) stay `Paper`.
- **Few-shot negatives** in the extraction prompt for uses / evaluated_on co-mention errors.
- **Verifier pass.** A second Inkling call per note judges every candidate relation against its quote only:
  `supported`, `co_mention`, `wrong_direction`, `wrong_type`. Verdicts are saved in
  `knowledge-graph/entities/verifications/<stem>.json`. `apply-verification` keeps only `supported` relations in
  `relations` and moves the rest to `rejected_by_verifier`.
- **Chunked fallback.** If the whole-note call returns no parsable JSON (the model used its budget reasoning), the note
  is split at its `##` headings (and long sections at claim bullets) and each chunk is extracted separately.

## Phase 2b decisions

- **`uses` is quarantined.** `uses` relations stay in the extraction JSON (`relations` list) with
  `"quarantined": true`, so they can be re-verified later, but the graph builder leaves them out of the entity
  graph (and so will the site). See `QUARANTINED_RELATIONS` in `kgindex/entities.py`; `entities quarantine` marks
  the JSON.
- **Separate Ladybug store.** The entity graph lives in its own Ladybug storage path,
  `~/.cache/kg-wiki/ladybug-entities/` (override with `KG_ENTITY_LADYBUG_DIR`). The note graph stays in
  `~/.cache/kg-wiki/ladybug/`. Ladybug allows one writer per storage path, so keeping the two apart means an
  entity rebuild never waits on, or locks out, the note graph's writer. The entity store is derived: it is
  rebuilt from `knowledge-graph/entities/` (extractions, aliases.json, mentions.json), which is the source of truth.
  The old prototype path `~/.cache/kg-wiki/entity-proto/` is no longer used.

### Hourly hook and backfill (phase 2b-1)

- `pipeline/entity_step.sh` runs at the end of `hourly_job.sh`, after publish, while the job still holds the shared
  lock `~/.cache/kg-wiki/kg.lock`. It calls `kgindex.entities hourly --base <sha before the run>`.
- Candidates: notes that are pending (no extraction, note text changed since extraction, extraction error, or not yet
  verified) **and** are either already extracted (changed / unverified) or were added or modified between the last
  hook's commit and HEAD. Notes that were never extracted and were not touched are left to the backfill.
- Time budget: the hook does not start a note unless at least 12 minutes remain before 3 minutes to the next :00
  (the worst note seen took about 10 minutes). Leftover notes stay pending. The wrapper also caps the whole step with
  `timeout` at 2 minutes before the next :00 and always exits 0.
- After processing, the hook reruns canonicalization and rebuilds `~/.cache/kg-wiki/ladybug-entities/`.
- The backfill (`kgindex.entities backfill --workers 2`) is resumable: it skips notes whose status is `done`. It starts
  no new note from :50 to :10, so calls already running (worst case about 10 minutes) finish before :55-:00 and the
  hourly job gets Inkling and the lock. It rebuilds the entity store every 10 finished notes, under the shared lock.
- Progress log: `~/.cache/kg-wiki/entity-backfill.log`. Hourly hook log: `~/.cache/kg-wiki/entity-hourly.log`.
