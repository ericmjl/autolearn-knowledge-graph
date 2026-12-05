---
title: "Continuous evaluation"
---

Continuous evaluation is the ongoing monitoring of model behavior across drift, operating in scheduled batch, real-time, and shadow-comparison tiers.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]] — "less than half of production models carrying any continuous evaluation"
- [[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]] — "Continuous evaluation operates in three tiers."

## Relations

- has part [[Entities/Method/real-time-monitoring|real-time monitoring]] — "Continuous evaluation operates in three tiers. Scheduled batch evaluation on a weekly or biweekly cadence compares against last week's performance with threshold alerts, real-time monitoring tracks predictions, latency and confidence scores on every inference, and shadow model comparison runs champion-challenger without exposing users." ([[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]])
- has part [[Entities/Method/scheduled-batch-evaluation|scheduled batch evaluation]] — "Continuous evaluation operates in three tiers. Scheduled batch evaluation on a weekly or biweekly cadence compares against last week's performance with threshold alerts, real-time monitoring tracks predictions, latency and confidence scores on every inference, and shadow model comparison runs champion-challenger without exposing users." ([[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]])
- has part [[Entities/Method/shadow-model-comparison|shadow model comparison]] — "Continuous evaluation operates in three tiers. Scheduled batch evaluation on a weekly or biweekly cadence compares against last week's performance with threshold alerts, real-time monitoring tracks predictions, latency and confidence scores on every inference, and shadow model comparison runs champion-challenger without exposing users." ([[Source Notes/notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|Notes on: GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
