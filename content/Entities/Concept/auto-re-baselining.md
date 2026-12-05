---
title: "auto re-baselining"
---

Auto re-baselining is an anti-pattern that refreshes baselines automatically, letting drift become the new normal instead of waiting for a deliberately validated known-good release.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "Auto re-baselining is the one anti-pattern that breaks the loop"
- [[Source Notes/notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Notes on: Part 2: Evals as a deployment gate — and how to know when they drift]] — "auto re-baselining launders drift into the new normal"

## Relations

- contrasts with [[Entities/Concept/baselines|baselines]] — "Auto re-baselining is the one anti-pattern that breaks the loop: it lets drift become the new normal, so baselines refresh only when a release is deliberately validated as known-good." ([[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
