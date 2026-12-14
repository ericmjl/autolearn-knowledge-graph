---
type: "source-note"
title: "Notes on: Latent Undertow: How Ordinary Typos Break Probes"
raw: "latent-undertow-how-ordinary-typos-break-probes"
url: "https://arxiv.org/html/2609.15994"
created_at: "2026-12-14T14:02:14Z"
updated_at: "2026-12-14T14:02:14Z"
---

# Notes on: Latent Undertow: How Ordinary Typos Break Probes

- Source: [[latent-undertow-how-ordinary-typos-break-probes]]
- Link: <https://arxiv.org/html/2609.15994>

## What it says

The authors characterize how ordinary, intent-preserving typing variation (typos, punctuation toggles, capitalization shifts) rotates the hidden-state activation at the user end-of-turn token by 43-56 degrees while leaving the LLM's reading of intent unchanged (94.6% intent preservation by LLM judge). The rotation is sharp but local, decaying below 15% of its on-site value within about 10 tokens, so single-position probes trained on clean activations lose 12.0 percentage points of TPR at FPR=1% under a stacked-typing bundle (mean 3.33 edits per sample) - a loss threshold recalibration alone cannot close. Multi-position aggregation cures the localized regime but not distributed corruption; attention- and max-selection aggregators hold up in both. A KV-cache fork (a ~30-token generic suffix appended after the user message) exploits the spatial decay to relocate the readout past the perturbation, closing 95% of the gap at a cost of under 4ms per request at batch size 1.

## Claims drawn from this source

- **Typos rotate the user-EOT activation by 43-56 degrees while leaving intent intact.** Mean on-site angular change ranges 43-56 degrees (cosine 0.73 to 0.56) across Llama-3.1-8B, Qwen3-8B and Gemma-4-E4B, with norm approximately unchanged; LLM judge confirmed intent preservation in 94.6% of pairs.
- **The activation shift is sharp but local.** Signal falls below 15% of the on-site value by about 10 tokens downstream of the perturbation, and the decay profile replicates across the three models.
- **A stacked-typing bundle cuts single-position probe TPR by 12.0pp at FPR=1%.** Acting-mean 3.33 character edits per sample, TPR@FPR=1% drops from 97.4% to 85.4% (AUC barely moves, -0.55pp), with score shifts class-asymmetric and weighted toward false negatives.
- **Threshold recalibration alone cannot recover the operating point.** The perturbed score distributions cross the fixed-FPR threshold more readily on the malicious side, so a re-tuned threshold cannot restore the clean (FPR, TPR) operating point.
- **Multi-position aggregation handles localized but not distributed corruption.** Localized bundle: all multi-position probes near-immune (<=0.5pp loss). Distributed (every-second-word): attention and MultiMax drop ~3.8-3.9pp against Linear's -6.9pp, while full-sequence MLP drops -16.8pp.
- **Perturbation-augmented training recovers about 70% of the fragility.** Augmented probe rises from 85.4% to 93.84+/-0.5% TPR@FPR=1% with negligible clean-test cost (+0.14pp TPR); residual is -3.7pp.
- **A KV-cache fork suffix closes 95% of the gap.** A ~30-token post-user system-block suffix relocates the readout past the perturbation: TPR@FPR=1% recovers to 98.65+/-0.02% (-0.60+/-0.06pp drop), an order of magnitude better than augmentation training; overhead is under 4ms at batch size 1 and 71-135ms at batch size 32.
- **Under leave-one-dataset-out, probes degrade sharply and score scales drift.** Best mean per-fold AUC drops from 0.998 to 0.918 (Attention); AUC 0.998 to 0.81-0.92, accuracy >99% to 0.77-0.81 across the five architectures, dominated by held-out dataset choice rather than architecture.
