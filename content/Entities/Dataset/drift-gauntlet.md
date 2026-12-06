---
title: "Drift Gauntlet"
---

Drift Gauntlet is a benchmark with four streams used to test whether harness methods improve without catastrophic forgetting or memory pollution.

**Type:** Dataset  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance|Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]] — "Across PAST-Bench, EvoHarnessBench, and Drift Gauntlet it improves without catastrophic forgetting or memory pollution while cutting tokens per task."
- [[Evergreen Notes/regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|Regret-guided gating turns harness selection into a non-regression decision]] — "across Drift Gauntlet, EvoHarnessBench, and the professional suites"

## Relations

- used to evaluate [[Entities/Paper/guard|GUARD]] — "GUARD is a reference-free continual harness-evolution framework for autonomous agents: a frozen model stays fixed while its inspectable harness (prompts, skills, tool rules, memory) evolves each round. It decomposes each task into a fixed pre-execution checklist of atomic binary predicates, grades completed trajectories against it with a two-layer self-reviewer (sandbox execution checks plus semantic trace judgments), ranks criteria by paired directional regret (newly broken behaviors ahead of unsolved gaps, mastered criteria pinned), samples a parallel group of candidate harnesses scored on the same tasks with group-standardized fitness, and promotes a winner only through a Soft-HURT gate that requires gains to outweigh induced regressions, logging rejected edits. At test time one frozen harness runs a single pass. Across PAST-Bench, EvoHarnessBench, and Drift Gauntlet it improves without catastrophic forgetting or memory pollution while cutting tokens per task." ([[Source Notes/notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance|Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]])
- used to evaluate [[Entities/Paper/guard|GUARD]] — "GUARD achieves 19/19 non-regressive execution-gated promotions across Drift Gauntlet, EvoHarnessBench, and the professional suites" ([[Evergreen Notes/regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|Regret-guided gating turns harness selection into a non-regression decision]])
- used to evaluate [[Entities/Method/soft-hurt|Soft-HURT]] — "every one of the 19/19 execution-gated Soft-HURT promotions across Drift Gauntlet, EvoHarnessBench, and professional suites satisfied Delta_test >= 0 on held-out tasks" ([[Source Notes/notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance|Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
