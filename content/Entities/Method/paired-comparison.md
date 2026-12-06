---
title: "paired comparison"
---

Paired comparison is a method for weighing two agent versions on identical tasks and fixtures, giving a per-pair delta with lower variance than the difference of two independent means.

**Type:** Method  
**Also called:** paired comparisons  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-ai-evaluation-drift|Notes on: AI Evaluation Drift]] — "Paired comparisons isolate which side moved. A frozen judge isolates application behavior"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "Use paired comparison when weighing two agent versions."
- [[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]] — "the new source recommends paired comparison on identical tasks and fixtures"

## Relations

- contrasts with [[Entities/Concept/independent-means|independent means]] — "the new source recommends paired comparison on identical tasks and fixtures, because the per-pair delta has lower variance than the difference of two independent means" ([[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]])
- improves on [[Entities/Concept/independent-means|independent means]] — "the new source recommends paired comparison on identical tasks and fixtures, because the per-pair delta has lower variance than the difference of two independent means" ([[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
