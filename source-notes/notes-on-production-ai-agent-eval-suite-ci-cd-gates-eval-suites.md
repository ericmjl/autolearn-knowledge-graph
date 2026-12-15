---
type: "source-note"
title: "Notes on: Production AI Agent Eval Suite: CI/CD Gates | Eval Suites"
raw: "production-ai-agent-eval-suite-ci-cd-gates-eval-suites"
url: "https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd"
created_at: "2026-12-15T16:03:18Z"
updated_at: "2026-12-15T16:03:18Z"
---

# Notes on: Production AI Agent Eval Suite: CI/CD Gates | Eval Suites

- Source: [[production-ai-agent-eval-suite-ci-cd-gates-eval-suites]]
- Link: <https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd>

## What it says

The source builds a production AI agent eval suite from versioned tasks, resettable environments and scorers that check final environment state rather than the agent's own narration. It gates merges on fast, cheap, stable checks, runs each task more than once with pass^k reporting, pairs candidate and baseline on the same tasks in the same run, and attaches a confidence interval to every score. It starts with 30 real failures pulled from logs and tickets, wired into a PR gate with a single trial, a nightly pass^3 job, and a cost record per attempt.

## Claims drawn from this source

- **A production agent eval suite has three parts: tasks, environments, and scorers.** The task is the instruction plus any starting state. The environment is what the agent can touch, like a repo, a database, or a fake airline API. The scorer should read the final state of the environment whenever it can, not the agent's own description of what it did.
- **Tasks come from real failures, environments are disposable sandboxes, and scorers prefer state checks.** Tasks are 30 to 200 real cases pulled from production logs, support tickets, and bugs already shipped once. Environments are containers or mocks the agent can break without hurting anything; Inspect AI supports Docker and other sandboxes per sample. Scorers are state checks and schema checks first, with model-graded rubrics only where nothing deterministic exists.
- **A single pass shows the agent can succeed, not that it will.** The τ-bench authors introduced pass^k, the chance an agent succeeds on all k independent tries of the same task, and reported strong function-calling agents dropping below 25% on pass^8 in the retail domain. HumanEval's pass@k fits a verifier that can select a working candidate, while pass^k reports for a user who needs every independent attempt to succeed.
- **Trial-level and task-level rates diverge, so both must be reported.** A worked example runs two tasks three times each from the same starting state. If one task passes all three runs and the other passes two, the trial pass rate is 5/6 (83.3%) and the task-level pass^3 estimate is 1/2 (50%), while pass@3 is 2/2 (100%). Report the trial count, reset the environment between attempts, and record the cost per attempt; counting a retry as a fresh success overstates first-attempt reliability.
- **Merge gates block only on fast, cheap, and stable checks.** Everything else should report, not block. A gate that flakes once a week teaches the team to click re-run without reading it. A critical duplicate write gets a different tolerance than runtime variation: zero new duplicate credits allowed, so a ledger that records two posted credits for the same confirmed operation blocks release and attaches the trace even when the overall pass rate rises.
- **CI installs the locked version and runs before-and-after results on pull requests.** For the workflow, add Promptfoo as a project dev dependency and commit the npm lockfile, with CI installing the locked version before running the saved configuration. The Promptfoo GitHub Action runs an eval on pull requests and comments the before-and-after results, which covers the smoke and regression tiers for most teams. Forked pull requests use a fixture-only configuration that needs no provider credentials.
- **Every score gets a confidence interval, and a tolerance is set from observed rerun spread.** One changed result moves a 50-task suite by two percentage points. Evan Miller's error-bars paper recommends standard errors, clustered when questions share a source, and paired comparisons when testing two models on the same questions. Compare new and old on the same tasks in the same run so per-task difficulty cancels out, pin model versions, temperature, and tool mocks, and log all three with each result; for paired binary outcomes use McNemar's test on the pass-to-fail switches.
- **Baseline and candidate run on the same task mix, and dual-control tasks surface user-side regressions.** Run the baseline and candidate on the same task mix, concurrency, and cache settings, then measure request start to completed result with timeouts and cold versus warm runs reported separately; 100 cases per version at concurrency 4 is the illustrative release check. τ²-bench's dual-control environment, where both the agent and a simulated user can change shared state, reports a significant performance drop when agents move from solo work to guiding a user, so a handful of tasks requiring correct instructions plus user verification cover the gap.
