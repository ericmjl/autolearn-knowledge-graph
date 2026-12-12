---
type: "evergreen"
title: "A signed trust card gates every model swap before the bake-off"
created_at: "2026-12-12T05:09:43Z"
updated_at: "2026-12-12T05:09:43Z"
inputs: ["notes-on-agent-eval-set-model-swap-trust-the-two-number-trust-card-before-you-read-the-bake-off", "gold-set-drift-signals-re-baseline-the-eval-itself-not-just-the-model"]
provenance_urls: ["https://fde10x.com/t/agent-eval-set-model-swap-trust", "https://fde10x.com/t/agent-eval-gold-set-drift", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["Does a frozen calibration slice stay valid across a model swap that changes the judge's bias, or must it be re-frozen?"]
---

# A signed trust card gates every model swap before the bake-off

Agent synthesis

A signed trust card decides whether a model swap is allowed before the bake-off result is read. Three gates run first: Cohen's kappa between the judge and a hand-graded gold set clears 0.85, Spearman rho between per-case eval scores and per-case production grades over the trailing 14 days clears 0.7, and the judge model snapshot, eval set commit SHA, and candidate models are hashed and recorded. The bake-off result stays closed until all three gates have a status and the engagement owner signs the one-page card.

According to [[notes-on-agent-eval-set-model-swap-trust-the-two-number-trust-card-before-you-read-the-bake-off|the trust card source]], both failure modes are silent. A vendor rotates the judge under the pinned alias and the same rubric grades the same cases differently; kappa fell from 0.91 to 0.74 in one week. The eval set ages while production traffic shifts; rho can slide 0.15 over two weeks with nothing in the eval set flagging it. A frozen calibration slice cannot see either failure, because pinning keeps the numbers on the page while the instrument behind them drifts. The trust card re-gates the instrument: re-run gate 1 on the same gold set, re-pin, re-score, and only then read the bake-off.

Paired with [[gold-set-drift-signals-re-baseline-the-eval-itself-not-just-the-model|the gold-set drift note]], the two instruments split by cadence. The drift card re-baselines on a monthly calendar and three numbers: relabel flip rate, Jensen-Shannon divergence, and kappa decay. The trust card re-gates at the swap moment with a different instrument set: kappa on the gold set, rho on the trailing 14 days, and snapshot pins. The drift card says when to re-baseline; the trust card says whether the swap is allowed at all. A slice flagged by the Spearman gate ships as a hybrid: the new model on the green slices, the incumbent on the flagged one until correlation recovers, with the shipping owner signing the carve-out explicitly.

That is the answer to the frozen-slice question: a calibration slice stays valid only across the exact swap it was frozen for. Any change to the judge, the rubric, or the set invalidates it, and the trust card must regenerate before the bake-off is read. Gate every swap on the signed card, treat a green drift card as necessary but not sufficient, and sign the hybrid carve-out in writing.

## Where it comes from

- [[notes-on-agent-eval-set-model-swap-trust-the-two-number-trust-card-before-you-read-the-bake-off|Agent eval set, model swap, trust: the two-number trust card before you read the bake-off]]

## What this builds on

- [[gold-set-drift-signals-re-baseline-the-eval-itself-not-just-the-model|Gold-set drift signals re-baseline the eval itself, not just the model]]
