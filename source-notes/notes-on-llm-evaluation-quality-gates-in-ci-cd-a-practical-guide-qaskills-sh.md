---
type: "source-note"
title: "Notes on: LLM Evaluation Quality Gates in CI/CD: A Practical Guide | QASkills.sh"
raw: "llm-evaluation-quality-gates-in-ci-cd-a-practical-guide-qaskills-sh"
url: "https://qaskills.sh/blog/llm-evaluation-ci-cd-quality-gates"
created_at: "2026-12-13T11:03:49Z"
updated_at: "2026-12-13T11:03:49Z"
---

# Notes on: LLM Evaluation Quality Gates in CI/CD: A Practical Guide | QASkills.sh

- Source: [[llm-evaluation-quality-gates-in-ci-cd-a-practical-guide-qaskills-sh]]
- Link: <https://qaskills.sh/blog/llm-evaluation-ci-cd-quality-gates>

## What it says

The guide argues that an eval only protects a deploy when it is wired into CI as a hard gate, and it covers how to wire that gate so it fires on real regressions and stays green through normal noise. It makes four design rules: average several runs before gating, set thresholds empirically or against a rolling baseline, scope a small fast suite to PRs and a heavy averaged suite to merges and nightlies, and mark the job as a required status check. Cost control and legible failure messages close the guide: cache judgments by content hash, never auto-update the baseline, trend the results over time, and post the failure where developers already look.

## Claims drawn from this source

- **A single run's LLM eval score is a noisy sample, not a fact.** Even at temperature 0, outputs vary across runs. A single run might read 0.78 (a false alarm) or 0.90 (false confidence) when the true quality is 0.84, with a standard deviation of 0.04.
- **Average three or more runs and gate on the mean.** Averaging three runs cuts the noise meaningfully so the pass/fail decision stops flip-flopping. Five runs is the better floor for high-stakes gates; one run is acceptable for fast PR feedback if the averaged gate runs on merges.
- **Set thresholds empirically, never by guessing.** Run the suite several times on the current known-good system, observe the score distribution, and set the threshold a comfortable margin below the observed floor. Too strict and the gate is red on every build; too loose and it stays green while the product degrades.
- **Gate on a baseline comparison, not an absolute floor.** Instead of a fixed 0.80, require the score to not drop more than 0.03 below the last release's score. The baseline rises as the system improves and catches regressions at any score level; absolute floors can stay green while a strong system quietly degrades toward them.
- **Gate on aggregate per-metric scores, not per-case pass rates.** One noisy case cannot flip the build when the decision is on the mean across the dataset rather than on individual case pass rates.
- **Scope the suite per commit.** Run a fast single-run gate of 40 to 80 representative cases on PRs, and reserve the heavy multi-run averaged suite for merges to main and a nightly schedule. This can cut per-commit eval cost by an order of magnitude.
- **Mark the eval job as a required status check.** Without a required status check in branch protection, a red job is only a warning and anyone can merge past it. Upload the report with if: always() so the developer gets the full report exactly when the gate fails.
- **Never let CI auto-update the baseline.** Update the baseline deliberately, only after confirming a real improvement, and commit the change through review. Auto-updating lets slow drift downward ratchet quality down one tolerable step at a time. Gate results should also trend over time, because a per-build gate cannot see fifty small tolerable changes degrading the system.
