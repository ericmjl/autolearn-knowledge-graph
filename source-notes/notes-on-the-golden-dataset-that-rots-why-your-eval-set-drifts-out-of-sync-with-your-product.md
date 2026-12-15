---
type: "source-note"
title: "Notes on: The Golden Dataset That Rots: Why Your Eval Set Drifts Out of Sync With Your Product - TianPan.co"
raw: "the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product"
url: "https://tianpan.co/blog/2026-07-05-the-golden-dataset-that-rots"
created_at: "2026-12-15T20:02:11Z"
updated_at: "2026-12-15T20:02:11Z"
---

# Notes on: The Golden Dataset That Rots: Why Your Eval Set Drifts Out of Sync With Your Product - TianPan.co

- Source: [[the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product]]
- Link: <https://tianpan.co/blog/2026-07-05-the-golden-dataset-that-rots>

## What it says

The author argues that a green eval set is the most dangerous failure mode in AI evaluation: a regression suite that goes red gets attention, while a green suite earns trust it does not deserve. Eval drift is silent, so the score stays green while the set rots. The author treats the golden dataset as a living asset with the same governance as code (versioned, code review for ground-truth changes, deleting a labeled case treated as production risk), and names four rot modes: coverage gaps, stale labels, distribution skew, and overfitting to the frozen set.

## Claims drawn from this source

- **A passing score on a rotted eval set is worse than no eval at all.** A green suite gets trust; manufactured confidence is the expensive kind, and no-eval makes teams cautious while a green check makes them confident.
- **Eval drift is silent: nothing breaks and checks keep landing.** Model regression is loud (metric drop, red dashboard, someone paged); eval drift produces no alarm, the checks keep landing, and the team flies blind with the instrument panel showing all-clear.
- **An eval set needs garden-like maintenance, not fixture-like permanence.** The world it models is the distribution of real user behavior, and that distribution moves as features ship and markets shift; the labeled cases are a photograph of one moment and photographs age.
- **Coverage gaps hide the fresh bugs.** Every new feature introduces intents, entities, and edge cases the original set never sampled; the score stays green because existing cases still pass, but the untested portion is where the fresh bugs live.
- **Stale labels accumulate as ground truth shifts underneath.** A response that was correct last year may be wrong now after a policy, fact, downstream-system, or quality-definition change; the stored expectation becomes a fossil, and a deprecated behavior still punishing the model punishes the right answer.
- **Distribution skew makes the aggregate score a weighted average over the wrong weights.** When cases are individually valid but the mix no longer matches production (60% simple lookups vs a multi-step-reasoning production mix), the score misleads; Meta AI research found evaluation datasets skewed toward simple queries overestimated production RAG quality, with accuracy dropping 25-30% once measured on a realistic query distribution.
- **A frozen set becomes a target, not a measurement.** If the eval never changes, every prompt tweak and model swap optimizes against the same few hundred cases until the system learns the test rather than the task, and Goodhart's law does the rest.
- **The dataset needs code-level governance.** The teams that get this right treat the golden dataset as a first-class artifact: it is versioned, changes to ground truth get code review, and deleting or modifying a labeled case is treated as production risk, not housekeeping.
