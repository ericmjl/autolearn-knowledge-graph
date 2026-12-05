---
title: "CI"
---

CI is the check in the eval workflow that rejects model-swap PRs whose drift card is more than 35 days old and runs golden eval sets with a refresh cadence and per-PR subsets.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/gold-set-drift-signals-re-baseline-the-eval-itself-not-just-the-model|Gold-set drift signals re-baseline the eval itself, not just the model]] — "CI rejects model-swap PRs whose card is more than 35 days old"
- [[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]] — "CI rejects any model swap PR whose drift card is more than 35 days old."
- [[Source Notes/notes-on-building-a-golden-eval-dataset-from-production-traffic|Notes on: Building a Golden Eval Dataset from Production Traffic]] — "wiring the set into CI with a refresh cadence"
- [[Source Notes/notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Notes on: Part 2: Evals as a deployment gate — and how to know when they drift]] — "a single command in CI fails the build when pass rate drops below the bar"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
