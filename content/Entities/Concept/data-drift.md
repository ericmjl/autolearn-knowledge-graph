---
title: "Data drift"
---

Data drift is a shift in input distributions, or covariate shift, that responds to statistical distribution tests.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]] — "Input distributions shift (data drift)"
- [[Source Notes/notes-on-evaluation-drift|Notes on: Evaluation drift]] — "Model drift and data drift are changes in inputs or behavior; evaluation drift is the change in validity of the measurement"
- [[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]] — "Data drift (covariate shift) responds to statistical distribution tests"

## Relations

- contrasts with [[Entities/Concept/concept-drift|Concept drift]] — "Data drift (covariate shift) responds to statistical distribution tests, concept drift (relationship between inputs and outputs changed) requires monitoring prediction outcomes against ground truth, and feature/schema drift is best caught by pipeline validation." ([[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]])
- part of [[Entities/Concept/drift|drift]] — "Drift is not a glitch. Input distributions shift (data drift), the inputs-to-outputs relationship shifts (concept drift), and schemas shift (feature drift)" ([[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]])
- contrasts with [[Entities/Concept/evaluation-drift|evaluation drift]] — "It distinguishes evaluation drift from data drift and model drift" ([[Source Notes/notes-on-evaluation-drift|Notes on: Evaluation drift]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
