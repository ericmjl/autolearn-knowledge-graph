---
title: "HarnessOpt-Bench"
---

HarnessOpt-Bench is a benchmark for end-to-end harness optimization: an LLM optimizer with a coding harness edits a target agent's seed harness under a fixed evaluation budget, and its nominated candidate is scored by normalized gain over the pinned seed on a held-out test partition.

**Type:** Dataset  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]] — "HarnessOpt-Bench shows the same blind spot from the other side"
- [[Evergreen Notes/held-out-evaluation-gates-harness-evolution-layered-checks-only-guide-it|Held-out evaluation gates harness evolution, layered checks only guide it]] — "HarnessOpt-Bench pins this split: development feedback supports diagnosis, validation feedback supports selection, and the test partition stays inaccessible throughout search"
- [[Source Notes/notes-on-harnessopt-bench-evaluating-llms-at-harness-optimization|Notes on: HarnessOpt-Bench: Evaluating LLMs at Harness Optimization]] — "HarnessOpt-Bench is a benchmark for end-to-end harness optimization"

## Relations

- measured by [[Entities/Metric/normalized-gain|normalized gain]] — "HarnessOpt-Bench is a benchmark for end-to-end harness optimization: an LLM optimizer with a coding harness edits a target agent's seed harness under a fixed evaluation budget, and its nominated candidate is scored by normalized gain over the pinned seed on a held-out test partition that stays inaccessible throughout search." ([[Source Notes/notes-on-harnessopt-bench-evaluating-llms-at-harness-optimization|Notes on: HarnessOpt-Bench: Evaluating LLMs at Harness Optimization]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
