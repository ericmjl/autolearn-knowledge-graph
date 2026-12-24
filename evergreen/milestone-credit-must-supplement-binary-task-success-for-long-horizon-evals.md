---
type: "evergreen"
title: "Milestone credit must supplement binary task-success for long-horizon evals"
created_at: "2026-12-13T16:17:31Z"
updated_at: "2026-12-24T15:11:35Z"
inputs: ["notes-on-milestone-based-agent-evaluation-snorkel-research", "reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes", "notes-on-milestone-based-agent-evaluation-snorkel-research-d6a3d1"]
provenance_urls: ["https://snorkel.ai/blog/long-horizon-ai-agent-evaluation-training/", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://research.snorkel.ai/thoughts/long-horizon-ai-agent-evaluation-training/"]
refutation_status: "untested"
answers_questions: ["How should pass^k and duration-bucket decay measurements be combined with end-state outcome checks for long-horizon agent deployments?", "How does milestone credit as an eval signal compare with step credit as a training signal for long-horizon agents?"]
---

# Milestone credit must supplement binary task-success for long-horizon evals

Agent synthesis

Long-horizon evals should carry milestone credit alongside pass^k and end-state checks, not replace either. A terminal score collapses a long trajectory into one label, so a mostly correct run can fail at a single dependency and look worthless while the underlying work had already validated. In [[notes-on-milestone-based-agent-evaluation-snorkel-research|the Snorkel milestone source]], late failure hides substantial successful work, and milestone traces preserve which states were reached, which transitions succeeded, and which downstream work became unreachable after a specific failure.

That structure shows up across today's benchmarks. Agents' Last Exam gates a required precondition and assigns zero when the gate fails; otherwise a weighted rubric scores completeness, correctness, and quality across more than 1,000 tasks in 55 subfields and 13 industry clusters, where the hardest tier averages below 1% full pass. OSWorld 2.0 scores 108 tasks that take skilled human users a median of about 1.6 hours against an average of 27.25 checkpoints, reaching 20.6% strict binary completion while its strongest configuration lands a 54.8% partial score. WindowsWorld averages about five intermediate subgoals per task instead of a single pass/fail label.

Pass^k must be reported per duration bucket because failure accumulates super-linearly, so a short-horizon number misleads a long-horizon deployment (see: [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|the duration-decay note]]). Pass^k is necessary but not sufficient alone, because end-state checks probe what actually landed (see: [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|the reliability-aware evals note]]). Milestone credit closes the gap: report pass^k per bucket, record the milestone path each bucket reached, and gate releases on both the decay profile and the end state.

The same intermediate structure pays off inside rollouts, not only in scoring. GiGPO groups actions from repeated anchor states into step-level comparison groups and reports over 12% gains over GRPO on ALFWorld while keeping the same rollout workload. BEACON partitions long rollouts at verified milestone boundaries, reports 92.9% success against 53.5% for GRPO, and lifts effective sample utilization from 23.7% to 82.0%. ADMIRE learns milestones from successful trajectories and gains over 10 points on AndroidWorld. Keep the structure, score and train on it, and gate on milestone-weighted evidence rather than a lone terminal score.

## Where it comes from

- [[notes-on-milestone-based-agent-evaluation-snorkel-research|Milestone-Based Agent Evaluation | Snorkel Research]]
- [[notes-on-milestone-based-agent-evaluation-snorkel-research-d6a3d1|Milestone-Based Agent Evaluation | Snorkel Research]]

## What this builds on

- [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]]
- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]
