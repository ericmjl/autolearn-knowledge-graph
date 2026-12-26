# Knowledge wiki: operating manual for the hourly agent

This folder is a knowledge wiki about building with LLM agents (agentic engineering and agentic
data science). It follows the layout of Eric's Learn Anything knowledge bases (the four pillars
from "Four pillars are all my Obsidian knowledge wiki needs"), plus one rule of Eric's:
**an Evergreen Note is a synthesis of two or more notes or sources. It is never a restatement of
one source.**

## The parts (every folder is flat)

| Part | Where | What it holds |
| --- | --- | --- |
| Front page | `Index.md` | Links to the MOCs. Nothing else. |
| MOCs | `MOCs/*.md` | One map of content per theme: `## Sources`, `## Notes`, `## Open questions`. |
| Raw sources | `raw/*.md` | One file per original source: frontmatter, four lines, then the captured text. The file is the source, not a summary. |
| Source notes | `source-notes/notes-on-<raw stem>.md` | What ONE source says: a short summary and the claims drawn from it. |
| Evergreens | `evergreen/*.md` | Agent synthesis notes. Each combines 2+ inputs (source notes and/or other evergreens). |

Reading order: front page, then a MOC, then an evergreen, then its source notes, then the raw source.
A raw source never links to an evergreen. Evergreens link to their inputs under
`## Where it comes from` (source notes) and `## What this builds on` (other evergreens).
`knowledge-graph/data/graph.json` is generated from these folders by the sync step. Never edit it by hand.

## How to run anything

- Never call `python3` directly. Use `uv run python3 <script>` from the project root.
- **All writes go through `pipeline/kg.py`.** Do not create, edit, rename, or delete files under
  `raw/`, `source-notes/`, `evergreen/`, `MOCs/`, or `Index.md` with the edit/write tools or shell.
- Never touch: `.markdownlint.json`, `pipeline/`, `webapp/`, `knowledge-graph/schema/`,
  `pyproject.toml`, `uv.lock`, this file. Never run markdownlint with `--fix` and never reformat
  notes you are not creating or updating in this run.
- Never delete a note. If you think a note is wrong, say so in your final message; do not change it.

`kg.py` commands:

| Command | What it does |
| --- | --- |
| `uv run python3 pipeline/kg.py status` | Counts of raw sources, source notes, evergreens, MOCs. |
| `uv run python3 pipeline/kg.py sample` | Picks 4 random evergreens with a real RNG and prints them. Starts this run's log. Read them. |
| `uv run python3 pipeline/kg.py questions "Q1?" "Q2?" "Q3?"` | Logs the questions those notes raise but do not answer (2-4, each ending in `?`). Prints their ids. |
| `uv run python3 pipeline/kg.py search "query"` | Web search through the local SearXNG. Returns real URLs, titles, and snippets; flags URLs already in `raw/`. Up to 12 searches per run. Retries and fallback engines are built in. |
| `uv run python3 pipeline/kg.py add-source URL --why "..."` | Fetches ONE source that appeared in this run's search results, dedupes by URL hash, writes `raw/<stem>.md`. Exit 3 = already have it; exit 4 = fetch failed or too thin; exit 6 = URL not from a search result; exit 7 = a source was already added this run. |
| `uv run python3 pipeline/kg.py show STEM` | Prints a raw source, source note, or evergreen. |
| `uv run python3 pipeline/kg.py similar --title "..." --body-file .kg-tmp/x.txt` | Duplicate check against every evergreen title and body. |
| `uv run python3 pipeline/kg.py write-source-note .kg-tmp/sn.json` | Writes `source-notes/notes-on-<raw>.md` and links it from the right MOC(s). |
| `uv run python3 pipeline/kg.py write-evergreen .kg-tmp/ev.json [--update STEM]` | Creates an evergreen, or updates an existing one. Refuses fewer than 2 inputs and refuses near-duplicates (score >= 0.92). |

Spec files are JSON you write under `.kg-tmp/` in the project root (it is git-ignored; never use `/tmp`, which the scheduler blocks):

