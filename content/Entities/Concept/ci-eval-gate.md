---
title: "CI eval gate"
---

A CI eval gate is a deploy-time check that fails the build when pass rate drops below a bar; it protects the moment of deploy but not later slow leaks.

**Type:** Concept  
**Also called:** CI eval gates  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "A green CI eval gate protects the moment of deploy"
- [[Evergreen Notes/eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|Eval gates at the onset seam, not end of run, catch trajectory failure]] — "Wire CI eval gates at the onset seam"

## Relations

- measured by [[Entities/Metric/constraint-violation-share|constraint-violation share]] — "Wire CI eval gates at the onset seam, measure the constraint-violation share like a metric" ([[Evergreen Notes/eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|Eval gates at the onset seam, not end of run, catch trajectory failure]])
- measured by [[Entities/Metric/pass-rate|pass rate]] — "A green CI eval gate protects the moment of deploy, and nothing after it; baselines and shadow evals catch the slow leaks the gate cannot see. The deploy-time gate fails the build when pass rate drops below a bar" ([[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
