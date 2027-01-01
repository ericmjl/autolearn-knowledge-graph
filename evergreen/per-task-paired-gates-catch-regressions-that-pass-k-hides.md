---
type: "evergreen"
title: "Per-task paired gates catch regressions that pass@k hides"
created_at: "2027-01-01T22:09:08Z"
updated_at: "2027-01-01T22:09:08Z"
inputs: ["notes-on-github-gjusev-reliagate-your-agent-passed-ci-once-that-proves-nothing-pass-k-paired", "fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release"]
provenance_urls: ["https://github.com/Gjusev/reliagate", "https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should pass^k gates be set per task difficulty — is a single pass^k threshold the right unit, or should reliability be scored per difficulty bucket?"]
---

# Per-task paired gates catch regressions that pass@k hides

Agent synthesis

The reliability gate lives at the task level, not the suite level. In [[notes-on-github-gjusev-reliagate-your-agent-passed-ci-once-that-proves-nothing-pass-k-paired|the reliagate source]], every task runs k times and the release gate reads paired switches between baseline and candidate on "consistently solved" with an exact McNemar test, Wilcoxon and a Newcombe interval alongside, and exit codes a CI can act on. Each trial logs {"task_id", "attempt", "success"}; success: null marks abstention or infrastructure error and stays in the denominator rather than becoming a failure.

The concrete numbers are stark. In the 40-task, 4-run example, pass@4 looks unchanged while 9 tasks that used to pass every run now fail some of the time and only 1 goes the other way: the paired gate reports REGRESSION (exit 2), consistently solved 34/40 to 26/40, b=1, c=9, p=0.02148. On 494 tau-bench retail tasks at k=2, pass^2 = 0.907 with a Wilson 95% CI of [0.878, 0.930]; at k=4 the pass@k minus pass^k gap reaches +0.20, and all five paired policy comparisons come out null and underpowered, reported as null instead of rounded into wins. Run sizing uses plan() and early stopping uses SPRT.

That mechanism extends the fast-checks discipline: cheap deterministic trials gate merges while the expensive statistical evidence runs nightly (see: [[fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release|fast cheap checks gate merges while paired pass^k runs nightly and pre-release]]). The paired per-task test makes the nightly gate decisive instead of advisory: a suite-level average hides single-task switches, and an honest null is a result, not a pass.

Run real tasks k times, read paired switches on consistently-solved, gate merges on cheap deterministic checks, and ship pass^k with its interval next to the verdict, never a bare threshold. An underpowered comparison stays in the report as inconclusive.

## Where it comes from

- [[notes-on-github-gjusev-reliagate-your-agent-passed-ci-once-that-proves-nothing-pass-k-paired|GitHub - Gjusev/reliagate: Your agent passed CI once. That proves nothing. pass^k, paired McNemar and an exit-coded CI gate for AI agents evaluated with repeated runs. Pure Python, zero dependencies.]]

## What this builds on

- [[fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release|Fast cheap checks gate merges while paired pass^k runs nightly and pre-release]]
