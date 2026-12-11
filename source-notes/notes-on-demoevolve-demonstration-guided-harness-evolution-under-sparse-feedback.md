---
type: "source-note"
title: "Notes on: DemoEvolve: Demonstration-Guided Harness Evolution under Sparse Feedback"
raw: "demoevolve-demonstration-guided-harness-evolution-under-sparse-feedback"
url: "https://arxiv.org/html/2605.24539"
created_at: "2026-12-11T08:05:06Z"
updated_at: "2026-12-11T08:05:06Z"
---

# Notes on: DemoEvolve: Demonstration-Guided Harness Evolution under Sparse Feedback

- Source: [[demoevolve-demonstration-guided-harness-evolution-under-sparse-feedback]]
- Link: <https://arxiv.org/html/2605.24539>

## What it says

DemoEvolve studies harness evolution for frozen-model agents on long-horizon, sparse-feedback task worlds. Self-rollout evolution is sufficient when failures are locally attributable, but becomes unreliable in long-horizon settings where terminal rewards are sparse and high-variance: a Meta-Harness candidate favored on development seeds proved inert when the rendered model requests were audited (517 requests, zero hook strings). The authors use human trajectories collected in the same observation-action format as agent rollouts to give the coding proposer aligned state-action-outcome evidence, and show that demonstration-guided evolution produces the most consistent held-out gains (Balatro mean capped final-round progress 16.83 to 20.00; Slay the Spire 2 mean floor reached 18.17 to 28.83), statistically confirmed by seed-stratified exact permutation tests with Holm correction. The authors stress that source-level diffs are insufficient and that selected edits should be audited at the rendered-context or execution level, because an inert edit can be selected when sparse rewards and low-sample search make an inactive candidate look better.

## Claims drawn from this source

- **Self-rollout evolution is sufficient when failures are attributable.** In the TextArena Liar's Dice positive control, self-generated rollouts improve held-out performance in all six comparisons, with the task-balanced macro reward rising from 0.392 to 0.800.
- **Long-horizon self-rollout evolution can select inert edits.** In Balatro, Meta-Harness improves on development seeds but does not transfer to held-out seeds, and its selected face_exposure_shop_hook candidate had a dynamic hook that never triggered: across 517 rendered requests in requests.jsonl, no distinctive hook strings appeared, so the apparent development gain is better interpreted as noisy candidate selection than as a verified harness improvement.
- **Demonstration-guided evolution yields the largest held-out gains.** DemoEvolve improves mean capped final-round progress from 16.83 to 20.00 in Balatro (p_Holm = .023) and mean floor reached from 18.17 to 28.83 in Slay the Spire 2 (p_Holm < .001) over base harnesses, with both improvements significant after Holm correction in seed-stratified exact permutation tests (Balatro +5.07 rounds, 95% CI [1.60, 8.67]; STS2 +10.47 floors, 95% CI [6.53, 14.67]).
- **Demonstrations preserve state-action-outcome alignment that text and rollouts lack.** Self-generated rollouts offer retrospective evidence of failure without showing a competent alternative, and retrieved knowledge supplies general strategic principles but often omits the state boundaries under which those principles should apply; trajectory-level demonstrations let the proposer infer not only what should change but where the intervention belongs and when it should activate.
- **Demonstrations without evolution do not reproduce DemoEvolve's gains.** Episode-level and segment-level summary baselines (nine demonstrations, 3,080 decisions) match or underperform the base harness on held-out seeds, while DemoEvolve remains strongest, suggesting gains come from converting trajectory evidence into reusable harness mechanisms through evolution rather than from demonstration-derived advice alone.
- **Source-level diffs are insufficient; audit the rendered execution path.** Selected edits should be audited at the rendered-context or execution level to verify that the intended prompt block, hook output, memory entry, or tool schema is active at the decision states where it is supposed to apply, because with only a few long rollouts per candidate, an inert edit can be selected when ordinary rollout variance makes its score appear better than the reference.
- **The protocol reserves held-out seeds and multi-rollout final evaluation.** Balatro uses three development seeds (AAAAAAA-EEEEEEE abbreviated A/B/C) and two held-out seeds (D/E) with one rollout per development seed during search, then three independent rollouts on all five seeds for final evaluation; STS2 follows the same 60/40 split, and the low-sample development protocol is an engineering trade-off rather than a variance-free estimate.
