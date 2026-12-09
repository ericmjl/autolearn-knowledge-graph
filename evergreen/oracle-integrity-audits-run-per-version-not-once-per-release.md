---
type: "evergreen"
title: "Oracle-integrity audits run per version, not once per release"
created_at: "2026-12-09T10:08:00Z"
updated_at: "2026-12-09T10:08:00Z"
inputs: ["notes-on-when-agent-evaluation-becomes-unreliable-an-empirical-study-of-oracle-failures-and", "audit-benchmark-instructions-and-graders-before-trusting-scores"]
provenance_urls: ["https://www.alphaxiv.org/abs/2610.16067", "https://www.withbeaker.ai/blog/benchmark-defects-before-the-first-rollout", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does grader-error auditing look like when benchmarks are continuously regenerated and versioned?"]
---

# Oracle-integrity audits run per version, not once per release

Agent synthesis

Oracle-integrity auditing has to run per benchmark version, not once per release. The benchmark regenerates, the harness and the oracle change under the same headline score, and an audit run at the last release is stale by construction.

The mechanism is state disjointness between reset and scoring. In [[notes-on-when-agent-evaluation-becomes-unreliable-an-empirical-study-of-oracle-failures-and|the state-integrity audit source]], the harness is treated as software: tests, input generators, and a test oracle. The authors audit it with five state-integrity invariants and three controls. Injecting seven defect classes across three targets catches 54 of 57 separable target-variant combinations and 56 of 63 overall; the sole cross-target miss is G5b_exception_swallow, and the un-injected implementation raises no alarm. The full suite catches 20 more failures than a basic check suite, at 1.7-1.8x the check cost, and no check detects over-lenient numeric matching.

The reward-time reset is the recurring break. A reset that leaves the reference state in place cut database passes from 4,194 to 2,883 over 4,320 tau-bench episodes, and success dropped from 94.3% to 65.5%. The non-uniform correction removes 24 to 34 points per agent and changes the highest point estimate. A separate 3,240-episode ablation links three-document localisation to lower collapse in the tested configuration, without ordering the three, and a second domain reverses the language effect. The method does not transfer to an independent benchmark, so the authors name the contract the audit requires; every reported statistic recomputes offline through a replication package except the AppWorld probes, with no model calls.

According to [[audit-benchmark-instructions-and-graders-before-trusting-scores|the sampled audit note]], the repair is mechanical: pull the task instructions, the grader, and the source records, then verify each check by running the examples. The addition on the state half is that the audit must re-run after every regeneration, isolate the reference state explicitly, and keep an offline replication path so the re-run is cheap. Write the audit as standing release-cycle infrastructure, not a one-off review; re-run it per version, isolate the reference state, and ship no score whose oracle state has not been verified.

## Where it comes from

- [[notes-on-when-agent-evaluation-becomes-unreliable-an-empirical-study-of-oracle-failures-and|When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark]]

## What this builds on

- [[audit-benchmark-instructions-and-graders-before-trusting-scores|Audit benchmark instructions and graders before trusting scores]]
