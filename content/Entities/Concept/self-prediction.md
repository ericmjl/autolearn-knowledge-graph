---
title: "self-prediction"
---

Self-prediction is the mechanism by which an executing agent inspects the task, its tools, and its environment, then reports a token estimate. The estimates are cheap but noisy, weak-to-moderate in correlation, systematically low, and serve as a coarse triage signal rather than an enforcement mechanism.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]] — "The mechanism is self-prediction: the executing agent inspects the task, its tools, and its environment, then reports a token estimate."
- [[Source Notes/notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|Notes on: How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]] — "Self-prediction is cheap but noisy."
- [[Evergreen Notes/runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]] — "Self-prediction is a coarse triage signal, not an enforcement mechanism."

## Relations

- measured by [[Entities/Metric/correlations|correlations]] — "Self-prediction correlations reach only weak-to-moderate levels (max 0.39 for Sonnet 4.5 output tokens)" ([[Source Notes/notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|Notes on: How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]])
- contrasts with [[Entities/Concept/runtime-budget-caps|runtime budget caps]] — "Runtime budget caps, not agent self-prediction, keep cost inside a per-task ceiling." ([[Evergreen Notes/runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
