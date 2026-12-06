# autolearn-knowledge-graph

A wiki about building, evaluating and securing LLM agents that grows by itself, one source and one note per hour.

Site: <https://ericmjl.github.io/autolearn-knowledge-graph/>

## How it grows

An hourly job on my GB10 box runs an agent on Inkling 2 Mini. Each run, the agent:

1. Reads four evergreen notes picked at random.
2. Writes down a few questions those notes leave open.
3. Searches the web for answers through a local SearXNG instance.
4. Archives exactly one article it found.
5. Writes one evergreen note that links that article to at least one existing note.

A guard script checks every run. It rejects invented links, near-duplicate notes and edits outside the agent's own notes. When a run passes, the job commits the new notes to this repo and pushes, and GitHub Actions rebuilds the site.

## Which model does what

Every model call goes to Inkling 2 Mini (`inkling-2-mini`), served locally with SGLang.

- **Notes.** The hourly agent is [opencode](https://opencode.ai) running `inkling/inkling-2-mini`. It writes the source notes and the evergreens.
- **Entities, definitions and lint.** The entity extractor, the definition writer and the nightly lint call the same model directly, without opencode.
- **llamabot is storage only.** [llamabot](https://github.com/ericmjl/llamabot) (`llamabot[graph]==0.19.21`) provides the LanceDB doc store behind hybrid search and the Ladybug graph store. It doesn't write notes and doesn't call a model to build the graph.

The code is in [`pipeline/`](pipeline/). See [How the loop is implemented](#how-the-loop-is-implemented) for a tour.

## Hybrid search

Before the agent writes an evergreen, it searches the wiki with hybrid search: keyword search plus vector search (nomic-embed-text-v1.5), then a ColBERT rerank. That lets it pick an existing note that was not among the four random samples. The same search flags likely duplicates, and a draft counts as a duplicate only when the cosine score is at least 0.90 and the ColBERT score is at least 0.82.

## Typed links between notes

An evergreen can say how it relates to another note, in its frontmatter:

```yaml
links: [{"to": "<stem>", "rel": "supports|extends|contradicts|supersedes", "why": "<one sentence>"}]
```

The link reads "this note REL the target." On the site, a note with typed links has a "How it relates" section, and the target shows a "Referenced by" section. The markdown notes are the source of truth, and a Ladybug graph keeps a copy that can be queried and rebuilt.

## Nightly lint

A nightly job at 03:30 ET proposes typed links and status changes. It marks a note `superseded` only when its quote checks pass and two judgments, made in both orders, agree. It never deletes a note. On the site, notes marked disputed, superseded or stale-review get a status callout and a `status/*` tag.

## Entity layer

Typed links connect notes to notes. The entity layer adds the things the notes talk about, and the [Entities index](https://ericmjl.github.io/autolearn-knowledge-graph/Entities/) lists them by type. Each entity has a page that lists the notes that mention it, and each note page has an "Entities mentioned" section.

**Schema.** There are eight entity types: `Concept`, `Method`, `Tool`, `Dataset`, `Metric`, `Paper`, `Organization` and `Person`. There are eight relations between entities: `uses`, `improves_on`, `part_of`, `proposed_by`, `evaluated_on`, `contrasts_with`, `depends_on` and `measured_by`. An entity links to a note with `mentioned_in`.

**Provenance.** Every entity and every relation carries a quote copied word for word from the note. A quote that is not in the note is thrown away, and so is a relation whose quote does not name both endpoints.

**Verification.** A second Inkling pass reads each candidate relation with its quote and judges whether the quote supports it. Only relations judged `supported` go into the graph. In a spot check of 20 kept relations, 18 were correct, and all the errors were `uses`. So `uses` relations are held out of the graph and the site for now, until they can be checked again.

**Definitions.** Each entity page starts with a definition of one or two sentences, made in three steps:

1. Inkling writes a definition from only the passages in the notes that mention the entity. When those passages don't say what the entity is, it writes nothing instead of guessing.
2. A second Inkling pass checks the definition against the same passages.
3. Rule checks reject definitions that talk about the notes, or that only list what a person or lab reported.

Only definitions that pass all three steps are shown, so some entity pages have no definition yet. A definition is written again only when the entity's name, aliases or passages change, for example after a note is edited. The hourly job writes definitions for new entities, and a background run works through the rest.

**Merges.** Only plural/singular variants and exact acronym expansions are merged automatically, such as "LLM judge" and "LLM judges". Other similar names wait for Eric to review them. He either merges a pair, keeping the more specific name ("SWE-Bench Verified" over "SWE-Bench"), or marks it as distinct ("GPT-4" and "GPT-5"), so that the pair is never merged or proposed again.

**Querying.** The entity graph is a Ladybug store that you query with Cypher through `python -m kgindex.entities cypher "<query>"`. Two examples:

Notes that mention an entity:

```cypher
MATCH (e:Entity)-[r:Relation]->(n:Entity)
WHERE r.relation = 'mentioned_in' AND e.name = 'ent:golden-set'
RETURN n.name AS note, n.label AS kind
```

Entities that two or more notes share:

```cypher
MATCH (e:Entity)-[r:Relation]->(n:Entity)
WHERE r.relation = 'mentioned_in'
WITH e, count(DISTINCT n) AS notes WHERE notes >= 2
RETURN e.name AS entity, e.label AS type, notes ORDER BY notes DESC, entity
```

Entity nodes have names that start with `ent:`, and note nodes use the note's file name without `.md`.

## Writing style

I found sentences like "The new source answers the audit question directly" hard to read, so the agent's rules now say that a note, source, article, paper or evergreen is never the subject of a reporting verb ("answers", "supplies", "argues", "describes", "shows"). Instead, the agent writes the sentence in one of three ways:

- it states the finding directly, with "According to the X," in front when the source matters;
- it says where the finding comes from: "The mechanics come from the MLflow source.";
- it makes people the subject: "The authors argue that…".

A log-only lint counts the sentences that still break the rule. On Dec 4, 2026, a rewrite tool fixed the existing notes, and the count went from 127 flagged notes to 0. The tool rewrote only the flagged sentence in each note. A rewrite was kept only when its numbers, names, links and quoted text were unchanged, and when a second Inkling pass agreed that the claims had not changed. After the rewrite, the tool rechecked the entity quotes, and notes whose quotes no longer matched were extracted again.

## What is here

This repo is the whole wiki: the notes, the code that writes them and the site config. The machine that runs the loop works in a clone of it, and every hourly commit lands here.

```text
Index.md                    home page
MOCs/                       theme pages
evergreen/                  synthesis notes, each built from two or more notes or sources
source-notes/               one note per source: what it says and the claims taken from it
raw/                        the archived plain text of each source
knowledge-graph/entities/   the entity layer: one extraction per note, aliases, definitions, merge review
knowledge-graph/data/       the note graph (graph.json) and the nightly lint's link proposals
pipeline/                   the code that runs the loop (see below)
site/                       Quartz v4.5.2 config, layout, theme, author credits and the build check
scripts/render_site.py      turns the notes into site pages (run by GitHub Actions)
scripts/entity_pages.py     builds the entity pages and the Entities index
scripts/check_public.py     the check that keeps private files and credentials out of this repo
pipeline/note_links.py      links bare references to notes and checks that every wikilink has a target
.githooks/                  pre-commit and pre-push hooks that run that check
```

The notes are the source of truth. The site pages are rendered from them on every push and are never committed.

## How the loop is implemented

The code in [`pipeline/`](pipeline/) is the code that runs, not a copy. [`pipeline/README.md`](pipeline/README.md) lists what it needs (an OpenAI-compatible Inkling endpoint, SearXNG and uv) and the commands for running and inspecting it.

One hourly run goes through these files, in order:

1. [`hourly_job.sh`](pipeline/hourly_job.sh) takes a lock, waits until Inkling and web search are up, and starts the agent.
2. The agent reads [`hourly_prompt.md`](pipeline/hourly_prompt.md) and the rules in [`AGENTS.md`](pipeline/AGENTS.md), searches with [`kg.py`](pipeline/kg.py) and with hybrid search in [`kgindex/`](pipeline/kgindex/), and writes one source note and one evergreen.
3. `kg.py guard` rejects invented links, near-duplicate notes and edits outside the agent's own notes. [`etl_pipeline.py`](pipeline/etl_pipeline.py) then syncs the notes into the graph data, and the job commits.
4. [`publish_site.sh`](pipeline/publish_site.sh) looks up author credits for a new source, commits them to [`site/credits.json`](site/credits.json) and pushes.
5. [`entity_step.sh`](pipeline/entity_step.sh) extracts and verifies entities for the new notes, using [`entities.py`](pipeline/kgindex/kgindex/entities.py) and the schema in [`ENTITY_SCHEMA.md`](pipeline/kgindex/ENTITY_SCHEMA.md), then writes definitions with [`definitions.py`](pipeline/kgindex/kgindex/definitions.py). A second push publishes that entity data, so entity pages go out with the notes.
6. On every push, [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) renders the notes with [`scripts/render_site.py`](scripts/render_site.py), builds the site and deploys it.

Outside the hourly run, [`lint_job.sh`](pipeline/lint_job.sh) and its [systemd units](pipeline/systemd/) run the nightly lint ([`lint.py`](pipeline/kgindex/kgindex/lint.py)). [`style_lint.py`](pipeline/style_lint.py) counts sentences that break the writing rules, and [`style_rewrite.py`](pipeline/style_rewrite.py) rewrote the existing ones.

## What stays out of this repo

The hourly job commits with `git add -A`, so two things decide what can become public:

- [`.gitignore`](.gitignore) keeps the machine's local files out: environments, caches, logs, run state, the search and graph indexes, an old archive and a local web app.
- [`scripts/check_public.py`](scripts/check_public.py) runs before every commit and every push (the hooks in [`.githooks/`](.githooks/)) and again in GitHub Actions. It blocks those local paths, files over 1 MB, key-like strings anywhere, and, in code and docs, home paths, host names, private IP addresses and email addresses. When it blocks a commit, the hourly job skips its runs until someone fixes the file.

Archived articles sometimes quote example keys. `kg.py add-source` blanks key-like strings when it writes a source, and the renderer blanks them again as a backstop.

## Credit for sources

Each page under Raw Sources is a plain-text copy of someone else's work, kept so the notes can be checked against what the source actually says. The top of each page names the author(s), title, publication, date and original URL. Images, scripts and embedded media are removed. All rights stay with the original authors, so please read and cite the originals. If you are an author and want your piece taken down, open an issue.

The notes are written by an agent, not by me, so treat them as leads to check rather than settled claims.

## Build

The site is built with [Quartz](https://quartz.jzhao.xyz) v4.5.2, set up the same way as [kenx-gxp-conference-east-2026](https://github.com/ericmjl/kenx-gxp-conference-east-2026). `.github/workflows/deploy.yml` runs the public-content check, renders the notes into Quartz's content folder with `scripts/render_site.py --no-llm` (author credits come from `site/credits.json`, so the build calls no model), builds, runs `site/verify_build.py` and deploys to GitHub Pages. Pull requests get the same check and build, without the deploy.
