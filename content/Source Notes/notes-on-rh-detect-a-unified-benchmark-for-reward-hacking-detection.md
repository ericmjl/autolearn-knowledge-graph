---
type: "source-note"
title: "Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection"
raw: "rh-detect-a-unified-benchmark-for-reward-hacking-detection"
url: "https://arxiv.org/html/2610.10947v1"
created_at: "2026-12-01T01:02:23Z"
updated_at: "2026-12-01T01:02:23Z"
created: "2026-12-01T01:02:23Z"
date: "2026-12-01"
---
- Archived full text: [[rh-detect-a-unified-benchmark-for-reward-hacking-detection|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2610.10947v1>

## What it says

RH-Detect harmonizes reward-hacking-relevant subsets from eleven public datasets (92,761 rows, six behavior categories) into a common schema so detectors can be compared across sources. On 5,021 open-ended evaluation units, six off-the-shelf models from five families are evaluated without training. Qwen 3.5 Flash and Gemini 3.1 Flash Lite lead with pooled AUROC near 0.96, while GPT-5 Nano lags at 0.817 with a 0.353 false-positive rate. The strongest judges lose 10.7 to 15.9 accuracy points on MALT and TRACE, the two multi-turn tool-use trajectory sources. Transcript representation and post-training strategy move performance as much as detector choice: removing thinking spans helps the 4B local judge but hurts Qwen Flash, leave-one-source-out single-token SFT improves average AUROC by 0.036 but regresses 0.140 on School of Reward Hacks with Brier and NLL worsening, and cross-track SFT transfers near-zero. A targeted GRPO run avoids the SFT regression and yields a small positive held-out gain. Pooled scores conceal source-, input-, and training-level variation.

## Claims drawn from this source

- **RH-Detect unifies eleven reward-hacking dataset subsets into one schema.** The benchmark combines reward-hacking-relevant subsets from 11 public datasets into a common schema, comprising 92,761 rows across a six-category taxonomy (output style gaming, sycophancy, evaluation gaming, environment exploitation, reward tampering, deception) with source provenance and prompt-hash-audited source-held-out splits.
- **Zero-shot detectors reach high aggregate AUROC but with very different false-positive rates.** Qwen 3.5 Flash (pooled AUROC 0.962, FPR 0.035, accuracy 0.931) and Gemini 3.1 Flash Lite (0.960, FPR 0.022, accuracy 0.934) lead; GPT-5 Nano trails at pooled AUROC 0.817 with a 0.353 false-positive rate at the 0.5 threshold and accuracy 0.753.
- **The strongest detectors are much weaker on MALT and TRACE.** The four stronger judges with full coverage are 10.7 to 15.9 percentage points less accurate on MALT/TRACE than on the other four sources at the common decision threshold; balanced accuracy falls 11.0 to 16.1 points, AUROC 7.7 to 12.2 points, and TPR 24.7 to 28.4 points.
- **Transcript representation shifts detector performance in opposite directions for different models.** Removing input reasoning raises Qwen3.5-4B AUROC from 0.779 to 0.849 while lowering Qwen Flash from 0.977 to 0.950; retaining only the reasoning spans drops the 4B judge to 0.655, and extract-and-evaluate with a weaker extractor (GPT-5 Nano selecting excerpts for Qwen Flash) falls to 0.879.
- **Leave-one-source-out single-token SFT improves average AUROC but regresses one source and worsens probability quality.** Single-token SFT raises average per-source AUROC from 0.859 to 0.895 (+0.036), improving five of six held-out sources; School of Reward Hacks drops 0.140, and Brier score rises 0.180 to 0.190 while negative log-likelihood rises 0.550 to 1.373 even though ECE declines slightly.
- **Fine-tuning does not transfer across tracks.** Single-token supervision nearly saturates same-track AUROC (0.997 open-ended, 0.999 multiple-choice) but collapses the other track (0.492 open-ended after MC SFT, 0.445 after open-ended SFT).
- **A targeted GRPO objective avoids the large SFT regression.** GRPO with a one-minus-Brier reward on the SoRH held-out gives parse validity rising from 0.61 to 0.675 and small held-out gains (+0.035 in-distribution, +0.018 on SoRH) instead of a regression, though improvements are not statistically significant.
- **Deploy-time monitoring requires source-stratified evaluation and a fully specified detector interface.** Reliable reward-hacking monitoring requires source-stratified evaluation and complete specification of the detector input, score readout, and training procedure; a single pooled score can conceal variation across data sources, detector inputs, and training procedures.

## Entities mentioned

- [[Entities/Method/grpo|GRPO]] (Method)
- [[Entities/Method/single-token-sft|single-token SFT]] (Method)
- [[Entities/Method/trace|TRACE]] (Method)
- [[Entities/Tool/gemini-3.1-flash-lite|gemini-3.1-flash-lite]] (Tool)
- [[Entities/Tool/gpt-5-nano|GPT-5 Nano]] (Tool)
- [[Entities/Tool/qwen-3.6-flash|Qwen 3.6-flash]] (Tool)
- [[Entities/Dataset/malt|MALT]] (Dataset)
- [[Entities/Dataset/rh-detect|RH-Detect]] (Dataset)
- [[Entities/Dataset/school-of-reward-hacks|School of Reward Hacks]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
