---
type: "evergreen"
title: "Probe cascade cost lives in the threshold, not the probe"
created_at: "2026-12-06T16:09:09Z"
updated_at: "2026-12-06T16:09:09Z"
inputs: ["notes-on-probe-monitors-reading-activations-not-the-scratchpad", "activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade"]
provenance_urls: ["https://ai.satyajit.si/articles/activation-probe-monitors", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["How do teams calibrate activation-probe thresholds so the probe-plus-LLM cascade keeps precision as model capability rises?"]
---

# Probe cascade cost lives in the threshold, not the probe

Agent synthesis

The cost of a probe-plus-judge cascade lives in the threshold between stages, not in the probe itself. A probe performs a 2d-FLOPs read against a residual-stream vector the model already computed, so its own arithmetic is a rounding error next to the forward pass. The judge bill moves when the probe's false-positive rate is applied to a benign population that outnumbers malicious traffic by three orders of magnitude, and each added recall point at the threshold multiplies escalation volume by an order of magnitude.

The authors of [[notes-on-probe-monitors-reading-activations-not-the-scratchpad|the new source]] work out this arithmetic for the GLM-4.5-Air-style monitor: 97% recall at 1% FPR on the first pass, 99% after iteration and holding on absent task types, against an LLM judge at 9% recall at that same FPR. The same authors leave the shipping decision unverified: no ROC curve, no AUROC, no confidence interval, no stated eval-set size, and a training pipeline built from a few thousand LLM-judge-labeled synthetic datapoints with no control-task check. The source also makes the fragility that calibration must survive explicit: probes trained on short contexts fail on long ones until a new architecture family and diverse context lengths are added, and recall at fixed 1% FPR swings between adjacent layers while AUROC stays flat. [[activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|The sampled probe note]] shows the cascade paying off in production, probes flagging hacks an LLM monitor missed on Kimi K3 and the probe-plus-LLM cascade cutting LLM-monitoring cost by 90% with only about a 1% precision drop, but it does not say that the discount is a property of the operating point, not of the architecture.

Calibration is therefore the decision, not the probe. Tune the threshold on recall at fixed false-positive rate with representative validation sets rather than on AUROC, report the eval-set size and a confidence interval next to any recall figure, and spot-check probe-or-monitor firings against gold outcomes before scaling, treating a firing as a contemplated-hack propensity rather than a confirmed cheat (see: [[activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|activation probes detect proxy reward hacking before gold outcomes degrade]]).

## Where it comes from

- [[notes-on-probe-monitors-reading-activations-not-the-scratchpad|Probe monitors: reading activations, not the scratchpad]]

## What this builds on

- [[activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]]
