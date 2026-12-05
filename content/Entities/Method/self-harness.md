---
title: "Self-Harness"
---

Self-Harness is a method that runs a propose-evaluate-accept loop over harness candidates: it clusters failures into verifier-grounded patterns, proposes bounded edits, and accepts only candidates with no regression on held-in and held-out splits, improving held-out pass rates.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]] — "Self-Harness and RRSI recover failures in 13.3% and 11.5% of paired executions but regress in 13.0% and 11.2%, netting 0.3 points."
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "Self-Harness runs a propose-evaluate-accept loop"
- [[Source Notes/notes-on-harness-engineering-for-self-improvement|Notes on: Harness Engineering for Self-Improvement]] — "Self-Harness clusters failures into verifier-grounded failure patterns"

## Relations

- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "Self-Harness learns model-specific harness instructions that target different weaknesses of different base models and improves held-out pass rates on Terminal-Bench-2" ([[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
