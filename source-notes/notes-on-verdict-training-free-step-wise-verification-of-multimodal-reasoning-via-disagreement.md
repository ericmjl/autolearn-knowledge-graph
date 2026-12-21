---
type: "source-note"
title: "Notes on: VERDICT: Training-Free Step-Wise Verification of Multimodal Reasoning via Disagreement-Aware Consensus"
raw: "verdict-training-free-step-wise-verification-of-multimodal-reasoning-via-disagreement"
url: "https://arxiv.org/html/2608.10665"
created_at: "2026-12-21T07:03:15Z"
updated_at: "2026-12-21T07:03:15Z"
---

# Notes on: VERDICT: Training-Free Step-Wise Verification of Multimodal Reasoning via Disagreement-Aware Consensus

- Source: [[verdict-training-free-step-wise-verification-of-multimodal-reasoning-via-disagreement]]
- Link: <https://arxiv.org/html/2608.10665>

## What it says

VERDICT is a training-free, plug-in step-wise verifier for multimodal reasoning. Three frozen, modality-specialized agents (Visual, Logical, Contextual) independently score each candidate reasoning step, and a closed-form consensus computation across results treats cross-modal disagreement as a first-class signal rather than noise. The authors model the three scores as a coordination game with a unique equilibrium, so agreement is interpreted as a step that is genuinely valid while disagreement reveals instability. A dual acceptance criterion (mean confidence above a threshold and dispersion below a tolerance) filters steps, and among accepted steps the highest mean consensus confidence is selected, with a fallback rank by mean minus dispersion when no candidate passes. Across six benchmarks VERDICT improves over the base model on every benchmark (+2.90 to +5.95) while domain-specific critics consistently degrade on at least one task.

## Claims drawn from this source

- **VERDICT treats verification as a coupled scoring problem, not a classification task.** Three frozen agents score each candidate step independently, and consensus scores are computed from their raw scores via a closed-form solution of a coordination game (unique Nash equilibrium), without any iterative optimization or learning.
- **Disagreement is a first-class signal, not noise.** Simple averaging cannot distinguish unanimous confidence (0.7,0.7,0.7) from conflicting evidence (0.9,0.3,0.9); VERDICT's consensus dispersion separates the two, treating high mean plus high dispersion as unresolved cross-modal instability rather than consensus.
- **Three agents with stubbornness parameters 1.5, 1.0 and 0.8.** Visual (lambda 1.5) is the most resistant to consensus pressure, Logical (lambda 1.0) intermediate, Contextual (lambda 0.8) most flexible; the coupling is what makes disagreement from a stubborn agent weigh more heavily than equivalent disagreement from a flexible one.
- **A dual acceptance criterion filters and then ranks.** A step is accepted only when mean consensus confidence exceeds tau=0.6 and consensus dispersion falls below epsilon=0.1; among accepted steps, the highest mean is selected, and when nothing passes the system falls back to ranking by mean minus dispersion, triggered on about 15% of steps.
- **Consistent gains without degradation, unlike domain-specific critics.** VERDICT improves over the unverified base model on every one of six benchmarks (3DSRBench, CV-Bench-2D/3D, BLINK, MMStar, AI2D), gains of +2.90 to +5.95, while every domain-specific critic degrades below baseline on at least two benchmarks (e.g. Sherlock drops 18.26 on CV-Bench-3D, VisionSR1 drops 22.21).
- **VERDICT outperforms simple aggregation baselines.** Against five aggregation baselines using the same frozen agents (Mean, Max, Min, Majority, Variance), VERDICT beats Mean by +0.68 to +2.57 across all benchmarks.
- **Ranking drives gains more than filtering.** Removing intelligent ranking costs -1.17 to -2.17 points while removing filtering costs only -0.26 to -1.08, and VERDICT with consensus scoring beats Raw Average by 2.59-2.95 points.
- **The gap over naive averaging widens with weaker judges.** Replacing 7B agents with 4B and 2B variants into the same framework widens the margin over Mean from +0.68 (7B) to +0.89 (4B) to +1.21 (2B); at 2B, Mean drops 1.65 points below baseline while VERDICT limits degradation to 0.44 points.
