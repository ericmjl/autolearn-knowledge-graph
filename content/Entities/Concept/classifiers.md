---
title: "classifiers"
---

Classifiers are decision components that sort or route inputs, such as sending easy model calls to a cheap model and escalating hard ones; they read the same environment as the agent and are not containment.

**Type:** Concept  
**Also called:** classifier  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]] — "the safety-sandbox note shows that classifiers read the same environment the agent does, so they fail on the same inputs, while egress control binds the network to a fixed destination list"
- [[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]] — "classifiers stay enabled for the record without being mistaken for containment"
- [[Evergreen Notes/model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]] — "The mechanism is a per-request classifier that sends easy calls to a cheap model and escalates hard ones"
- [[Source Notes/notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|Notes on: AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders]] — "A classifier is trained against a specific roster of models"
- [[Source Notes/notes-on-detecting-and-preventing-distillation-attacks|Notes on: Detecting and preventing distillation attacks]] — "Anthropic builds classifiers and behavioral fingerprinting systems to identify distillation patterns in API traffic"

## Relations

- contrasts with [[Entities/Concept/containment|containment]] — "classifiers stay enabled for the record without being mistaken for containment" ([[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]])
- contrasts with [[Entities/Concept/egress-control|egress control]] — "the safety-sandbox note shows that classifiers read the same environment the agent does, so they fail on the same inputs, while egress control binds the network to a fixed destination list" ([[Evergreen Notes/egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]])
- contrasts with [[Entities/Method/confidence-escalation|confidence escalation]] — "A classifier is trained against a specific roster of models and its calibration goes stale silently when either the cheap or frontier tier is swapped, the same way it goes stale under traffic drift; confidence escalation does not care which model produced the candidate answer because every model in the roster generates its own confidence signal per request." ([[Source Notes/notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|Notes on: AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
