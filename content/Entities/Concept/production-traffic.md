---
title: "production traffic"
---

Production traffic is the real traffic a product actually serves, used to sample golden eval datasets and holdout cases rather than imagined edge cases.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]] — "Golden sets built from production traffic beat benchmarks built from imagined edge cases"
- [[Source Notes/notes-on-building-a-golden-eval-dataset-from-production-traffic|Notes on: Building a Golden Eval Dataset from Production Traffic]] — "pulling a sample of production traffic"
- [[Evergreen Notes/sealing-traffic-derived-holdouts-stops-eval-set-overfitting|Sealing traffic-derived holdouts stops eval-set overfitting]] — "cases come from production traffic, stratified with a 15% floor per meaningful query category, never uniform volume sampling"

## Relations

- contrasts with [[Entities/Dataset/synthetic-data|synthetic data]] — "Production traffic is the better foundation than synthetic data." ([[Source Notes/notes-on-building-a-golden-eval-dataset-from-production-traffic|Notes on: Building a Golden Eval Dataset from Production Traffic]])
- contrasts with [[Entities/Method/uniform-volume-sampling|uniform volume sampling]] — "cases come from production traffic, stratified with a 15% floor per meaningful query category, never uniform volume sampling" ([[Evergreen Notes/sealing-traffic-derived-holdouts-stops-eval-set-overfitting|Sealing traffic-derived holdouts stops eval-set overfitting]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
