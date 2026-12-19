---
type: "source-note"
title: "Notes on: GitHub - salehsquared/autocontext"
raw: "github-salehsquared-autocontext"
url: "https://github.com/salehsquared/autocontext"
created_at: "2026-12-19T05:03:51Z"
updated_at: "2026-12-19T05:03:51Z"
---

# Notes on: GitHub - salehsquared/autocontext

- Source: [[github-salehsquared-autocontext]]
- Link: <https://github.com/salehsquared/autocontext>

## What it says

This README for the autocontext tool describes a local, git-visible routing layer for coding agents: one .context.yaml file per directory carries a summary, key architectural decisions, constraints, and routing to child directories, so an agent can read one small file and know what a directory is for instead of opening every source file. Staleness is tracked per directory with fingerprints (fresh/stale/missing), and a 4-state semantic staleness mode distinguishes cosmetic edits from API-surface changes. Token-budgeted prompt packs, typed policy rules, a tree-sitter symbol index, and opt-in active verification (tests, typecheck, lint, coverage written back into each scope's evidence block) round out the system. It is local-first and portable across tools rather than a framework or a vector database.

## Claims drawn from this source

- **Each directory gets a fingerprint with fresh, stale, and missing states.** A .context.yaml carries a content fingerprint; context status flags directories as fresh, stale (files changed), or missing, and regen --all --stale regenerates only the files whose fingerprint changed.
- **Legacy fingerprints use stat() only, never file content.** The documented design decision is that the fingerprint uses stat() only, not file content, for performance: it avoids reading every file on every status check.
- **A 4-state semantic staleness mode separates cosmetic edits from API-surface changes.** A semantic fingerprint over exports, imports, and policy facts distinguishes cosmetic edits from real interface changes; the legacy 3-state stays the default for compatibility.
- **File reads cost N times the file sizes, roughly 3x for 5 files and 5.5x for 10.** Each file read replays the whole conversation history, so an agent reading 5 files pays 1+2+3+4+5 = 15 file-reads of tokens; reading one ~25-line .context.yaml replaces that with two turns.
- **Active verification writes test, typecheck, and lint results back into each scope's evidence block.** context verify runs the configured test/typecheck/lint/coverage commands, normalizes the output, and writes the result back into each scope's evidence block; it is opt-in and never auto-runs.
- **Lean mode omits file listings, interfaces, and dependency graphs by default.** Lean files carry summary, decisions, constraints, subdirectories, internal dependencies, exports, and metadata; file listings, interfaces, and external dependencies sit behind --full, keeping a typical file to ~20-25 lines instead of ~60-80.
