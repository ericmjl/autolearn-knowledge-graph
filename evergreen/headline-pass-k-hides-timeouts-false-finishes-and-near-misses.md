---
type: "evergreen"
title: "Headline pass^k hides timeouts, false finishes, and near-misses"
created_at: "2026-12-20T00:12:55Z"
updated_at: "2026-12-20T00:12:55Z"
inputs: ["notes-on-long-horizon-terminal-bench-testing-the-limits-of-agents-on-long-horizon-terminal-tasks", "milestone-credit-must-supplement-binary-task-success-for-long-horizon-evals", "reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket"]
provenance_urls: ["https://arxiv.org/html/2607.08964", "https://snorkel.ai/blog/long-horizon-ai-agent-evaluation-training/", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["Does pass^k per duration bucket still hold when tasks are decomposed at verified checkpoints, or does the pass^k number hide checkpoint-level failures?"]
---

# Headline pass^k hides timeouts, false finishes, and near-misses

Agent synthesis

Headline pass^k is necessary but hides the failure modes that matter at long horizons. In [[notes-on-long-horizon-terminal-bench-testing-the-limits-of-agents-on-long-horizon-terminal-tasks|the subtask-grading benchmark]], each of 46 terminal tasks decomposes into semantically meaningful subtasks scored within [0,1] by a deterministic, environment-grounded grader, so timeout-driven incomplete progress separates from premature stopping and weak self-verification (see: [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|failure accumulates super-linearly across the bucket axis]]). Rollouts average 9.8M tokens, 239 episodes, and 88.9 minutes per task under a 90-minute cap. 79% of unresolved runs end from the budget expiry while the agent is still working, 19% are overconfident early exits, and 14 of those exits reach R>=0.75 with roughly 20 minutes still left.

The hidden structure shows up in the near-miss band, which occurs nearly twice as often as full passes (90 vs 50). Grok 4.5 resolves 28.3% of tasks at R>=0.95 (13/46) and 19.6% at R>=1.0, while the mean pass rate across models is 6.4% at 0.95. A model with zero passes at 0.95, Kimi K2.6, still holds five near-misses and a mean reward of 0.25. Pass rate and mean reward rank models differently (Spearman rho=0.74): among models tied at one solved task, the mean reward spans 0.27 (GPT-5.4) to 0.32 (GLM 5.2), and binary grading collapses all of that into one failure bucket.

Per [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|the duration-bucket note]], pass^k must be reported per bucket so short-horizon numbers do not mislead long-horizon deployments. Per [[milestone-credit-must-supplement-binary-task-success-for-long-horizon-evals|the milestone-credit note]], a terminal score collapses a long trajectory into one label and milestone traces preserve which states were reached. The missing check falls out of the subtask lens: whether a run timed out while working, stopped falsely, or failed a single subtask, even when the per-bucket pass^k carries the same number.

Report pass^k per duration bucket next to mean subtask reward, near-miss count, and false-finish flags, and gate the release on the very-long bucket plus the false-finish rate, not on headline pass@1 alone.

## Where it comes from

- [[notes-on-long-horizon-terminal-bench-testing-the-limits-of-agents-on-long-horizon-terminal-tasks|Long-Horizon-Terminal-Bench: Testing the Limits of Agents on Long-Horizon Terminal Tasks with Dense Reward-Based Grading]]

## What this builds on

- [[milestone-credit-must-supplement-binary-task-success-for-long-horizon-evals|Milestone credit must supplement binary task-success for long-horizon evals]]
- [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]]
