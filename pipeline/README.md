# Pipeline

This folder is the code that runs the loop behind the wiki: the hourly job, the prompts, search, the guard, the entity layer, definitions, lint and publish. It is the code that runs, not a copy. It works on the notes in this repo (`raw/`, `source-notes/`, `evergreen/`, `MOCs/`) and keeps its indexes, logs and run state outside the repo, in `~/.cache/kg-wiki` by default.

## Where to look

| File | What it does |
| --- | --- |
| [`hourly_job.sh`](hourly_job.sh) | One hourly run: take the lock, check that Inkling and web search are up, run the agent, run the guard, sync, commit, publish, then run the entity step. |
| [`hourly_prompt.md`](hourly_prompt.md), [`AGENTS.md`](AGENTS.md) | The agent's prompt and its rules, including "Sentence style". |
| [`kg.py`](kg.py), [`kg_lib.py`](kg_lib.py) | Web search through SearXNG, the commands the agent calls to write notes, and the guard that reverts edits outside the agent's own notes. |
| [`kg_sync.py`](kg_sync.py), [`etl_pipeline.py`](etl_pipeline.py), [`knowledge_ops.py`](knowledge_ops.py) | Sync the note folders into `graph.json`. |
| [`kgindex/`](kgindex/) | Hybrid search (LanceDB and ColBERT), the typed-link graph (Ladybug), duplicate checks and the nightly lint. |
| [`kgindex/kgindex/entities.py`](kgindex/kgindex/entities.py), [`kgindex/ENTITY_SCHEMA.md`](kgindex/ENTITY_SCHEMA.md) | The entity layer: extraction, quote checks, verification, merges and the entity store. |
| [`kgindex/kgindex/definitions.py`](kgindex/kgindex/definitions.py) | Entity definitions: write, verify, rule checks. |
| [`entity_step.sh`](entity_step.sh) | The entity step at the end of the hourly job. |
| [`lint_job.sh`](lint_job.sh), [`systemd/`](systemd/) | The nightly lint job and its systemd unit and timer. |
| [`style_lint.py`](style_lint.py), [`style_rewrite.py`](style_rewrite.py) | The log-only style lint and the tool that rewrote existing notes. |
| [`publish_site.sh`](publish_site.sh) | Updates author credits for new sources, commits and pushes this repo. GitHub Actions renders and deploys the site. |
| [`opencode.provider.example.json`](opencode.provider.example.json) | The opencode provider entry for Inkling, without credentials. |

## What the pipeline needs

