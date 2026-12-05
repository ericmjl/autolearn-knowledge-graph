---
type: "source-note"
title: "Notes on: Part 2: Evals as a deployment gate — and how to know when they drift"
raw: "part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift"
url: "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/"
created_at: "2026-11-30T08:03:17Z"
updated_at: "2026-11-30T08:03:17Z"
created: "2026-11-30T08:03:17Z"
date: "2026-11-30"
---
- Archived full text: [[part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Full archived text, with credits]]
- Link: <https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/>

## What it says

According to the article, a CI eval gate protects the moment of deploy but cannot protect the weeks in between. Cliffs (a sharp regression) trip the gate; slow leaks (0.995 to 0.99 to 0.985 over three releases) slip through an 0.98 floor that is never reached. Maintenance therefore needs a separate drift layer: capture a known-good baseline and compare every run with a significance check (meaningful delta plus about 2-sigma, two-proportion z-test for rates, SE of a difference for continuous metrics), sample live traffic through a deterministic-hash shadow eval and feed failures back into the golden set, and watch override, confidence, judge-disagreement, and abstention trends rather than single points. Re-baseline deliberately after a fix is validated, never automatically, because auto re-baselining launders drift into the new normal.

## Claims drawn from this source

- **Gates catch cliffs, not slow leaks.** A change that drops quality sharply and immediately is caught by the pre-deploy gate, while slow leaks like 0.995 to 0.99 to 0.985 over three releases each stay small enough to trip no floor. Production changes inputs, the provider's model, or prompt tweaks underneath a green gate.
- **Evals must be versioned data with a scorer and a CI gate.** A golden case is data (slice, input, expect, must_not, tags), curated like tests with every past failure kept, living in version control. An explicit typed scorer runs the case against the current prompt and model, and a single command in CI fails the build when pass rate drops below the bar (for example 0.98).
- **Gate per slice, not on one global pass rate.** The runner should tag each case with its slice and route cases to the matching sub-suite using the same attributes the system uses at runtime. One global pass rate hides segment-level collapse: a 99% overall can hide a 70% slice.
- **Compare every run against a known-good baseline, not just a floor.** A gate asks above the line; drift asks worse than before. Capture baselines from the last known-good release (mean, n, std per metric), compare each run with two-proportion z-tests for rates and the SE of a difference for continuous metrics, and flag a drift only when the delta is meaningful AND about 2-sigma in the bad direction.
- **Re-baseline deliberately, never automatically.** Re-baselining happens when a release is explicitly validated as known-good. Auto re-baselining silently launders drift into the new normal, so it is called an anti-pattern.
- **Shadow evals turn production failures into new golden cases.** A shadow eval samples real de-identified inputs (for example 5% of live decisions) using a deterministic hash of the id rather than RNG, scores the actual decisions asynchronously off the hot path, and feeds failures into a review queue as candidate new golden cases.
- **Watch trends and early-warning signals, not points.** Human override rate up, confidence distribution shift, judge disagreement ratio up, and abstention rate up all smell like drift. A single bad hour is noise; a two-week slide is drift.
- **When drift fires, investigate then re-baseline.** Confirm the signal is real (meaningful plus 2-sigma), localize it by slice and capability, find the cause (model update, prompt change, input shift), fix via the normal change process, then re-baseline once validated. The article rejects auto-rollback.

## Entities mentioned

- [[Entities/Concept/auto-re-baselining|auto re-baselining]] (Concept)
- [[Entities/Concept/drift|drift]] (Concept)
- [[Entities/Concept/golden-set|golden set]] (Concept)
- [[Entities/Concept/known-good-release|known-good release]] (Concept)
- [[Entities/Concept/pre-deploy-gate|pre-deploy gate]] (Concept)
- [[Entities/Concept/slow-leaks|slow leaks]] (Concept)
- [[Entities/Method/deterministic-hash|deterministic hash]] (Method)
- [[Entities/Method/shadow-eval|shadow eval]] (Method)
- [[Entities/Method/significance-check|significance check]] (Method)
- [[Entities/Method/two-proportion-z-test|two-proportion z-test]] (Method)
- [[Entities/Tool/ci|CI]] (Tool)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
