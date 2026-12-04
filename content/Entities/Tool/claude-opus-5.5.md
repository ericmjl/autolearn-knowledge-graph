---
title: "Claude Opus 5.5"
---

Claude Opus 5.5 is a model used in harness and judge experiments: it adopted the model-driven API in only 4% of tasks at a 32K budget and served as a frontier judge for escalated cases.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]] — "while Claude Opus 5.5 adopted the API in only 4% of tasks and trailed the harness baseline until the budget was large."
- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "to Claude Opus 5.5 reached 98.8% accuracy"

## Relations

- contrasts with [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] — "GPT-6.1 Sol rose from 21% to 56% on OfficeQA Pro v2, while Claude Opus 5.5 adopted the API in only 4% of tasks" ([[Evergreen Notes/compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "sending only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5 reached 98.8% accuracy" ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
