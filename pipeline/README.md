# Pipeline source

This folder is a snapshot of the code that runs the loop behind the wiki: the hourly job, the prompts, search, the guard, the entity layer, definitions, lint and publish. The pipeline runs on a private machine, inside a working wiki repo that also holds the raw notes, caches, logs and state. Only the files listed in [`scripts/pipeline_allowlist.txt`](../scripts/pipeline_allowlist.txt) are published, so this folder shows how the loop works but isn't runnable from a clone of this repo alone.

The copy is refreshed every hour by `scripts/sync_pipeline.py`. It copies the allowlisted files, replaces home paths, email addresses and loopback addresses with generic ones, and scans the result for credentials, host names and private addresses. When the scan finds anything, it skips the copy and leaves the previous snapshot in place, and the notes still publish.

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
| [`publish_site.sh`](publish_site.sh) | Copies the published folders and this snapshot into the site repo and pushes it. |
| [`opencode.provider.example.json`](opencode.provider.example.json) | The opencode provider entry for Inkling, without credentials. |

## What the pipeline needs

- **Inkling 2 Mini** behind an OpenAI-compatible endpoint, at `http://localhost:8101/v1` by default (`INKLING_URL` overrides it in `style_rewrite.py`). The hourly agent reaches it through [opencode](https://opencode.ai) with the provider entry above. The entity, definition and lint code call it directly.
- **SearXNG** on `http://localhost:8080` for web search (set in `kg_lib.py`).
- **uv** to run the Python code. Each folder with a `pyproject.toml` is its own uv project.
- **Environment variables**, all optional: `KG_BASE` (the wiki repo, default `~/autolearn-knowledge-graph`), `KG_CACHE` (default `~/.cache/kg-wiki`), `KG_ENTITIES_DIR`, `KG_ENTITY_LADYBUG_DIR`, `KG_EMBED_MODEL`, `KG_GRAPH_BACKEND`, `KG_LADYBUG_DIR`, `KG_SHADOW` and `KG_TORCH_THREADS`.
- **A wiki repo** with the folders `evergreen/`, `source-notes/`, `raw/` and `MOCs/`. This repo's `content/` folder has the published notes in the same shape.

[llamabot](https://github.com/ericmjl/llamabot) (`llamabot[graph]==0.19.21`) is the storage layer only: the LanceDB doc store and the Ladybug graph store. It doesn't write notes.
