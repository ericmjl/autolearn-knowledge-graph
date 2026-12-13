---
type: "source-note"
title: "Notes on: Milestone-Based Agent Evaluation | Snorkel Research"
raw: "milestone-based-agent-evaluation-snorkel-research"
url: "https://snorkel.ai/blog/long-horizon-ai-agent-evaluation-training/"
created_at: "2026-12-13T16:05:26Z"
updated_at: "2026-12-13T16:05:26Z"
---

# Notes on: Milestone-Based Agent Evaluation | Snorkel Research

- Source: [[milestone-based-agent-evaluation-snorkel-research]]
- Link: <https://snorkel.ai/blog/long-horizon-ai-agent-evaluation-training/>

## What it says

The source argues that long-horizon agents make binary task-success a poor evaluation: late failure hides substantial successful work, so milestone-based evaluation must preserve which states were reached, which transitions succeeded, and which downstream work became unreachable after a specific failure. It surveys how benchmarks (Agents' Last Exam, OSWorld 2.0, WindowsWorld) move toward gate-and-score and checkpointed partial credit, and how training methods (GiGPO, BEACON, HiPER, MiRA, ADMIRE) turn intermediate structure into denser credit during rollouts.

## Claims drawn from this source

- **Binary task success compresses long-horizon workflows into one label.** A late failure can leave most of the underlying trajectory correct, so a terminal score cannot distinguish a bad plan from a mostly correct trajectory that broke during one dependency, approval, validation, or state transition.
- **Milestone-based evaluation preserves hidden progress.** Milestone-based evaluation preserves which states were reached, which transitions succeeded, and which downstream work became unreachable after a specific failure, so milestones identify where a plausible trajectory diverged rather than blaming the final action.
- **Agents' Last Exam gates outputs before scoring them.** The benchmark covers more than 1,000 tasks across 55 subfields and 13 industry clusters; if required preconditions fail, the score is zero, and if the gate passes, a weighted rubric assigns partial credit for completeness, correctness, and quality. Across harness and backbone configurations, the hardest tier has an average full-pass rate below 1%.
- **OSWorld 2.0 scores environment state across checkpoints, not a fixed path.** 108 tasks take skilled human users a median of about 1.6 hours and are scored against an average of 27.25 task-specific checkpoints. The strongest configuration completes 20.6% of tasks under strict binary scoring while reaching a 54.8% partial score; checkpoints are audited for reward hacking and false negatives.
- **WindowsWorld averages subgoal completion instead of pass/fail.** The benchmark includes 181 tasks across 17 professional Windows applications, with 78% of tasks spanning multiple applications and about five intermediate subgoals per task; the final score averages subgoal completion rates.
- **GiGPO groups actions from repeated anchor states into step-level comparisons.** Local comparisons are extracted from states that recur across rollouts, and different trajectories reaching the same environment state form a comparison group for estimating step-level advantage; GiGPO combines trajectory-level and step-level credit while keeping the same rollout workload, reporting gains of more than 12% over GRPO on ALFWorld and more than 9% on WebShop.
- **BEACON prevents later failure from overwriting earlier completed work.** Verified milestone completion partitions a long rollout into segments; completed segments receive temporally decayed credit, unfinished final segments receive none, and segment-level advantage compares rollouts reaching the same milestone. On long ALFWorld tasks, BEACON reports 92.9% success versus 53.5% for GRPO and effective sample utilization rising from 23.7% to 82.0%.
- **ADMIRE learns milestones from successful trajectories and assigns asymmetric credit.** Milestones are distilled from successful explorations, updated as better strategies emerge, and used to assign credit across subsequent rollouts; successful trajectories reward only milestone-triggering steps, while failed trajectories receive partial credit for reaching intermediate milestones before the final failure. On AndroidWorld, ADMIRE improves success by more than 10 percentage points across base models.
