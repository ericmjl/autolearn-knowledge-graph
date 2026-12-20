---
type: "source-note"
title: "Notes on: Long-Horizon-Terminal-Bench: Testing the Limits of Agents on Long-Horizon Terminal Tasks with Dense Reward-Based Grading"
raw: "long-horizon-terminal-bench-testing-the-limits-of-agents-on-long-horizon-terminal-tasks"
url: "https://arxiv.org/html/2607.08964"
created_at: "2026-12-20T00:02:29Z"
updated_at: "2026-12-20T00:02:29Z"
---

# Notes on: Long-Horizon-Terminal-Bench: Testing the Limits of Agents on Long-Horizon Terminal Tasks with Dense Reward-Based Grading

- Source: [[long-horizon-terminal-bench-testing-the-limits-of-agents-on-long-horizon-terminal-tasks]]
- Link: <https://arxiv.org/html/2607.08964>

## What it says

Long-Horizon-Terminal-Bench evaluates 17 frontier models on 46 containerized long-horizon terminal tasks (experiment reproduction, software engineering, multimodal analysis, interactive games, scientific computing). Each task decomposes into semantically meaningful subtasks graded with normalized partial credit, so the score captures how far an agent progresses rather than only whether it completes. Rollouts average 9.8M tokens, 239 episodes, and 88.9 minutes per run under a 90-minute timeout. Grok 4.5 is the strongest, passing 28.3% of tasks at a 0.95 reward threshold and 19.6% at 1.0, while the mean pass rate across models is 6.4% and 3.2%. Dense rewards expose failure patterns binary pass/fail hides: 79% of unresolved runs end from the budget expiry with mean rewards of 0.10-0.35, 19% are overconfident early exits, and a tied leaderboard at 1 solved task still spans mean rewards of 0.27 to 0.32.

## Claims drawn from this source

- **Each task decomposes into semantically meaningful subtasks with normalized partial credit.** Each of the 46 tasks yields subtasks s_1...s_K with r_k in [0,1] (binary Boolean checks, continuous thresholded scores, or episode-aggregating fractions), and the task reward is a weighted sum over them, scored by a deterministic grader in the container at the end of the rollout.
- **Long-horizon rollouts are expensive and long.** Across 17 frontier agents, tasks average 239 episodes, 9.8M tokens, and 88.9 minutes of wall-clock time per run under a 90-minute timeout, with roughly $10.8 in API cost.
- **Even the best model resolves only a small fraction of tasks.** Grok 4.5 reaches 28.3% pass@1 at R>=0.95 (13/46) and 19.6% at R>=1.0; the mean pass rate across models is 6.4% at 0.95 and 3.2% at 1.0.
- **Binary grading collapses meaningful progress.** Under R>=1.0, 10 of 17 models pass zero tasks; at R>=0.95 only 6.4% pass and 30.8% score below 0.05, while the remaining 62.8% make real partial progress that a binary metric would count as complete failure.
- **Near-misses outnumber passes nearly two to one.** Runs in the 0.75<=R<0.95 band occur nearly twice as often as passes (90 vs 50); Kimi K2.6 solves zero tasks at R>=0.95 yet has five near-misses and a mean reward of 0.25, including R=0.94 on grammar-fuzz-coverage-hunt.
- **Timeouts dominate unresolved runs, early exits reveal weak self-verification.** 79% of unresolved runs (518/660) end because the 90-minute budget expires while the agent is still working, with mean reward only 0.10-0.35; 19% are early exits, of which 14 runs with R>=0.75 stop on their own despite not satisfying the hidden verifier (e.g. Kimi K2.7 Code at R=0.92 on duckdb-optimizer-closure, GLM 5.2 at R=0.90 on apex-ib244-matter).
- **Pass rate and mean reward rank models differently.** Among the models tied at one solved task at R>=0.95, mean reward spans 0.27 (GPT-5.4) to 0.32 (GLM 5.2); pass rate and mean reward correlate only moderately (Spearman rho=0.74).
