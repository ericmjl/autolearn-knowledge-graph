---
title: "agent evals"
---

Agent evals evaluate the harness and the model together rather than the model in isolation; they are built from traces by reviewing failures, deriving a taxonomy, calibrating judges, and turning confirmed failures into a regression suite.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-demystifying-evals-for-ai-agents|Notes on: Demystifying evals for AI agents]] — "Agent evals evaluate the harness and the model together, not the model in isolation."
- [[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]] — "Arize's tutorial builds agent evals from traces as a closed loop."

## Relations

- has part [[Entities/Concept/regression-suite|regression suite]] — "Arize's tutorial builds agent evals from traces as a closed loop. It starts with manual trace review and open/axial coding to derive a failure taxonomy, covers the capability-versus-regression split, calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage, and turns confirmed failures into a regression suite." ([[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]])
- has part [[Entities/Method/trace-review|trace review]] — "Arize's tutorial builds agent evals from traces as a closed loop. It starts with manual trace review and open/axial coding to derive a failure taxonomy, covers the capability-versus-regression split, calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage, and turns confirmed failures into a regression suite." ([[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
