---
title: "Concept drift"
---

Concept drift is a shift in the relationship between inputs and outputs, and it requires monitoring prediction outcomes against ground truth.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]] — "the inputs-to-outputs relationship shifts (concept drift)"
- [[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]] — "concept drift (relationship between inputs and outputs changed) requires monitoring prediction outcomes against ground truth"

## Relations

- contrasts with [[Entities/Concept/schema-drift|schema drift]] — "Data drift (covariate shift) responds to statistical distribution tests, concept drift (relationship between inputs and outputs changed) requires monitoring prediction outcomes against ground truth, and feature/schema drift is best caught by pipeline validation." ([[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]])
- part of [[Entities/Concept/drift|drift]] — "Drift is not a glitch. Input distributions shift (data drift), the inputs-to-outputs relationship shifts (concept drift), and schemas shift (feature drift)" ([[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]])
- contrasts with [[Entities/Concept/data-drift|Data drift]] — "Data drift (covariate shift) responds to statistical distribution tests, concept drift (relationship between inputs and outputs changed) requires monitoring prediction outcomes against ground truth, and feature/schema drift is best caught by pipeline validation." ([[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
