---
title: "non-regression gate"
---

A non-regression gate is a selection check that keeps a harness inside a trust region on the evolution split, scoring edits checkpoint-level and reverting to the incumbent or seed after non-improving rounds or a catastrophic drop, rather than judging held-out fidelity.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|Delayed safety regression, not the one-shot win, gates promotion of harness edits]] — "the non-regression gate and the delayed safety gate are different layers"
- [[Evergreen Notes/non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]] — "the non-regression gate is a compensation-layer regulator, not a fidelity judge."
- [[Source Notes/notes-on-one-recipe-many-harnesses-what-self-evolution-encodes-across-languages-and-models|Notes on: One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models]] — "The non-regression gate runs on the evolution split, never on the held-out set."
- [[Evergreen Notes/regret-guided-gating-turns-harness-selection-into-a-non-regression-decision|Regret-guided gating turns harness selection into a non-regression decision]] — "promote only through a non-regression gate"

## Relations

- contrasts with [[Entities/Concept/delayed-safety-gate|delayed safety gate]] — "the non-regression gate and the delayed safety gate are different layers: the old gate keeps the loop honest on the training split, the new gate keeps the release honest on the downstream slice." ([[Evergreen Notes/delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|Delayed safety regression, not the one-shot win, gates promotion of harness edits]])
- contrasts with [[Entities/Concept/fidelity-judge|fidelity judge]] — "the non-regression gate is a compensation-layer regulator, not a fidelity judge." ([[Evergreen Notes/non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]])
- depended on by [[Entities/Method/regret-guided-gating|regret-guided gating]] — "the sampled regret-guided gating note, which decomposes tasks into an atomic checklist and ranks criteria by paired directional regret under a non-regression gate" ([[Evergreen Notes/non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