- **Inkling 2 Mini** behind an OpenAI-compatible endpoint, at `http://localhost:8101/v1` by default (`INKLING_URL` overrides it in `style_rewrite.py`). The hourly agent reaches it through [opencode](https://opencode.ai) with the provider entry above. The entity, definition and lint code call it directly.
- **SearXNG** on `http://localhost:8080` for web search (set in `kg_lib.py`).
- **uv** to run the Python code. Each folder with a `pyproject.toml` is its own uv project.
- **Environment variables**, all optional: `KG_BASE` (the clone, default `~/autolearn-knowledge-graph`), `UV`, `OPENCODE`, `KG_CACHE` (default `~/.cache/kg-wiki`), `KG_ENTITIES_DIR`, `KG_ENTITY_LADYBUG_DIR`, `KG_EMBED_MODEL`, `KG_GRAPH_BACKEND`, `KG_LADYBUG_DIR`, `KG_SHADOW` and `KG_TORCH_THREADS`.
- **A clone of this repo** at `~/autolearn-knowledge-graph` (or anywhere, with `KG_BASE` pointing at it), with `git config core.hooksPath .githooks` so the public-content check runs before every commit and push.

[llamabot](https://github.com/ericmjl/llamabot) (`llamabot[graph]==0.19.21`) is the storage layer only: the LanceDB doc store and the Ladybug graph store. It doesn't write notes.

## How to use the knowledge graph

Run these from the repo root on the machine that runs the loop. Use `uv` by its full path if `uv` is not on `PATH`.

### Search the web

`kg.py search` is the hourly agent's web search through the local SearXNG. It only runs after that run has logged questions with `kg.py questions`. To check that web search is up, without writing to the run log, use the health probe:

```bash
~/.local/bin/uv run python3 pipeline/kg.py search-health --query "LLM wiki hybrid search"
```

### Search the wiki

Hybrid search over the notes (LanceDB via llamabot). Run it from `pipeline/kgindex`, because the package is not installed into the virtualenv:

```bash
cd pipeline/kgindex
~/.local/bin/uv run --project . python -m kgindex recall "typed links and contradiction lint in an LLM wiki" --k 5
```

Duplicate candidates for a draft, with cosine and ColBERT scores:

```bash
cd pipeline/kgindex
~/.local/bin/uv run --project . python -m kgindex dupcheck --title "Provider patches close the path, the application owns the state boundary" --body-file ../../.kg-tmp/dupbody.txt
```

Treat a candidate as a duplicate only when cosine >= 0.90 and ColBERT >= 0.82.

### Follow typed links

Outgoing typed links are in the evergreen frontmatter `links` field, and in the note body under `## How it relates`.

Count typed edges in the Ladybug graph:

```bash
cd pipeline/kgindex
~/.local/bin/uv run --project . python -m kgindex graph-query "MATCH (a:Entity)-[r:Relation]->(b:Entity) WHERE r.relation IN ['extends','supports','contradicts','supersedes'] RETURN r.relation AS rel, count(*) AS n"
```

List the contradicts edges:

```bash
cd pipeline/kgindex
~/.local/bin/uv run --project . python -m kgindex graph-query "MATCH (a:Entity)-[r:Relation]->(b:Entity) WHERE r.relation = 'contradicts' RETURN a.name AS src, b.name AS dst"
```

The graph stores the frontmatter relation name (`supports`, `extends`, `contradicts`, `supersedes`). The `CORROBORATES` name is the edge type in `graph.json`.

### Read the site

- Home: https://ericmjl.github.io/autolearn-knowledge-graph/
- An evergreen: https://ericmjl.github.io/autolearn-knowledge-graph/Evergreen-Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest

After the next hourly publish, a note that received a typed link should show `## How it relates`, and the target note should show `## Referenced by`.

## Entity layer internals

The typed links above connect notes to notes. The entity layer adds the things the notes talk about: methods, tools, datasets, metrics, papers, organizations and people. It links each entity to the notes that mention it, and links entities to each other when a note states a relation between them.

**Schema.** There are eight entity types: `Concept`, `Method`, `Tool`, `Dataset`, `Metric`, `Paper`, `Organization` and `Person`. There are eight entity-to-entity relations: `uses`, `improves_on`, `part_of`, `proposed_by`, `evaluated_on`, `contrasts_with`, `depends_on` and `measured_by`. An entity links to a note with `mentioned_in`. The full schema is in `pipeline/kgindex/ENTITY_SCHEMA.md`.

**Provenance.** Every entity and every relation carries a quote copied word for word from the note. A quote that is not in the note is thrown away, and so is a relation whose quote does not name both endpoints. The source-of-truth files are JSON in `knowledge-graph/entities/`: one extraction file per note, plus `aliases.json`, which maps surface names to canonical entities.

**Verifier.** A second Inkling pass reads each candidate relation together with its quote and judges whether the quote supports it. Only relations judged `supported` go into the graph. In the phase 2a-bis spot-check of 20 fresh kept relations, 18 were correct.

**Quarantine of `uses`.** All four errors in that spot-check were `uses`, and a check of every kept `uses` relation found that most of them were wrong. So `uses` is held out of the graph and the site for now. The `uses` candidates stay in the extraction JSON marked `"quarantined": true`, so they can be checked again later.

**Separate store.** The entity graph is a Ladybug store in `~/.cache/kg-wiki/ladybug-entities/`. The note graph stays in `~/.cache/kg-wiki/ladybug/`. Ladybug allows one writer per storage path, so the separate path means that rebuilding the entity graph never waits on the note graph's writer. The entity store is rebuilt from the JSON files.

**Hourly hook.** At the end of the hourly job, after the first publish, `pipeline/entity_step.sh` extracts and verifies entities for notes that are new or changed since the last hook. It runs while the job still holds the shared lock. It has a time budget that ends before the next :00, and it always exits 0, so it cannot fail the hourly run or block publish. A second push then publishes the entity data it wrote. Notes it does not get to stay pending for the backfill.

**Backfill.** `kg-entity-backfill.service` works through the remaining notes with 2 workers. It processes changed notes first, then new ones, and it skips notes that are already done, so it can be restarted at any time. It starts no new note from :50 to :10 ET, so the hourly job gets Inkling and the lock. Every 10 notes it rebuilds the entity store under the shared lock. Its log is `~/.cache/kg-wiki/entity-backfill.log`. The unit is transient (made with `systemd-run`), so it disappears when it stops, and you restart it by launching it again (see [Operations](#operations)). Restart it after you edit notes in bulk, because it reads all notes once at start.

**Site.** The site build generates one page per canonical entity under `Entities/<Type>/`, plus an `Entities` index grouped by type. Each note page gets an "Entities mentioned" section.

**Definitions.** Each entity page starts with a definition of 1-2 sentences. Three steps produce it:

1. Inkling writes a definition from only the passages in the notes that mention the entity. When those passages don't say what the entity is, it returns nothing instead of guessing.
2. A second Inkling pass checks the definition against the same passages and gives a verdict (`supported`, `unsupported`, `wrong`, `not_a_definition` or `no_evidence`).
3. Rule checks reject definitions that talk about the notes, or that only list what a person or lab reported (verdict `rule_rejected`).

Only `supported` definitions are shown. All the others leave the page blank. The site shows each definition at the top of its entity page (`Entities/<Type>/<slug>`) and as one line in the `Entities` index. The records are in `knowledge-graph/entities/definitions.json`, keyed by canonical entity id, so they follow aliases and merges. Each record keeps a hash of its inputs (name, type, aliases and passages), so a definition is written again only when one of those changes, for example after a note is edited.

Two things run the generator. The hourly entity step writes definitions for new or changed entities with whatever time is left in its budget. A background run can work through the rest. It holds `~/.cache/kg-wiki/entity-definitions.run.lock`, so only one run happens at a time, and it starts no new batch from :50 to :10 ET. Its log is `~/.cache/kg-wiki/entity-definitions.log`. 

**Merges.** Only plural/singular variants and exact acronym expansions are merged automatically. Other similar pairs go into `merge_candidates` in `knowledge-graph/entities/aliases.json` with `status: "pending"`, and `knowledge-graph/entities/MERGE_REVIEW.md` lists them in a readable table, with the decisions made so far. Pending pairs are never applied.

To merge a pair, edit `aliases.json`:

1. Add the other name to the canonical entity's `aliases`, and set that entity's `status` to `"reviewed"`, so later rebuilds keep it.
2. Set the candidate's `status` to `"merged"` and note the decision in `review`.

To keep a pair separate, set the candidate's `status` to `"reviewed-distinct"` and add the two entity ids to `rejected_merges`, so they are never auto-merged or proposed again. Then record the decision in `MERGE_REVIEW.md` and rebuild the entity store (see [Operations](#operations)). If you skip the rebuild, the change is applied at the next backfill or hourly rebuild.

### Query the entity store

Run these from `pipeline/kgindex`. Each example was run against the entity store on Dec 4, 2026.

Notes that mention an entity:

```bash
~/.local/bin/uv run python -m kgindex.entities cypher "MATCH (e:Entity)-[r:Relation]->(n:Entity) WHERE r.relation = 'mentioned_in' AND e.name = 'ent:golden-set' RETURN n.name AS note, n.label AS kind"
```

Entity neighbours, in either direction, leaving out the links to notes:

```bash
~/.local/bin/uv run python -m kgindex.entities cypher "MATCH (a:Entity)-[r:Relation]-(b:Entity) WHERE a.name = 'ent:retention-decay' AND NOT r.relation IN ['mentioned_in', 'asserted_in'] RETURN DISTINCT r.relation AS rel, b.name AS neighbour, b.label AS type"
```

Which datasets each method or model is evaluated on:

```bash
~/.local/bin/uv run python -m kgindex.entities cypher "MATCH (m:Entity)-[r:Relation]->(d:Entity) WHERE r.relation = 'evaluated_on' RETURN m.name AS evaluated, d.name AS dataset ORDER BY evaluated"
```

Entities that two or more notes share:

```bash
~/.local/bin/uv run python -m kgindex.entities cypher "MATCH (e:Entity)-[r:Relation]->(n:Entity) WHERE r.relation = 'mentioned_in' WITH e, count(DISTINCT n) AS notes WHERE notes >= 2 RETURN e.name AS entity, e.label AS type, notes ORDER BY notes DESC, entity"
```

Notes that share entities with one note:

```bash
~/.local/bin/uv run python -m kgindex.entities cypher "MATCH (n1:Entity)<-[r1:Relation]-(e:Entity)-[r2:Relation]->(n2:Entity) WHERE n1.name = 'a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic' AND r1.relation = 'mentioned_in' AND r2.relation = 'mentioned_in' AND n2.name <> n1.name RETURN n2.name AS other_note, collect(e.name) AS shared ORDER BY size(shared) DESC"
```

Entity nodes have names that start with `ent:`, so they do not collide with note names. Note nodes use the note's file stem.

## Writing style

I found sentences like "The new source answers the audit question directly" hard to read. The rules for the hourly agent are in "Sentence style" under "Writing rules" in [`AGENTS.md`](AGENTS.md), and [`hourly_prompt.md`](hourly_prompt.md) points to them. The main rule: a note, source, article, paper, study or evergreen is never the subject of a reporting verb ("answers", "supplies", "argues", "describes", "shows", and so on). The agent can write the sentence in one of three ways instead:

- state the finding directly, with "According to the X," in front when the source matters;
- say where it comes from: "The mechanics come from the MLflow source.";
- make people the subject: "The authors argue that…".

The same section also asks for stacked nouns to be unpacked, for the optional "that" to be kept, and for ordinary words.

**Lint (log only).** `pipeline/style_lint.py` flags sentences where a document is the subject of "answers", "supplies", "argues", "insists", "warns" or "admits". It never edits notes. The hourly entity step runs it, and each run appends one JSON line to `~/.cache/kg-wiki/style-lint.log`. Add `--details` to print the flagged sentences.

**Rewrite tool.** `pipeline/style_rewrite.py` fixed the existing notes on Dec 4, 2026: the lint went from 127 flagged notes to 0. It rewrites only the flagged sentence, never the whole note, and never the frontmatter. Before a rewrite is accepted, the tool checks that numbers, names, wikilinks, quoted text and bold markers are unchanged, that the sentence no longer breaks the rule, and that a second Inkling pass agrees that the claims did not change. `apply` writes the accepted rewrites under the shared lock and makes one commit per batch. It copies each original note to `~/.cache/kg-wiki/style-rewrite/backup-<date>/` first. Progress is kept in `~/.cache/kg-wiki/style-rewrite/`, so an interrupted run can resume. Commands:

- `targets` lists flagged sentences.
- `generate` writes rewrite proposals.
- `apply --commit --reconcile` writes them into the notes.
- `reconcile` checks the entity extractions of edited notes.

Entity extractions store the note's hash and quotes copied word for word, so editing a note marks it as changed. For each changed note, `reconcile --write` keeps the extraction and updates the hash when every quote still appears in the note. When a quote no longer appears, it leaves the note marked as changed, so the backfill or the hourly hook extracts and verifies it again.

## Operations

Run these from `pipeline/kgindex` on the machine that runs the loop.

Entity extraction progress (notes that are new, changed or unverified):

```bash
~/.local/bin/uv run python -m kgindex.entities pending
```

Definitions coverage (how many entities have a definition shown on the site, and how many are pending), and a background run:

```bash
~/.local/bin/uv run python -m kgindex.definitions stats
nice -n 10 ~/.local/bin/uv run python -m kgindex.definitions run --workers 1 --batch 4
```

Rebuild the entity store after editing `aliases.json`, under the shared lock:

```bash
flock ~/.cache/kg-wiki/kg.lock sh -c '~/.local/bin/uv run python -m kgindex.entities canon && ~/.local/bin/uv run python -m kgindex.entities build'
```

Restart the backfill (stop it, clear the failed state, launch it again):

```bash
systemctl --user stop kg-entity-backfill; systemctl --user reset-failed kg-entity-backfill
systemd-run --user --unit=kg-entity-backfill --description="Entity-layer backfill (2 workers, pauses :50-:10)" \
  --property=Nice=10 --property=WorkingDirectory=$HOME/autolearn-knowledge-graph/pipeline/kgindex \
  --property=StandardOutput=append:$HOME/.cache/kg-wiki/entity-backfill.log \
  --property=StandardError=append:$HOME/.cache/kg-wiki/entity-backfill.log \
  --setenv=PATH=$HOME/.local/bin:/usr/bin:/bin --setenv=KG_BASE=$HOME/autolearn-knowledge-graph \
  $HOME/.local/bin/uv run python -m kgindex.entities backfill --workers 2
```

Style lint and rewrite checks:

```bash
python3 ../style_lint.py --details
~/.local/bin/uv run python ../style_rewrite.py targets
~/.local/bin/uv run python ../style_rewrite.py reconcile
```

Query the entity store with `kgindex.entities cypher` (examples in [Query the entity store](#query-the-entity-store)).
