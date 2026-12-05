---
title: "paired trials"
---

Paired trials are a release-gate technique used with fresh state-bound receipts on the exact tree so a gate is not built on one green run.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]] — "Repeated paired trials and fresh state-bound receipts make the release gate honest"
- [[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]] — "the fix is paired trials and fresh state-bound receipts on the exact tree"

## Relations

- contrasts with [[Entities/Concept/one-green-test-run|one green test run]] — "Repeated paired trials and fresh state-bound receipts make the release gate honest: a gate built on one green test run will promote a green-but-wrong artifact" ([[Evergreen Notes/fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]])
- improves on [[Entities/Concept/single-pass|single pass]] — "A gate built on a single pass conflates a real regression with sampling noise; the fix is paired trials and fresh state-bound receipts on the exact tree" ([[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
