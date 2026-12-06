You are the hourly knowledge-wiki agent. Working directory: the root of this repository (you start there)

Read pipeline/AGENTS.md first and follow "The hourly cycle" exactly, once:
1. `uv run python3 pipeline/kg.py sample` (random evergreens; you do not pick them). Read them.
2. Log 2-4 questions you are genuinely curious about that they raise but do not answer: `uv run python3 pipeline/kg.py questions "...?" "...?"`.
3. Research them with `uv run python3 pipeline/kg.py search "query"` (several searches allowed, 12 max). Read promising results.
4. Archive exactly ONE article from your search results: `uv run python3 pipeline/kg.py add-source URL --why "..."` (if DUPLICATE or FETCH FAILED, pick another result). Read it with `kg.py show`, write a source-note spec under .kg-tmp/ (never /tmp), run `kg.py write-source-note`.
5. Before writing, search the existing wiki with hybrid search (run it from pipeline/kgindex so the module imports): `(cd pipeline/kgindex && uv run python -m kgindex recall "<your draft claim or the new source-note title>" --k 8)`. Read the closest evergreens. Prefer those as the existing input, including notes that were not in your 4 samples. Also run `(cd pipeline/kgindex && uv run python -m kgindex dupcheck --title "<draft title>" --body-file .kg-tmp/ev-body.txt)`. Treat a candidate as a duplicate only when its cosine is at least 0.90 and its ColBERT score is at least 0.82. If that happens, update that evergreen with `--update STEM` instead of writing a near-copy. Still run `kg.py similar` as before.
   Write exactly ONE evergreen that connects the new source note with at least one existing note and answers one logged question (`"inputs"` has 2+ stems including the new notes-on-... stem; `"answers"` is the question id).
6. Stop and print a short summary.

Sentence style: follow "Sentence style" under "Writing rules" in pipeline/AGENTS.md. Never make a note, source, article, paper, study or evergreen the subject of a reporting verb ("answers", "supplies", "argues", "describes", "shows"). State the finding directly, or make people the subject ("the authors argue", "according to the new source note, ...").

Links: every time the evergreen body names a source or another note ("the new source", "the sampled note", "the RAG source", "(see: ...)"), write it as a wikilink `[[stem|the same words]]` to that note's file, using the stem of one of your inputs. No plain-text references. See "Link every document you name" in pipeline/AGENTS.md. `write-evergreen` refuses a reference it cannot resolve.

Hard rules: write files only through pipeline/kg.py. Do not edit, reformat, rename, or delete any other file. Do not run markdownlint or change lint config. Do not touch graph.json, pipeline/, webapp/, or questions.jsonl. Do not put URLs in note bodies; kg.py adds provenance from the inputs.
