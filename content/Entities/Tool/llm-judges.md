---
title: "LLM judges"
---

**Type:** Tool  
**Also called:** LLM judge  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]] — "Python evaluators can often run at 100% while LLM judges are sampled"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "recalibrate the LLM judge against the newly adjudicated sample before scaling it."

## Relations

- depends on [[Entities/Method/blinded-randomized-overlap-set|blinded randomized overlap set]] — "For subjective criteria, send a blinded randomized overlap set to multiple reviewers, track raw agreement and disagreements by class, and recalibrate the LLM judge against the newly adjudicated sample before scaling it." ([[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]])
- contrasts with [[Entities/Method/python-evaluators|Python evaluators]] — "Python evaluators can often run at 100% while LLM judges are sampled" ([[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
