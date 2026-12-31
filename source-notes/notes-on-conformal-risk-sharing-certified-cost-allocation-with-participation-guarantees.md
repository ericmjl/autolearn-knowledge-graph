---
type: "source-note"
title: "Notes on: Conformal Risk Sharing: Certified Cost Allocation with Participation Guarantees"
raw: "conformal-risk-sharing-certified-cost-allocation-with-participation-guarantees"
url: "https://arxiv.org/html/2606.06391"
created_at: "2026-12-31T17:02:12Z"
updated_at: "2026-12-31T17:02:12Z"
---

# Notes on: Conformal Risk Sharing: Certified Cost Allocation with Participation Guarantees

- Source: [[conformal-risk-sharing-certified-cost-allocation-with-participation-guarantees]]
- Link: <https://arxiv.org/html/2606.06391>

## What it says

The paper formalizes the Certified Allocation Problem: redistribute a random cost vector across agents under conservation, give every participant a distribution-free cap on future obligations, and verify that no participant is made materially worse off. Conformal Risk Sharing tunes an interpretable linear sharing policy (a single scalar mutualisation level alpha between identity and a base pooling rule) on training data, selects alpha on validation data under a certified harm budget, and certifies the result once on a held-out calibration set via split conformal calibration, with participation enforced as a hard audit gate. On synthetic, precipitation, and energy-cooperative data it delivers certified tail relief with near-nominal coverage, while flagging nonstationarity, small-sample undercoverage, and dependence as the limits.

## Claims drawn from this source

- **Certified Allocation Problem.** The problem requires simultaneous per-agent tail certificates, all depending on the same policy and coupled through a conservation constraint; it does not reduce to n independent chance constraints because improving one agent's cap affects the others.
- **Train-select-certify separation.** All policy selection uses training and validation data; calibration is used once, only for the final certificate, so calibration data never influences the choice of A-star and coverage stays valid.
- **Interpretable one-parameter policy class.** A convex combination A(alpha) = (1-alpha) I + alpha A-bar, with alpha in [0,1] selected by grid search under a proxy harm budget, keeps the policy auditable: each agent keeps a (1-alpha) fraction of their own cost.
- **Per-agent marginal coverage, not joint.** The split-conformal cap gives each agent a marginal (1-delta) guarantee; it does not imply the joint statement that all agents are below their caps, which needs Corollary 1's separate system-level certificate for a user-chosen scalar functional fixed before calibration.
- **Participation as a hard audit gate.** The mechanism deploys only if the certified harm budget (per-agent tolerance eta plus total budget H = epsilon times the baseline aggregate certified cost) holds on the calibration set; otherwise it reverts to identity.
- **Minimum capital floor.** A floor c_min (about 1% of the median nonzero loss) replaces both candidate and baseline caps so zero-inflated data cannot collapse the harm budget and reject any pooling.
- **Synthetic and energy results.** On synthetic heavy-tailed data with random splits, global and local pooling pass the certified audit in 77% of splits with near-nominal coverage (mean ~0.91); in the 153-household Portuguese energy cooperative, the tight budget (epsilon 0.05) gives alpha 0.31 and 20% aggregate cap reduction, while the permissive budget (epsilon 0.20) gives alpha 0.93, 51% aggregate reduction and 82% reduction for the highest-demand decile (Top10 0.180).
- **Precipitation results.** Gridded precipitation losses: global pooling cuts aggregate certified caps by 27% (AggCap 0.726) with nearly 50% reduction for the highest-risk decile (Top10 0.506); local pooling is more conservative (AggCap 0.895, Top10 0.695) with higher empirical coverage (mean 0.946).
- **Nonstationarity breaks the certificate.** Under time-ordered splits, global pooling coverage falls from mean 0.868 (n_C 10) to 0.742 (n_C 50), p05 from 0.745 to 0.564; identity caps degrade identically, so certificates are treated as rolling operational contracts requiring periodic re-certification.
- **Small-sample undercoverage from aggressive pooling.** Global pooling with alpha ~0.5 thins the effective tail from which conformal caps are estimated, giving empirical undercoverage (mean 0.88-0.90, p05 0.86) even under random splits; only 75 blocks, so larger calibration sets or local pooling help.
