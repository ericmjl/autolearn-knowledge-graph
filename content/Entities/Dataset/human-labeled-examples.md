---
title: "human-labeled examples"
---

Human-labeled examples are examples used to calibrate or validate an LLM judge, with validation typically against 50-100 examples.

**Type:** Dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-building-a-golden-eval-dataset-from-production-traffic|Notes on: Building a Golden Eval Dataset from Production Traffic]] — "calibrate the judge against human-labeled examples"
- [[Source Notes/notes-on-llm-judge-bias-and-reliability-learnixo|Notes on: LLM Judge Bias and Reliability \| Learnixo]] — "validation against 50-100 human-labeled examples"

## Relations

- depended on by [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "LLM judges need calibration and seed robustness. Binary criteria and a no-prose instruction keep judge output parseable; one study found inter-rater reliability between judges ranging from 0.167 to 1.00 across random-seed replications, so calibrate the judge against human-labeled examples" ([[Source Notes/notes-on-building-a-golden-eval-dataset-from-production-traffic|Notes on: Building a Golden Eval Dataset from Production Traffic]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
