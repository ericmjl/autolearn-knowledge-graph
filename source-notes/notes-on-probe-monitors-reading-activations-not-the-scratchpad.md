---
type: "source-note"
title: "Notes on: Probe monitors: reading activations, not the scratchpad"
raw: "probe-monitors-reading-activations-not-the-scratchpad"
url: "https://ai.satyajit.si/articles/activation-probe-monitors"
created_at: "2026-12-06T16:03:08Z"
updated_at: "2026-12-06T16:03:08Z"
---

# Notes on: Probe monitors: reading activations, not the scratchpad

- Source: [[probe-monitors-reading-activations-not-the-scratchpad]]
- Link: <https://ai.satyajit.si/articles/activation-probe-monitors>

## What it says

This essay checks a vendor post's pitch for activation-probe monitors against OpenAI's incident report and the primary probe papers. It works through what a probe is, the four design decisions, the training-data ceiling, the arithmetic of probe cost, the robustness limits, the cascade threshold as the cost knob, and what is actually deployed at three labs.

## Claims drawn from this source

- **A linear probe is a dot product against a residual-stream activation, and it is cheap in FLOPs but not in export plumbing.** A probe costs 2d FLOPs per token (about 8,192 for a 4,096-wide model) against roughly 2N FLOPs for the forward pass, a ratio near 3.4 x 10^-7, and eight probes still cost about 3 parts in a million. The figure skips the 8 KiB-per-token bf16 activation export out of the compute graph, which at an illustrative 50,000 tokens/sec with 5 probed layers is roughly 2 GB/s of traffic.
- **AUROC is a stable metric across middle layers while recall at fixed 1% false-positive rate is noisy between adjacent layers.** The deception-probe sweep on Llama 3.1 shows AUROC fairly flat across the middle layers, but recall at a fixed 1% FPR swings between roughly 0 and 1 across adjacent layers for some datasets, so layer choice tuned on AUROC can mislead a recall-at-fixed-FPR gate.
- **Probing accuracy conflates representation encoding with probe capacity, and training data is the ceiling.** Hewitt and Liang argue that a probe's accuracy mixes whether the representation encodes the property with whether the probe can learn it from almost any representation, and their fix is a control task with randomly assigned labels. The vendor's worked example trained on a few thousand LLM-judge-generated datapoints with no control-task check, so the headline number is only as trustworthy as an unaudited synthetic-data pipeline.
- **Probes are fragile to context-length shift and to adaptive attack.** Kramár et al. found probes trained on short-context data fail on long-context inputs, badly enough that fixing it took a new architecture family (MultiMax) and training on diverse context lengths, not architecture alone. Under adaptive red-teaming, the probe alone (2.4% attack success) beats the LLM judge alone (8.7%), but even the best cascade (1.8%) stays above a 1% floor.
- **The cascade threshold is the cost knob, not a detection-quality knob.** A first-stage probe tuned for few false negatives is definitionally tuned for more false positives, and the false positives are what drive traffic into the expensive judge, with the benign population outnumbering malicious traffic by three orders of magnitude. Moving the threshold by a few recall points moves the escalation rate, and the judge bill, by an order of magnitude.
- **A tuned probe-plus-LLM cascade beats the judge alone at a small fraction of the cost.** Kramár et al. report a probe-Flash cascade achieving lower test loss than Flash alone while using roughly 1/50th the inference cost, deferring less than 10% of traffic to the LLM and still beating the LLM's own false-negative rate, though the confidence intervals on most operating points overlap.
- **Probes run in production at three labs, with OpenAI's cascade at roughly 20% overhead.** Kramár et al.'s probes are running in production Gemini, Anthropic's cybersecurity work created new cyber-specific probes with real-time blocking as a stated option, and OpenAI's actual post-incident architecture runs activation classifiers at every sampled token escalating to bigger investigators at about 20% of the inference compute being monitored.
- **The vendor's worked example lacks the number that decides whether it ships.** The probe reports 97% recall at 1% FPR rising to 99% after iteration and holding on absent task types, but no ROC curve, no AUROC, no confidence interval, and no stated eval-set size accompany the figure, leaving the single recall number unverifiable without the underlying report.
