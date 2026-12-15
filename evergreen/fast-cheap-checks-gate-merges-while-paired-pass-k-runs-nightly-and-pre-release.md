---
type: "evergreen"
title: "Fast cheap checks gate merges while paired pass^k runs nightly and pre-release"
created_at: "2026-12-15T16:15:12Z"
updated_at: "2026-12-15T16:15:12Z"
inputs: ["notes-on-production-ai-agent-eval-suite-ci-cd-gates-eval-suites", "repeated-paired-trials-beat-single-run-release-gates"]
provenance_urls: ["https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do teams operationalize repeated paired trials and inconclusive gates when a single agent eval run costs minutes or dollars?"]
---

# Fast cheap checks gate merges while paired pass^k runs nightly and pre-release

Agent synthesis

Fast, cheap, and stable checks block a merge in a production agent eval suite; everything else should report, not block. In [[notes-on-production-ai-agent-eval-suite-ci-cd-gates-eval-suites|the eval-suite source]], the PR gate keeps one deterministic trial and a tolerance band, while a nightly job runs each task three times and records pass^3 next to the cost per attempt. Cheap checks are the ones a team can afford inside a pull request, and the expensive statistical evidence runs on a schedule where its cost is a line item, not a surprise.

According to [[repeated-paired-trials-beat-single-run-release-gates|the sampled paired-trials note]], a release verdict needs repeated sampling, paired comparison of baseline and candidate on the same cases, per-slice effects, and an honest inconclusive verdict. That tiering makes the discipline affordable: 30 to 200 real cases pulled from production logs, tickets, and bugs, state checks and schema checks as the scorers, and a gate that refuses to convert flaky noise into a pass. A 100-case suite with three trials is a measurable line item on every pull request, so cost ceilings belong in the deterministic tier, and a gate that flakes once a week teaches the team to click re-run without reading it.

The measurement discipline for the expensive runs comes from [[notes-on-production-ai-agent-eval-suite-ci-cd-gates-eval-suites|the eval-suite source]]: pin model versions, temperature, and tool mocks, log all three with each result, compare new and old on the same tasks in the same run so per-task difficulty cancels out, attach a confidence interval to every score, and set the regression tolerance from the observed spread across reruns. For paired binary outcomes, McNemar's test reads the switches between pass and fail. A single changed result moves a 50-task suite by two percentage points, so the interval sits next to the suite average. Record cold and warm runs separately, count a retry as a failure rather than a fresh success, reset the environment between attempts, and treat a small or uneven sample as a reason to repeat before changing the gate.

Start with 30 real failures as tasks, wire them into a PR gate with one trial and a tolerance band, schedule a nightly job that runs three trials and records pass^3 with the cost per attempt, and leave everything else as report-only. The block and report split is the mechanism that keeps a stochastic gate from being both slow and ignored.

## Where it comes from

- [[notes-on-production-ai-agent-eval-suite-ci-cd-gates-eval-suites|Production AI Agent Eval Suite: CI/CD Gates | Eval Suites]]

## What this builds on

- [[repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]]
