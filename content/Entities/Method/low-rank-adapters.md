---
title: "low-rank adapters"
---

Low-rank adapters are a method trained below the probe that more than double warning coverage, mostly with flags long before the onset, while only slightly raising the early-warning rate.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]] — "Low-rank adapters more than double warning coverage, mostly with flags long before the onset"
- [[Evergreen Notes/response-level-metrics-cannot-tell-which-probes-warn-early|Response-level metrics cannot tell which probes warn early]] — "Low-rank adapters trained below the probe more than double warning coverage, mostly with flags long before the onset"

## Relations

- improves on [[Entities/Method/frozen-linear-probes|frozen linear probes]] — "Frozen linear probes on activations warn before the onset on most loops of two open models, Apertus and Llama, while on Mistral they fire mostly after the onset. Low-rank adapters more than double warning coverage" ([[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]])
- measured by [[Entities/Metric/early-warning-rate|early-warning rate]] — "Low-rank adapters more than double warning coverage, mostly with flags long before the onset, but only slightly raise the early-warning rate" ([[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]])
- measured by [[Entities/Metric/warning-coverage|warning coverage]] — "Low-rank adapters trained below the probe more than double warning coverage, mostly with flags long before the onset" ([[Evergreen Notes/response-level-metrics-cannot-tell-which-probes-warn-early|Response-level metrics cannot tell which probes warn early]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
