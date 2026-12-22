---
type: "evergreen"
title: "Mid-Harness candidate verification beats trajectory re-runs when the verifier is strong"
created_at: "2026-12-22T11:12:03Z"
updated_at: "2026-12-22T11:12:03Z"
inputs: ["notes-on-action-scaling-vs-trajectory-re-runs-what-mid-harness-shows", "tool-selection-is-a-selectivity-problem-not-a-coverage-problem"]
provenance_urls: ["https://www.itechguides.com/action-scaling-at-the-harness-boundary-when-it-beats-trajectory-re-runs/", "https://iclr-blogposts.github.io/2026/blog/2026/bits-over-random/", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["When does a tool-selection gate need to re-filter its candidate pool mid-trajectory, and does early filtering hurt recall on later steps in long tool-using tasks?"]
---

# Mid-Harness candidate verification beats trajectory re-runs when the verifier is strong

Agent synthesis

Verifying several proposed next actions at the seam between the generator and the harness beats rerunning whole trajectories when the verifier is strong enough to pick the better action.

In [[notes-on-action-scaling-vs-trajectory-re-runs-what-mid-harness-shows|the Mid-Harness source]], each step proposes several candidate next actions, a verifier compares them, and the harness executes the selected one before anything reaches the environment. On the central TerminalBench-Lite comparison, the TMAX-9B generator went from 50.00% Pass@1 to 68.03% with eight sampled actions and a GPT-5.6 Sol verifier, and Mid-Harness combined with Best-of-3 trajectories reached 66.33% against 59.18% for Best-of-7 alone at lower estimated reference-priced token cost. Under weak verification, the same wide sampling offered almost nothing: verifier distillation moved Pass@1 only from 54.76% to 57.14%, pairwise self-verification performed best, and distillation never closed the full gap to frontier verification.

Per [[notes-on-action-scaling-vs-trajectory-re-runs-what-mid-harness-shows|the Mid-Harness source]], the gains differ by benchmark, 21.72% to 27.34% on Terminal-Bench 2.1 under zero-shot verification and 46.67% to 48.00% on SWE-bench-Verified Mini, so one benchmark never stands in for another. The candidate pool in [[tool-selection-is-a-selectivity-problem-not-a-coverage-problem|the tool-selection note]] is the same idea one level up: the durable rule is to match the visible pool to the selectivity ceiling rather than the catalog size, and to filter before visibility. Mid-Harness extends that rule into a single step: keep the candidate set small, compare before committing, and spend inference only where the verifier can judge.

The reason early filtering can still hurt recall is the verifier, not the filter. No gold action labels mean candidate correctness is never measured directly, and the sampled verifier keeps disagreeing with the stronger one about command semantics and execution feasibility, so an early filter that drops the right candidate is invisible. Run the local test as one measurement, task success, verifier quality, environment executions, and cost together, rather than as candidate count. Add mid-trajectory candidate verification when the environment is stateful and the verifier is strong; stop at trajectory reruns when verification is weak.

## Where it comes from

- [[notes-on-action-scaling-vs-trajectory-re-runs-what-mid-harness-shows|Action Scaling vs. Trajectory Re-Runs: What Mid-Harness Shows]]

## What this builds on

- [[tool-selection-is-a-selectivity-problem-not-a-coverage-problem|Tool selection is a selectivity problem, not a coverage problem]]
