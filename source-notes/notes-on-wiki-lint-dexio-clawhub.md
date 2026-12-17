---
type: "source-note"
title: "Notes on: Wiki Lint (Dexio) — ClawHub"
raw: "wiki-lint-dexio-clawhub"
url: "https://clawhub.ai/dexio/dexio-wiki-lint"
created_at: "2026-12-17T14:02:51Z"
updated_at: "2026-12-17T14:02:51Z"
---

# Notes on: Wiki Lint (Dexio) — ClawHub

- Source: [[wiki-lint-dexio-clawhub]]
- Link: <https://clawhub.ai/dexio/dexio-wiki-lint>

## What it says

Dexio's Wiki Lint skill lints an agent-kept wiki mechanically so fixes can be deliberate. Markdown-folder checks flag broken links, credential-shaped strings, frontmatter gaps, orphaned and unreferenced pages, stale pages, long pages, and duplicate titles, with exit 1 on a broken link or possible secret so the same command works as a pre-commit hook or CI step. Only broken links and secret-shaped strings are defects; everything else needs a judgment call, and fixes are ordered secrets, links, frontmatter, orphans, long pages, and duplicate titles, with stale pages and long pages treated as hints that need a human decision rather than an automatic fix.

## Claims drawn from this source

- **Only broken links and credential-shaped strings are defects.** Everything else in the report is information that needs a judgment call, not an automatic fix; exit status 1 means at least one broken link or possible secret.
- **The lint checker covers seven categories.** Links that point at pages that were renamed or never written, new pages nobody links to, summaries that fall behind the pages they summarize, and pages that grow until nobody reads them, plus frontmatter problems and duplicate titles.
- **Stale pages need a human recheck, not a banner.** 'Unchanged for N days while pages it links to changed' is a hint, not a verdict; the page must be reread against newer pages and the original sources, and a page past its own stale_after date must be rechecked before anyone relies on it.
- **Long pages hide contradictions.** Long pages are where contradictions hide, because nobody rereads the whole thing before appending; split past about 200 lines.
- **Secrets are reported by type, never by value.** The report shows where and what kind, never the value; the value must be rotated and the credential should be replaced with where it lives.
- **A scheduled weekly check beats pre-commit alone.** A pre-commit hook or CI step automates the mechanical parts, but a scheduled agent run is better for the judgment calls: run the check weekly, fix broken links and frontmatter, and report orphans, stale pages and long pages to a person rather than deleting anything.
