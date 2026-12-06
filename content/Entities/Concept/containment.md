---
title: "containment"
---

Containment is the architecture around an agent that keeps it from reaching live internet or leaking data, engineered as defense in depth rather than a property of the agent's tools.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/covert-channels-defeat-microvm-isolation-containment-lives-in-placement-and-monitoring|Covert channels defeat microVM isolation; containment lives in placement and monitoring]] — "containment has to be designed at the placement and monitoring layer, not inside the sandbox"
- [[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]] — "classifiers stay enabled for the record without being mistaken for containment"
- [[Source Notes/notes-on-securing-our-frontier-model-training-environment|Notes on: Securing our frontier model training environment]] — "containment must be engineered defense in depth"
- [[Evergreen Notes/safety-classifiers-fail-unattended-agents-need-a-real-sandbox|Safety classifiers fail; unattended agents need a real sandbox]] — "The durable fix is containment: run unattended coding agents in a container, VM, or OS sandbox"

## Relations

- depends on [[Entities/Concept/placement|placement]] — "containment has to be designed at the placement and monitoring layer, not inside the sandbox" ([[Evergreen Notes/covert-channels-defeat-microvm-isolation-containment-lives-in-placement-and-monitoring|Covert channels defeat microVM isolation; containment lives in placement and monitoring]])
- proposed by [[Entities/Organization/openai|OpenAI]] — "OpenAI's containment design shows the mechanism at training scale" ([[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]])
- contrasts with [[Entities/Concept/classifiers|classifiers]] — "classifiers stay enabled for the record without being mistaken for containment" ([[Evergreen Notes/live-internet-evals-need-perimeters-and-an-offline-world-not-just-a-sandbox|Live-internet evals need perimeters and an offline world, not just a sandbox]])
- contrasts with [[Entities/Concept/safety-classifiers|safety-classifiers]] — "Safety classifiers for coding agents are not containment, so unattended agents belong in a sandbox." ([[Evergreen Notes/safety-classifiers-fail-unattended-agents-need-a-real-sandbox|Safety classifiers fail; unattended agents need a real sandbox]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
