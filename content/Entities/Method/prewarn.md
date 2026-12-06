---
title: "PREWARN"
---

PREWARN is a protocol that fixes each monitor's threshold on validation data at the error rate the deployment will use, then scores its alarms relative to the annotated onset.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]] — "The paper proposes PREWARN, a protocol that fixes each monitor's threshold on validation data at an error rate the deployment will use"

## Relations

- depends on [[Entities/Concept/onset|onset]] — "PREWARN fixes the threshold on validation data at a chosen error rate (for degeneration, the false-alarm budget), runs the monitor, and scores alarms relative to the annotated onset" ([[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]])
- contrasts with [[Entities/Metric/auroc|AUROC]] — "Response-level metrics like AUROC and best accuracy saturate on this failure, because they score a response by its highest token score wherever it lies. The paper proposes PREWARN" ([[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
