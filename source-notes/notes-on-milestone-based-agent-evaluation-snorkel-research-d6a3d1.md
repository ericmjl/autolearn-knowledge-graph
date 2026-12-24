---
type: "source-note"
title: "Notes on: Milestone-Based Agent Evaluation | Snorkel Research"
raw: "milestone-based-agent-evaluation-snorkel-research-d6a3d1"
url: "https://research.snorkel.ai/thoughts/long-horizon-ai-agent-evaluation-training/"
created_at: "2026-12-24T15:04:31Z"
updated_at: "2026-12-24T15:04:31Z"
---

# Notes on: Milestone-Based Agent Evaluation | Snorkel Research

- Source: [[milestone-based-agent-evaluation-snorkel-research-d6a3d1]]
- Link: <https://research.snorkel.ai/thoughts/long-horizon-ai-agent-evaluation-training/>

## What it says

Binary task success compresses a long-horizon workflow into one label. Milestone-based evaluation preserves which states were reached, which transitions succeeded, and which downstream work became unreachable after a specific failure. Benchmarks move toward gate-and-score and checkpointed partial credit, while training methods turn milestone boundaries into denser credit across long rollouts.

## Claims drawn from this source

- **Binary task success compresses long-horizon work into one label.** A terminal score cannot distinguish a bad plan from a mostly correct trajectory that broke during one dependency, approval, validation, or state transition, so late failure hides substantial successful work.
- **Milestones identify where a plausible trajectory diverged.** Milestone-based evaluation preserves which states were reached, which transitions succeeded, and which downstream work became unreachable after a specific failure, so divergence is attributed to the transition that broke rather than the final action.
- **Agents' Last Exam gates outputs before scoring.** More than 1,000 tasks span 55 subfields and 13 industry clusters; if required preconditions fail, the score is zero, and if the gate passes, a weighted rubric assigns partial credit for completeness, correctness, and quality. The hardest tier averages below 1% full-pass across mainstream harness and backbone configurations.
- **OSWorld 2.0 scores environment state across checkpoints.** 108 tasks take skilled human users a median of about 1.6 hours and are scored against an average of 27.25 task-specific checkpoints. The strongest configuration completes 20.6% of tasks under strict binary scoring while reaching a 54.8% partial score. Checkpoints are audited for reward hacking and false negatives.
- **WindowsWorld averages subgoal completion, not pass/fail.** 181 tasks span 17 professional Windows applications, 78% of tasks span multiple applications, each task has about five intermediate subgoals, and the final score averages subgoal completion rates.
- **Intermediate credit methods convert milestone structure into dense reward.** GiGPO groups actions from repeated anchor states into step-level comparisons and gains more than 12% over GRPO on ALFWorld and more than 9% on WebShop. BEACON partitions rollouts at verified milestone boundaries, gives completed segments temporally decayed credit, and reports 92.9% success versus 53.5% for GRPO on long ALFWorld tasks. ADMIRE distills milestones from successful trajectories, rewards only milestone-triggering steps in successful rollouts, gives failed rollouts partial credit, and improves AndroidWorld success by more than 10 percentage points.
