---
type: "source-note"
title: "Notes on: The Golden Dataset That Rots: Why Your Eval Set Drifts Out of Sync With Your Product - TianPan.co"
raw: "the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product-e0ec6f"
url: "https://tianpan.co/blog/2026/07/05/the-golden-dataset-that-rots"
created_at: "2026-12-20T04:02:12Z"
updated_at: "2026-12-20T04:02:12Z"
---

# Notes on: The Golden Dataset That Rots: Why Your Eval Set Drifts Out of Sync With Your Product - TianPan.co

- Source: [[the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product-e0ec6f]]
- Link: <https://tianpan.co/blog/2026/07/05/the-golden-dataset-that-rots>

## What it says

The author argues a golden eval set is a living asset, not a fixed fixture, and that the most dangerous failure is a green suite on a rotted set. The world the set models is real user behavior, and that distribution moves as the product ships new features, enters new markets, or shifts in shape. The piece names four rot modes: coverage gaps as the product grows, stale labels as ground truth shifts, distribution skew as the mix drifts away from production (with a Meta AI result that skewed sets overestimated RAG quality and accuracy dropped 25-30% on the realistic distribution), and self-inflicted overfitting as prompt and model tweaks optimize against the same set until Goodhart's law bites. The correct mental model is garden-like, with versioned cases, code review on ground-truth changes, and deletion of a labeled case treated as a production risk.

## Claims drawn from this source

- **A passing score on a rotted eval set is worse than no eval at all.** A failing suite gets attention; a green suite gets trust, which a rotted set does not deserve. Eval drift is silent: nothing breaks, checks keep landing, and the instrument panel shows all-clear, while manufactured confidence is the expensive kind.
- **Coverage gaps open as the product grows.** Every new feature introduces intents, entities, and edge cases the original set never sampled. The score stays green because the old cases pass, but green now means testing only the 80% of the product that existed last year, leaving the untested 20% where fresh bugs live.
- **Stale labels accumulate as ground truth shifts underneath the set.** The definition of a good answer is not fixed: a policy change, fact change, downstream system change, or product maturation makes the stored expectation a fossil, and a deprecated behavior whose cases still count will punish the model for doing the right thing.
- **Distribution skew makes the aggregate score a weighted average over the wrong weights.** Cases can be individually valid with correct labels while the mix no longer matches production. Meta AI research found evaluation datasets skewed toward simple queries overestimated production RAG quality, with accuracy dropping 25-30% on the realistic distribution; the eval said ninety while reality said sixty.
- **A frozen golden set becomes a target, and Goodhart's law does the rest.** If the eval never changes, every prompt tweak and model swap is optimized against the same cases until the system learns the test rather than the task.
- **Eval sets need garden-like maintenance, versioned like code.** The dataset is a first-class artifact with the same governance as code: it is versioned, changes to ground truth get code review, and deleting or modifying a labeled case is treated as production risk rather than housekeeping.
