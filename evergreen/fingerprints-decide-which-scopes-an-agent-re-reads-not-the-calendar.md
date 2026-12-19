---
type: "evergreen"
title: "Fingerprints decide which scopes an agent re-reads, not the calendar"
created_at: "2026-12-19T05:14:50Z"
updated_at: "2026-12-19T05:14:50Z"
inputs: ["notes-on-github-salehsquared-autocontext", "software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment"]
provenance_urls: ["https://github.com/salehsquared/autocontext", "https://en.wikipedia.org/wiki/Agent", "https://arxiv.org/abs/2210.03629", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How does an autonomous agent detect that its external source has gone stale, and who re-reads it?"]
---

# Fingerprints decide which scopes an agent re-reads, not the calendar

Agent synthesis

Freshness for an agent's context rides per-scope fingerprints, so the re-read decision is narrow and evidence-driven rather than scheduled. From [[software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment|software agents acting on their environment]], the environment is the only trustworthy state and freshness must live in the loop. In [[notes-on-github-salehsquared-autocontext|the autocontext source]], that loop gains an instrument: each context file carries a stat()-only fingerprint with fresh, stale, or missing state, and an agent reads one ~20-25-line file and knows which scopes to trust.

The semantic layer does the finer work. A semantic fingerprint over exports, imports, and policy facts separates cosmetic edits from API-surface changes, so a formatting-only edit keeps the fresh label while an export change flags the scope stale. A legacy 3-state mode stays the default for compat; the 4-state semantic mode is opt-in. A stale scope triggers a regen of that scope, not a re-read of the whole tree, and a lean file carries summary, decisions, constraints and subdirectory routing instead of file listings and interfaces, which live behind --full. Opening N source files costs N(N+1)/2 file-reads of tokens, roughly 3x the naive sum for five files and 5.5x for ten.

The synthesis is that the structural rule and the cheap instrument are one loop: re-read at step time, scoped by a fingerprint, touching only what changed. In [[software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment|the agents evergreen]] the loop re-reads the environment every step, but nothing bounds the re-read; in [[notes-on-github-salehsquared-autocontext|the autocontext source]] the instrument is bounded, but nothing prescribes the loop that carries it. Bound the re-read by the fingerprint: check freshness per scope on every step, regenerate only stale scopes, and treat a fresh scope as settled state until the check says otherwise. (see: [[software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment|freshness is structural and carried by the loop]])

## Where it comes from

- [[notes-on-github-salehsquared-autocontext|GitHub - salehsquared/autocontext]]

## What this builds on

- [[software-agents-are-autonomous-goal-directed-entities-acting-on-their-environment|Software agents are autonomous goal-directed entities acting on their environment]]
