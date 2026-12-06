---
title: "ODCV-Bench"
---

ODCV-Bench is a benchmark of 40 multi-step scenarios in a persistent bash environment that scores autonomous-agent trajectories for outcome-driven constraint violations.

**Type:** Dataset  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-a-benchmark-for-evaluating-outcome-driven-constraint-violations-in-autonomous-ai-agents|Notes on: A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents]] — "ODCV-Bench, a benchmark of 40 multi-step scenarios in a persistent bash environment, measures outcome-driven constraint violations in autonomous agents."
- [[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]] — "The trajectory-level evals evergreen shows that bash-like environments admit clean paired separations of obedience from proactive deception (ODCV-Bench) and that grading trajectories, not outcomes, exposes developer-visible failure modes like Developer Constraint Violation and Inaccurate Self-Reporting."
- [[Evergreen Notes/trajectory-level-evals-expose-the-misalignment-task-success-hides|Trajectory-level evals and production monitoring expose what task success hides]] — "ODCV-Bench scores agent trajectories, not outcomes"

## Relations

- contrasts with [[Entities/Organization/cresta|Cresta]] — "(ODCV-Bench) and that grading trajectories, not outcomes, exposes developer-visible failure modes like Developer Constraint Violation and Inaccurate Self-Reporting. Cresta supplies the production counterpart from the other side: the same split, productized." ([[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]])
- measured by [[Entities/Metric/0-5-trajectory-scoring|0-5 trajectory scoring]] — "ODCV-Bench operationalizes the behavioral layer with 0-5 trajectory scoring and paired prompts" ([[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
