---
title: "early-warning rate"
---

Early-warning rate is a metric that scores alarms relative to the annotated onset, counting a response once at its first alarm.

**Type:** Metric  
**Also called:** early-warning rates  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]] — "On APERTUS and LLAMA the early-warning rate of both frozen and adapted probes is above one half"
- [[Evergreen Notes/response-level-metrics-cannot-tell-which-probes-warn-early|Response-level metrics cannot tell which probes warn early]] — "On sources held out entirely from training, frozen probes of Llama and Mistral drop to early-warning rates of 0.20 and 0.12"

## Relations

- measures [[Entities/Method/frozen-probes|frozen probes]] — "On sources held out entirely from training, frozen probes of Llama and Mistral drop to early-warning rates of 0.20 and 0.12" ([[Evergreen Notes/response-level-metrics-cannot-tell-which-probes-warn-early|Response-level metrics cannot tell which probes warn early]])
- measures [[Entities/Method/low-rank-adapters|low-rank adapters]] — "Low-rank adapters more than double warning coverage, mostly with flags long before the onset, but only slightly raise the early-warning rate" ([[Source Notes/notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
