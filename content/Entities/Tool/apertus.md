---
title: "Apertus"
---

Apertus is an open model evaluated with Llama in token-level alarm experiments, where frozen linear probes on its activations warn before the onset on most degenerate loops.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]] — "Frozen linear probes on activations warn before the onset on most loops of two open models, Apertus and Llama"
- [[Evergreen Notes/response-level-metrics-cannot-tell-which-probes-warn-early|Response-level metrics cannot tell which probes warn early]] — "Frozen linear probes on Apertus and Llama fire before the onset on most degenerate loops"

## Relations

- contrasts with [[Entities/Tool/mistral|Mistral]] — "Frozen linear probes on activations warn before the onset on most loops of two open models, Apertus and Llama, while on Mistral they fire mostly after the onset." ([[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]])
- contrasts with [[Entities/Tool/mistral|Mistral]] — "Frozen linear probes on Apertus and Llama fire before the onset on most degenerate loops, with median first alarms 137 to 232 tokens ahead, while on Mistral they mostly fire after the onset and work better as detectors" ([[Evergreen Notes/response-level-metrics-cannot-tell-which-probes-warn-early|Response-level metrics cannot tell which probes warn early]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
