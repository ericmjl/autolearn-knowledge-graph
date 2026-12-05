---
title: "Kong flake-fixer loop"
---

The Kong flake-fixer loop is a retry pattern in which an orchestrator spawns fresh flake-fixers until the rerun streak is clean or a max attempt count is hit, then opens a PR for human review.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]] — "the Kong flake-fixer loop is the same shape in concrete form"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
