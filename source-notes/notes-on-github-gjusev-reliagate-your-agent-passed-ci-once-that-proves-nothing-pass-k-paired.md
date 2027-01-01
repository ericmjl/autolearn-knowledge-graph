---
type: "source-note"
title: "Notes on: GitHub - Gjusev/reliagate: Your agent passed CI once. That proves nothing. pass^k, paired McNemar and an exit-coded CI gate for AI agents evaluated with repeated runs. Pure Python, zero dependencies."
raw: "github-gjusev-reliagate-your-agent-passed-ci-once-that-proves-nothing-pass-k-paired"
url: "https://github.com/Gjusev/reliagate"
created_at: "2027-01-01T22:02:23Z"
updated_at: "2027-01-01T22:02:23Z"
---

# Notes on: GitHub - Gjusev/reliagate: Your agent passed CI once. That proves nothing. pass^k, paired McNemar and an exit-coded CI gate for AI agents evaluated with repeated runs. Pure Python, zero dependencies.

- Source: [[github-gjusev-reliagate-your-agent-passed-ci-once-that-proves-nothing-pass-k-paired]]
- Link: <https://github.com/Gjusev/reliagate>

## What it says

reliagate (Youssef Ouhaghi) is a zero-dependency, 148-test toolkit for evaluating agentic systems with repeated runs. It treats the task, not the model or average score, as the unit of evidence: each task runs k times, and reliability is measured with pass^k, unbiased pass@k, consistency classes, and Wilson and bootstrap intervals, not single-run scores. It gates releases on paired statistical tests between versions (McNemar exact, with Wilcoxon and a Newcombe interval alongside), exit codes your CI can trust. A 40-task example shows pass@4 hiding a regression that the paired gate catches (34/40 consistently solved down to 26/40, p=0.0215).

## Claims drawn from this source

- **Single-run pass@1 cannot gate releases.** Most agent evals run each task once and gate CI on a score threshold; agents are stochastic, so the same commit can pass on Monday and fail on Tuesday.
- **The task is the unit of evidence, not the average.** reliagate runs every task k times and asks whether it is solved consistently: pass^k measures all-k success, unbiased pass@k measures at-least-once, with consistency classes and Wilson and task-level bootstrap intervals.
- **Gate on a paired statistical test between versions.** The release gate is a paired comparison between two versions on 'consistently solved' tasks: McNemar exact (with Wilcoxon and a Newcombe interval alongside) and exit codes the CI can act on.
- **pass@k hides regressions that paired gating catches.** In the repo's 40-task, 4-run example, pass@4 shows no change, but 9 tasks that used to pass every run now fail some of the time and only 1 goes the other way; gate decision: REGRESSION (exit 2), consistently solved 34/40 to 26/40, b=1, c=9, p=0.02148.
- **Abstentions stay in the denominator.** Trials are {"task_id", "attempt", "success"}; success: null marks abstention or infrastructure error, and it stays in the denominator and is never counted as a failure.
- **A real-study null result is reported as null.** The first study applies reliagate to 494 tau-bench retail tasks at k=2 (pass^2 = 0.907, Wilson 95% CI [0.878, 0.930]); with k=4, the pass@k minus pass^k gap reaches +0.20 for one gating policy, and all five paired policy comparisons come out null and underpowered, reported as such instead of rounded into a win.
- **Run sizing and early stopping.** docs/ci-gate.md gives the full recipe, including how to size the run with plan() and stop early with SPRT.
