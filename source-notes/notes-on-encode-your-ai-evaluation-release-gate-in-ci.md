---
type: "source-note"
title: "Notes on: Encode your AI evaluation release gate in CI"
raw: "encode-your-ai-evaluation-release-gate-in-ci"
url: "https://vectoryai.com/blog/encode-an-evaluation-release-gate-in-ci/"
created_at: "2026-12-16T14:02:34Z"
updated_at: "2026-12-16T14:02:34Z"
---

# Notes on: Encode your AI evaluation release gate in CI

- Source: [[encode-your-ai-evaluation-release-gate-in-ci]]
- Link: <https://vectoryai.com/blog/encode-an-evaluation-release-gate-in-ci/>

## What it says

The Vectory article encodes an AI evaluation release gate in CI. It argues that a release gate is a decision rule, not a spreadsheet of agreed targets, and that it needs one named statistic and a fixed trial count per suite, with a breach becoming a non-zero exit code and a blocked pull request. The gate is written as a conjunction: an outcome floor, guardrail ceilings, operational limits, and no regression against a pinned baseline, so a rising headline score cannot ship an unauthorized action. It draws on Anthropic, Arize, DeepEval, Databricks, IBM, and Braintrust to cover gate statistics, CI wiring, terminal-state grading, budget pathologies, delta-based gates, and graduation of saturated capability cases into the gated regression suite.

## Claims drawn from this source

- **A gate needs one named statistic and a fixed trial count.** Agent evals behave as repeated-trial experiments; Anthropic runs multiple trials per task, and per-task success rates can sit near 90% on one task and 50% on another, so a task that passes one run fails the next. A gate blocking on an unnamed or drifting statistic has no signal.
- **Pass@k and pass^k diverge as trials grow.** Anthropic separates pass@k (at least one of k attempts succeeds, rising with k) from pass^k (all k trials succeed, falling with k; 75% per-trial success over three trials is roughly 42% pass^3). By k=10 the two tell opposite stories; pass^k is recommended for consistency-critical agents while coding work gates on pass@1.
- **Gate the regression suite, report the capability suite.** Capability evals start at a low pass rate to leave a hill to climb, while regression evals sit at nearly 100% so a drop signals breakage. Saturated capability evals graduate into the continuously run regression suite, and trials need an isolated environment because shared state such as leftover files, caches, or git history creates correlated failures.
- **A gate is a non-zero exit code, not a dashboard.** Enforcement is ordinary test-runner plumbing: DeepEval's assert_test() and deepeval test run layer evaluation onto pytest, Vitest uses toPass(), and the CI path posts per-case results and blocks the pull request on a quality drop via a GitHub Action.
- **Grade terminal state, not the agent's claim of success.** The outcome is the environment's final state, not the agent's announcement; WebArena inspects URL and page state plus backend verification, OSWorld inspects filesystem and database contents, and Terminal-Bench uses hidden tests on the resulting environment. Transcript-level limits such as max_turns bound episodes so a non-terminating run fails rather than hangs.
- **Budget pathologies separately from the headline score.** Reliability thresholds reflect both failure frequency and operational consequence; a candidate may need to exceed a required task-completion and policy-compliance rate while remaining below an allowed critical-failure rate. Results should be broken out by task type, tool, risk level, and failure category.
- **Gate on the baseline delta, not a moving absolute.** Arize pins the baseline as a tuple (version, dataset version, evaluator set, run config) and computes per-case deltas, blocking on any previously passing gated case that flips pass to fail, and surfacing the first trace divergence point.
- **Feed the gated suite from confirmed production failures.** Regression cases capture input, relevant_context, available_tools, expected_behavior, observed_failure, failure_category, and source_trace_id, with hygiene before promotion: confirm the failure, drop duplicates and sensitive data, minimize state, run the fix against the case before merging, then retain it permanently. Suites begin with 20-50 simple tasks drawn from real failures and grow as the agent matures.
