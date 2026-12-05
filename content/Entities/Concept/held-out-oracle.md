---
title: "held-out oracle"
---

Held-out oracle is an external correctness gate kept outside the evolution loop, used as a post-selection gate or one-shot final audit.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "Harness evolution adapts on dense execution traces, not on a correctness oracle in the loop: proposers and judges reason over traces and execution-derived proxies, while the held-out oracle stays outside as a post-selection gate."
- [[Evergreen Notes/non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]] — "when the held-out oracle is expensive or unavailable, the substitution is a checkpoint-level contract on the evolution split"

## Relations

- contrasts with [[Entities/Concept/evolution-split|evolution split]] — "Non-regression gating lives on the evolution split, not the held-out oracle." ([[Evergreen Notes/non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]])
- contrasts with [[Entities/Concept/harness-evolution|harness evolution]] — "Harness evolution adapts on dense execution traces, not on a correctness oracle in the loop: proposers and judges reason over traces and execution-derived proxies, while the held-out oracle stays outside as a post-selection gate." ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- contrasts with [[Entities/Concept/non-regression-gating|non-regression gating]] — "Non-regression gating lives on the evolution split, not the held-out oracle." ([[Evergreen Notes/non-regression-gating-lives-on-the-evolution-split-not-the-held-out-oracle|Non-regression gating lives on the evolution split, not the held-out oracle]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
