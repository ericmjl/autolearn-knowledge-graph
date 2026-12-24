---
type: "source-note"
title: "Notes on: Your Agent Eval Suite Is a Coin Flip. Treat It Like One."
raw: "your-agent-eval-suite-is-a-coin-flip-treat-it-like-one"
url: "https://pnakhat.com/writing/flaky-agent-evals-ci.html"
created_at: "2026-12-24T02:03:00Z"
updated_at: "2026-12-24T02:03:00Z"
---

# Notes on: Your Agent Eval Suite Is a Coin Flip. Treat It Like One.

- Source: [[your-agent-eval-suite-is-a-coin-flip-treat-it-like-one]]
- Link: <https://pnakhat.com/writing/flaky-agent-evals-ci.html>

## What it says

The author argues that agent eval suites are coin flips when gated on a single stochastic run, and that merge gates need pass rates, baseline deltas, flake budgets, and variance gates instead. Invariants stay binary. Stochastic cases are measured over N repeats, compared against a pinned baseline, and flaky cases are quarantined to a nightly soak until the rubric or fixture earns a place in the gate. CI may retry infrastructure failures but must never retry assertion failures on the same commit without an explicit flake counter, and an inconclusive delta inside the noise band is a valid CI outcome, not a boolean.

## Claims drawn from this source

- **Single-run pass/fail is the wrong gate.** A binary result on one trial on a stochastic check is an anecdote; a pass rate over N trials compared to a pinned baseline is a measurement. A hard threshold at 0.80 fails clean PRs and passes dirty ones depending on the roll.
- **Retries that hide disagreement ship regressions.** If CI retries a failed eval until green without an flake counter, you are no longer measuring the agent, you are laundering variance. A flipped red that means re-run teaches the team to ignore red.
- **Gate on pass rates and baseline deltas.** Score the candidate against the golden set with N repeats, score the pinned baseline on the same fixtures, and fail only if the candidate is worse by more than a tolerance informed by the measured noise band. Absolute thresholds create flaky gates; baseline deltas create answerable questions.
- **Split invariants from stochastic cases.** Invariants stay binary, cheap, and catch failures that must never average away. Everything that needs an LLM to grade belongs in the rate-and-delta world. A minimal evidence split separates invariants from averages.
- **Fail on variance, not only the mean.** Track per-case agreement across repeats and builds. A case passing 5/5 on main and 2/5 on the PR is a regression even if one lucky run was green. A case flip-flopping 50/50 on an unchanged commit is a tax. Sudden spread widening after a prompt edit can mean ambiguous instructions, a product defect showing up as entropy.
- **Quarantine unstable cases into a nightly soak.** Unstable cases move to a nightly soak until the rubric, fixture, or product rule is fixed. Quarantine is not surrender; a flaky eval blocking merges at random trains people to skip the check.
- **Flake budget with ownership.** Merge gate requires a stochastic suite flake rate below an agreed ceiling such as cases with >20% disagreement across N repeats leaving the gate. QA/Quality Engineering owns flake detection, quarantine, pass-rate floors, and the promotion path back into the gate; engineering owns pinning, idempotent tools, and deterministic fixtures for invariants; product owns underspecification that shows up as judge indecision.
- **Inconclusive is a valid CI outcome.** When a candidate differs from baseline inside the noise band, ship on invariants plus no significant delta, or demand more samples. Do not force a coin flip into a boolean. CI may retry infrastructure failures but must never retry assertion failures on the same commit without an explicit flake counter and budget.
