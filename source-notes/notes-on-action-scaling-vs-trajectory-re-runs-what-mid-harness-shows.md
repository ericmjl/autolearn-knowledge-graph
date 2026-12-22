---
type: "source-note"
title: "Notes on: Action Scaling vs. Trajectory Re-Runs: What Mid-Harness Shows"
raw: "action-scaling-vs-trajectory-re-runs-what-mid-harness-shows"
url: "https://www.itechguides.com/action-scaling-at-the-harness-boundary-when-it-beats-trajectory-re-runs/"
created_at: "2026-12-22T11:02:43Z"
updated_at: "2026-12-22T11:02:43Z"
---

# Notes on: Action Scaling vs. Trajectory Re-Runs: What Mid-Harness Shows

- Source: [[action-scaling-vs-trajectory-re-runs-what-mid-harness-shows]]
- Link: <https://www.itechguides.com/action-scaling-at-the-harness-boundary-when-it-beats-trajectory-re-runs/>

## What it says

The article summarizes Kang and colleagues' Mid-Harness result for terminal agents: candidate actions are compared by a verifier before the chosen command reaches the environment, rather than whole trajectories being rerun. In the central TerminalBench-Lite comparison, a TMAX-9B generator with eight sampled actions and a GPT-5.6 Sol verifier reached 68.03% Pass@1 (up from a 50.00% base), and combining Mid-Harness with Best-of-3 trajectories reached 66.33% versus 59.18% for Best-of-7 alone at lower estimated reference-priced token cost. Gains are uneven across benchmarks and depend heavily on verifier strength: wider sampling offered little benefit under weak verification, pairwise self-verification performed best, distillation closed only part of the gap, and no gold action labels mean candidate correctness is not directly measured. The piece argues the comparison should measure task success, verifier quality, environment executions, and cost together before deciding where to spend inference.

## Claims drawn from this source

- **Mid-Harness verifies candidate actions before execution.** At each step, the generator proposes several possible next actions from the same interaction history; a verifier compares the candidates and the harness executes the selected action, instead of comparing or refining completed task runs.
- **Eight sampled actions plus a capable verifier raised TerminalBench-Lite Pass@1.** The TMAX-9B base agent reached 50.00% Pass@1; the same generator with eight sampled actions and a GPT-5.6 Sol verifier reached 68.03%.
- **Wider sampling offered little benefit under weak verification.** The authors report a verifier-distillation comparison in which Pass@1 rose from 54.76% to 57.14% while the action generator stayed unchanged; among evaluated self-verification methods, pairwise verification performed best.
- **Combining action scaling with trajectory scaling beat Best-of-7 alone.** On TerminalBench-Lite with TMAX-9B, Mid-Harness combined with Best-of-3 trajectories scored 66.33% Pass@1 versus 59.18% for Best-of-7 alone, at lower estimated reference-priced token cost.
- **Gains are uneven across benchmarks.** The paper reports TMAX-9B rising from 21.72% to 27.34% Pass@1 on Terminal-Bench 2.1 under zero-shot verification, and from 46.67% to 48.00% on the SWE-bench-Verified Mini subset.
- **Candidate correctness is not directly measured.** The authors report no gold action labels, limit direct measurement of candidate coverage and verification correctness, and find persistent disagreement with the stronger verifier about command semantics and execution feasibility; distillation does not close the full gap to frontier verification.
- **Comparisons must include cost, execution count, and environment executions.** A local test should compare task success, inference cost, verifier method and strength, number of complete trajectories run, and transfer to the target system; action filtering can produce a returned run using one environment instance while trajectory sampling may run multiple complete runs.
