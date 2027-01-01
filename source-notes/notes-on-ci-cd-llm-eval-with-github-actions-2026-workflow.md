---
type: "source-note"
title: "Notes on: CI/CD LLM Eval with GitHub Actions: 2026 Workflow"
raw: "ci-cd-llm-eval-with-github-actions-2026-workflow"
url: "https://futureagi.com/blog/ci-cd-llm-eval-github-actions-2026/"
created_at: "2027-01-01T21:03:44Z"
updated_at: "2027-01-01T21:03:44Z"
---

# Notes on: CI/CD LLM Eval with GitHub Actions: 2026 Workflow

- Source: [[ci-cd-llm-eval-with-github-actions-2026-workflow]]
- Link: <https://futureagi.com/blog/ci-cd-llm-eval-github-actions-2026/>

## What it says

The Future AGI workflow argues that a CI eval gate that is cheap, fast, or statistically significant on its own is theater, and lays out a working pattern: a deterministic-plus-classifier layer on every PR, a frontier LLM judge nightly on the full corpus and on low-confidence PR cases, per-route path scoping with concurrency cancellation, dual gating (absolute per-rubric floors plus Welch t-test delta against a rolling 7-day baseline), paired-comparison bootstrap CIs on the canary, and CI-stable exit codes instead of stdout greps.

## Claims drawn from this source

- **A gate that picks any two of cheap, fast, statistically significant is theater.** A 30-example dataset running in 40 seconds for 12 cents fails the significant corner; a 2,000-example LLM-judge sweep at $9 per PR fails the cheap and fast corners. The working pattern combines deterministic checks plus a classifier-cascade per PR, a full LLM-judge sweep nightly, and paired-comparison statistical gating with auto-rollback on the canary.
- **A 30-example dataset leaves wide noise bands that hide real regressions.** A 30-example dataset gives a 95 percent confidence interval of roughly +/- 0.07 on a 1-5 rubric mean; a 2-point drop sits inside the noise band and the gate fires falsely half the time.
- **The classifier cascade drops judge cost by roughly an order of magnitude.** JSON schema validation, regex on tool-call structure, exact-match on golden examples, citation existence and Scanner classes run at zero API spend; the NLI-backed classifier rubrics (faithfulness, claim_support, rag_faithfulness, factual_consistency) score the semantic axes pattern-matching cannot see. The frontier judge runs only on the 30-60 examples the classifier flags as low-confidence, instead of the 200-example whole.
- **Gates run from committed absolute floors plus a delta test against a trailing 7-day rolling baseline.** Starting floors: Groundedness >= 0.85, ContextRelevance >= 0.80, Completeness >= 0.75, ChunkAttribution >= 0.80, citation validity >= 0.99. The delta gate compares against the 7-day rolling baseline with Welch's t-test on per-example score arrays (two-proportion z-test on pass rates), failing when p < 0.05 and the effect exceeds the ~0.03 noise floor. Fail when the floor is missed or the delta is significant, never from either alone.
- **Paired-comparison bootstrap CI detects smaller regressions at the same sample budget.** The paired test runs the same examples through the candidate and the baseline (n_boot = 10,000) and returns the 95 percent CI for the delta; the paired test has tighter variance than the independent two-sample test. If the CI sits entirely below zero the regression is real, if it straddles zero the change is variance. The bootstrap avoids assuming a parametric distribution because rubric scores cluster at 1 and near the floor.
- **The baseline is a rolling 7-day observation, not a frozen number.** The gate lives by one rule: the baseline is a rolling 7-day production observation, committed to git as JSON per route so the diff is reviewable. Models drift, prompts drift, datasets drift; the gate drifts with them or it starts catching ordinary movement instead of regressions. A nightly cron (cron: '17 7 * * *') refreshes the daily baseline into the observation store.
- **The gate must cover live traffic too, via an application-owned canary.** The PR gate proves the change does not regress on the curated golden set; the canary proves the change does not regress on the live traffic distribution, which is the only distribution that pays the bill. The pattern routes a team-selected 5 percent sample of production traffic to the candidate while the rest stays on the incumbent, then ramps 5 to 25 to 100 percent or rolls back, on a paired bootstrap CI against the incumbent rolling mean.
- **The CI contract is exit codes, not stdout greps.** The fi CLI (agent-learn eval-cli) partitions exits: 0 pass, 1 assertion failure, 2 hard-fail, 3 alarm, 4, 5, 6 retry, 7 escalate. Treat the exit code as the contract; CI policies wire on top of it (hard-fail on 2, retry on 6, alarm on 3, escalate on 7). Log lines reformat between SDK versions and grep heuristics break workflows.
- **Green checks can miss regressions that the full sweep never sees.** A PR lands and 247 LLM-as-judge calls across nine rubrics on 200 examples run in four minutes for $3.20 and return green, but twelve hours later the support agent refuses valid questions on a class of queries the dataset never covered; suite Groundedness sat at 0.91 while production Groundedness on the affected traffic sat at 0.68. The gate fired green because it did not ask the right question.