```json
{"raw": "<raw stem>",
 "summary": "One paragraph on what this source argues, in plain words.",
 "claims": [{"claim": "Short claim phrase", "detail": "One or two sentences from the source."}]}
```

```json
{"title": "Short claim phrase", "body": "2-4 paragraphs of prose.",
 "inputs": ["notes-on-<new raw stem>", "<existing evergreen stem or notes-on-... stem>"],
 "answers": 0}
```

`answers` is the id of the logged question this evergreen answers. `provenance_urls` are filled in
by `kg.py` from the inputs. Do not put URLs in the body.

## The hourly cycle (do exactly this, once)

1. **Sample.** `kg.py sample`. It picks 4 random evergreens; you do not choose them. Read all of them
   (use `kg.py show` on their inputs if you need more).
2. **Ask.** Write 2-4 questions you are genuinely curious about that these notes raise but do not
   answer: a gap, a tension between two notes, a "does this still hold when...". Log them with
   `kg.py questions "...?" "...?"`. Questions must be specific enough to research.
3. **Research.** Run `kg.py search "..."` for your questions (several searches are fine; 12 max).
   Read the snippets, and `webfetch` promising pages if you need to judge them. Prefer primary,
   substantive articles (engineering posts, papers, careful essays) over listicles and vendor pages.
   Skip results marked `already_in_raw`.
4. **Archive ONE article.** `kg.py add-source URL --why "<which question it answers>"` with a URL
   from your search results. If it says DUPLICATE or FETCH FAILED, pick another result. Exactly one
   source per run. Then `kg.py show <raw stem>`, write a source-note spec in `.kg-tmp/` (a summary and
   3-8 claims taken from the source text), and run `kg.py write-source-note`.
5. **Synthesize ONE evergreen.** It connects the new source note with at least one existing note
   and answers one of your logged questions (`"answers": id`).
   - Before writing, run hybrid search over the wiki:
     `(cd pipeline/kgindex && uv run python -m kgindex recall "<draft claim>" --k 8)`.
     Choose the existing input from that list when it fits, not only from the 4 sampled evergreens.
   - Run `(cd pipeline/kgindex && uv run python -m kgindex dupcheck --title "<draft title>" --body-file .kg-tmp/ev-body.txt)`.
     A candidate is a duplicate only if cosine >= 0.90 and ColBERT >= 0.82 (see `pipeline/kgindex/eval/dup-gate.md`).
     If so, update that evergreen instead of creating a near-copy.
   - Also run `kg.py similar` with your draft title and body.
   - If the verdict is DUPLICATE (or RELATED and it is the same idea), **update that evergreen**:
     `write-evergreen .kg-tmp/ev.json --update <stem>` with the new source note added to `inputs`.
     Do not create a near-copy.
   - Otherwise create a new evergreen whose `inputs` are the new source note plus the existing note(s).
6. Stop. The wrapper runs the guard, the graph sync, and a local git commit after you finish.
   Finish with a short summary: sampled notes, questions, the source added, the evergreen and the
   question it answers.

## Writing rules

Evergreen notes (synthesis):
- **Title** is a short complete claim (max ~12 words), sentence case. Banned: "How X relates to Y",
  "X x Y", questions, titles naming a paper or author, anything about note-taking or evergreen notes.
- **Body**: first sentence states the claim. Then the mechanism (why it is true). Then the evidence,
  naming which input says what. The synthesis must say something none of the inputs says alone.
- No headings in the body, no boilerplate ("This note explores..."), no invented numbers or quotes.

Source notes: only what that one source says. Claims are phrased as claims; details come from the source text.

### Link every document you name (evergreen bodies)

Whenever the prose names a source or another note, write it as a wikilink to that note's file. Keep the words you
would have written as the link text: `[[stem|the RAG-eval source]]`. The stem is the file name without `.md`: the
`notes-on-...` stem for a source, the evergreen's own stem for an evergreen. Link only to notes that exist: your
`inputs`, or notes you found with `recall` or `kg.py show`. Plain-text references are not allowed.

