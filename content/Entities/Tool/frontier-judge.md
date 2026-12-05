---
title: "Frontier judge"
---

Frontier judges are evaluation judges for agent runs; they cannot reliably locate the first mistake and are biased toward over- or under-flagging at the detection level.

**Type:** Tool  
**Also called:** Frontier judges  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "Frontier judges cannot locate the first mistake"
- [[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]] — "scores and protects traffic at a fraction of the cost of a frontier judge"

## Relations

- improved on by [[Entities/Tool/4b-verifier|4B verifier]] — "Frontier judges cannot locate the first mistake, with no model exceeding roughly a third exact match (7.2% to 26.8% on software engineering, 22.7% to 32.3% on computer use), and every judge is biased toward over- or under-flagging at the detection level. A small 4B verifier trained on human-labeled first-mistake annotations beats those judges" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- improved on by [[Entities/Tool/eval-g1|Eval-G1]] — "Eval-G1, a purpose-built small language model, scores and protects traffic at a fraction of the cost of a frontier judge" ([[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
