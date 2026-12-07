---
type: "source-note"
title: "Notes on: Eval Overfitting in AI Agents: How the Fix-and-Retest Trap Kills Reliability"
raw: "eval-overfitting-in-ai-agents-how-the-fix-and-retest-trap-kills-reliability"
url: "https://traversaal.ai/blog/eval-overfitting-agents-fix-and-retest-trap"
created_at: "2026-12-07T09:02:14Z"
updated_at: "2026-12-07T09:02:14Z"
---

# Notes on: Eval Overfitting in AI Agents: How the Fix-and-Retest Trap Kills Reliability

- Source: [[eval-overfitting-in-ai-agents-how-the-fix-and-retest-trap-kills-reliability]]
- Link: <https://traversaal.ai/blog/eval-overfitting-agents-fix-and-retest-trap>

## What it says

Hamza Farooq at Traversaal.ai argues that agent evals fail the way Goodhart's Law predicts: when engineers patch individual failing cases until the benchmark climbs, scores rise while real-world reliability stays flat. The article separates the fix-and-retest loop from a locked holdout, maps eval coverage to a failure-mode taxonomy instead of case counts, checks trajectory as well as output, and treats production telemetry as the ground-truth validation layer.

## Claims drawn from this source

- **The fix-and-retest loop inflates scores without improving the agent.** Patching each failing case individually, retesting, and merging produces rising scores that reflect case memorization, not generalized capability. Eval scores climb while production reliability stays flat.
- **Trajectory evals catch what output-only evals miss.** Trajectory-based evaluation checks whether the agent called the right tools in the right order with appropriate intermediate reasoning, not just whether the final output matched the expected string. An agent can produce a correct final output through a coincidental or brittle path that breaks when inputs shift.
- **A locked holdout set is non-negotiable.** If every failing case is folded back into the active suite after a fix, the suite stops testing generalization and starts testing recall. Keeping a locked holdout, cases no patches ever touch, means the score there reflects genuine capability, not accumulated fixes.
- **Production failures should widen the holdout, not patch the active suite.** When a novel failure appears in production, add coverage to the holdout set rather than a targeted patch to the active suite. Eval-driven development is sound only if production signals feed back into suite updates.
- **Distribution coverage matters more than case count.** Cases clustering around the same input archetypes give less signal than a smaller set spanning distinct failure modes. Map eval cases to a failure mode taxonomy; gaps in that taxonomy are production incidents waiting to happen.
- **Human behavior and team incentives diagnose the trap.** Each targeted patch trains engineers to satisfy the eval rather than understand the failure mode, and diagnostic instinct quietly atrophies. Green evals are implicitly rewarded, so every engineer is rewarded for satisfying the eval, not diagnosing the agent.
- **Four concrete signals signal the trap.** Eval score and production reliability diverge, retros list eval patches as wins, engineers can predict which cases will fail next, and holdout performance is unknown or materially worse than active suite performance.
- **The trajectory-style holdout check is the only honest number.** The holdout score is the only number that distinguishes generalization from memorization. Suite is overfit if holdout scores are significantly worse than active suite scores.
