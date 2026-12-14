---
type: "evergreen"
title: "A threshold cannot recover a probe that reads the perturbation site"
created_at: "2026-12-14T14:14:24Z"
updated_at: "2026-12-14T14:14:24Z"
inputs: ["notes-on-latent-undertow-how-ordinary-typos-break-probes", "recalibrating-the-probe-threshold-wins-back-most-evasion-lost-catches"]
provenance_urls: ["https://arxiv.org/html/2609.15994", "https://blog.kran.ai/rethreshold-probe-evasion", "https://ai.satyajit.si/articles/activation-probe-monitors", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["How often should a recalibrated probe threshold be re-checked in production, and what signal tells you the benign score pile has slid again?"]
---

# A threshold cannot recover a probe that reads the perturbation site

Agent synthesis

A probe that reads the activation at the token a user typo lands on loses catches that no threshold can buy back. In [[notes-on-latent-undertow-how-ordinary-typos-break-probes|the Latent Undertow source]], intent-preserving typing variation rotates the end-of-turn activation by 43-56 degrees while the model reads the intent unchanged, and the shift decays below 15 percent within about 10 tokens. A stacked-typing bundle (mean 3.33 edits per sample) cuts a single-position probe's TPR at FPR=1% from 97.4% to 85.4%, with the AUC barely moving (-0.55pp). The loss is class-asymmetric, so malicious samples fall below the fixed threshold far more readily than benign ones.

Threshold recalibration is a real fix, but only within a structural limit. In the recalibration discipline of [[recalibrating-the-probe-threshold-wins-back-most-evasion-lost-catches|the recalibration note]], the line is re-set from held-out clean scores and the catch rate is reported next to the AUROC, because the AUROC alone stays quiet while catches collapse. That discipline cannot close the perturbation gap in [[notes-on-latent-undertow-how-ordinary-typos-break-probes|the Latent Undertow source]]. The fix there is structural: a KV-cache forked probe suffix, about 30 generic tokens placed in a post-user system block, moves the readout past the decay and recovers 95% of the lost TPR (-0.60pp residual, versus -3.7pp for augmentation training), for under 4ms per request at batch size 1. Multi-position aggregation is the architecture-level counterpart: attention- and max-selection aggregators hold both localized and distributed regimes, while uniform-mean aggregation drops 16.8pp under distributed corruption.

The signal for a slid pile is the disagreement between catch rate and AUROC, not a calendar date. A quiet probe with a flat 0.999 AUROC next to a catch rate that crashed from 96% to 3-14% is the tell in [[recalibrating-the-probe-threshold-wins-back-most-evasion-lost-catches|the recalibration note]], and the same disagreement appears in the perturbed regime of [[notes-on-latent-undertow-how-ordinary-typos-break-probes|the Latent Undertow source]], where the AUC survives while TPR at FPR=1% slips from 97.4% to 85.4%. Under leave-one-dataset-out the signal worsens: AUC drops 0.998 to 0.81-0.92 and per-fold accuracy moves with the held-out dataset, not the architecture. Report the catch rate at a fixed FPR budget beside the AUROC on every probe release, recalibrate from held-out scores when the pile slides, and move the readout past the perturbation site when the gap is structural.

## Where it comes from

- [[notes-on-latent-undertow-how-ordinary-typos-break-probes|Latent Undertow: How Ordinary Typos Break Probes]]

## What this builds on

- [[recalibrating-the-probe-threshold-wins-back-most-evasion-lost-catches|Recalibrating the probe threshold wins back most evasion-lost catches]]