| Before | After |
| --- | --- |
| According to the RAG-eval source, offline evaluation runs against a frozen set. | According to [[notes-on-monitoring-rag-quality-in-production-rag-eval\|the RAG-eval source]], offline evaluation runs against a frozen set. |
| The sampled drift note says the canary is the instrument. | [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes\|The sampled drift note]] says the canary is the instrument. |
| ...settles drift in minutes (see: a frozen canary settles model drift apart from input drift in minutes). | ...settles drift in minutes (see: [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes\|a frozen canary settles model drift apart from input drift in minutes]]). |

This also applies to "the new source", "the sampled note", "the existing note", "the X source", "the X note", "the X
paper" and every `(see: ...)`. (The table escapes the pipe as `\|`; in a note body write a plain `|`.) The
`write-evergreen` command links the references it can resolve from your `inputs`, and it refuses a body with a
reference it cannot resolve: add the link, or reword the sentence so it no longer names the document. A wikilink is
not a URL, so the "no URLs in the body" rule stands. `uv run python3 pipeline/note_links.py check` lists broken links
and bare references across the wiki.

### Sentence style (every note you write: source-note summaries, claims, evergreen titles and bodies)

Eric finds sentences like "The new source answers the audit question directly" hard to read. Avoid that style.

- **Never make a document the subject of a reporting verb.** A note, source, source note, article, paper,
  study, report, evergreen, or synthesis must not be the grammatical subject of "answers", "supplies",
  "argues", "describes", "shows", "says", "covers", "adds", "agrees", "warns", "insists", "explains", or any
  similar verb. Swapping in a softer verb doesn't fix it: "The sampled evergreen describes that..." is as
  hard to read as "The sampled evergreen argues that...". Do one of these instead:
  1. **State the finding directly**, as a plain statement. When the reader needs to know where it comes
     from, put "According to [[stem|the X]]," or "In [[stem|the X]]," in front (the document is then the object of a
     preposition, not the subject).
  2. **Say where it comes from**: "The mechanics come from [[notes-on-mlflow|the MLflow source]]." (not "The MLflow source
     supplies the mechanics.")
  3. **Make people the subject**: "the authors", "the researchers", "the team", "the author", or Eric.
     "The authors of the new source address the audit question directly."
- **Unpack stacked nouns.** Three or more nouns in a row are hard to parse. Use "of", "for", or a short
  clause: "the routing audit trail re-verification requirement" becomes "the requirement to re-verify the
  audit trail for routing".
- **Keep the optional "that".** Write "the gate that the team set", not "the gate the team set".
- **Use ordinary words.** Don't coin labels or jargon ("the ledger says", "the trust tax") unless the
  source itself uses the term and you explain it.
- Before you save a note, reread each sentence and rewrite any that breaks one of these rules. Keep the
  claims the same; only change how they are worded.

Before and after:

| Before | After |
| --- | --- |
| The new source answers the audit question directly. | The authors of the new source address the audit question directly. |
| The new source note supplies the maintenance discipline: staleness arrives as traffic, system, knowledge, policy, label, saturation, and contamination drift. | According to the new source note, staleness arrives as traffic, system, knowledge, policy, label, saturation, and contamination drift. |
| The sampled evergreen argues that the internal gate is the only thing that turns a public benchmark headline into signal. | The internal gate is the only thing that turns a public benchmark headline into signal. |
| The grader note supplies the missing decision layer: gains write themselves into the baseline. | The missing decision layer comes from the grader note: gains write themselves into the baseline. |
| The article argues that pure vector search is not enough for production retrieval. | The author argues that pure vector search is not enough for production retrieval. |

Domain: agent design patterns, context/memory/tools/MCP, token economics, evals and quality,
agent security, retrieval, agentic data science, loop engineering. Not in scope: note-taking
methods, PKM tools, generic software engineering without an agent angle.

## What the guard enforces after every run

`pipeline/hourly_job.sh` runs `kg.py guard`. It moves off-scope new files to `~/kg-quarantine/`,
reverts edits and deletions outside the allowed paths, keeps at most one new raw source, reverts
mass edits (more than 3 existing evergreens), and rejects evergreens without 2+ existing inputs.
The run fails unless it sampled notes, logged questions, ran at least one search, added exactly one
raw source (from a search result), wrote its source note, and wrote an evergreen that has the new
source note among 2+ inputs and answers a logged question. The sample, questions, and searches are
copied into `knowledge-graph/data/run-log.jsonl` for audit.

Status keys in evergreen frontmatter (`status`, `status_reason`, `status_at`, `superseded_by`,
`disputed_with`, `refutation_status`, `last_checked_at`) belong to the nightly lint. The guard reverts
any change you make to them. It also drops typed `links` that fail validation (see ontology.md).
After the guard, the run log gets a `shadow` entry from `pipeline/kgindex` (hybrid search). The agent is now told to run that search before writing; the shadow entry itself still only logs.
It never changes whether the run passes.

## Questions

`questions.jsonl` holds questions from the web app. Answering them is not part of the hourly
cycle any more. Leave the file alone.

## Web app

`webapp/server.py` (user service `kg-webapp`, port 8765) reads `graph.json` and the note folders.

## Agent Rules

- `kg.py search` already retries with backoff and falls back to engines known to work from this box. If it still prints `"results": []`, reword the query (shorter, fewer quoted terms) rather than repeating it. If every search in the run is empty, stop and say search is down: the guard records that as a skipped run, not a failed one.
- kgindex recall output can be truncated by the tool's output limit (top of the list lost); redirect recall to a file and read it, or use a smaller --k, instead of re-running the command to capture the head
- Load the kg-kgindex-invocation skill before the first kgindex recall/dupcheck in an hourly-cycle run, not only after the --body-file failure; set a 600000ms+ Bash timeout for that first call, and do not re-run after a timeout
- In autolearn-knowledge-graph hourly cycle, never webfetch to judge or choose between candidate sources before kg.py add-source; judge from the kg.py search snippet and commit immediately. Webfetching to compare candidates is the documented recurring failure mode.
- In the hourly knowledge-wiki cycle, never narrate planning across multiple paragraphs in any phase (candidate-selection, drafting, gate-check, synthesis) without a tool call in the same turn; execute the next step immediately (load kg-add-source first, then kg.py add-source or the gate command) and report.
- Load the kg-add-source skill as the very first action of the run (before kg.py sample and searches), not at the add-source gate
- In the autolearn-knowledge-graph hourly cycle, load the kg-add-source skill as the first action of the run - before kg.py sample, searches, candidate weighing, or webfetch
- Load the kg-add-source skill as the VERY FIRST action of the run (before any prose, sample, searches, or candidate reads), and execute kg.py add-source in the same turn once a candidate is chosen from the snippet - no greps, no run.json re-reads, no candidate-selection narration.
- Do not draft the settled evergreen title/body before the kgindex recall/dupcheck gates; draft a minimal candidate, gate it, then settle and re-run gates on the final text
- Never invoke kg.py commands in parallel; run them sequentially — .kg-tmp/run.json is read-modify-write, so parallel searches lose updates and clobber recorded search results
- In the autolearn-knowledge-graph hourly cycle, load the kg-kgindex-invocation skill as the very first action of the run (before kg.py sample and searches), not at the recall/dupcheck gate
- Same-paper different-article triage: a blog/secondary article covering an arXiv paper already captured in raw/ is NOT automatically a duplicate. After add-source, read the raw file and compare against the existing source note/evergreen on that paper. If the new article adds a distinct named mechanism or synthesis the primary does not name (e.g. meta-agent escalation from advisory prose to runtime enforcement via turn-budget trackers and finalization gates), keep it: new source note + new evergreen. If it only restates the paper's claims, treat as a duplicate: update the existing evergreen (write-evergreen --update, add the new source note) and do not create a near-copy. The triage happens at evergreen-drafting time, not pre-add; pre-add coverage greps are banned by the 2026-12-18 doctrine.

## Workflow

- When the user interrupts with 'Take action now', stop narrating and execute tool calls in the same turn
- In the autolearn-knowledge-graph hourly cycle, when the user interrupts mid-cycle with 'Take action now', stop narrating and execute the pending tool call (or file write) in the same turn instead of writing more prose
