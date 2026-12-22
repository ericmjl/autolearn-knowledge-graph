---
type: "source-note"
title: "Notes on: Two-Sided Conformal Evidence Sets for Retrieval-Augmented Generation"
raw: "two-sided-conformal-evidence-sets-for-retrieval-augmented-generation"
url: "https://arxiv.org/html/2611.10335"
created_at: "2026-12-22T06:02:37Z"
updated_at: "2026-12-22T06:02:37Z"
---

# Notes on: Two-Sided Conformal Evidence Sets for Retrieval-Augmented Generation

- Source: [[two-sided-conformal-evidence-sets-for-retrieval-augmented-generation]]
- Link: <https://arxiv.org/html/2611.10335>

## What it says

The paper introduces Conformal Evidence Sets (CES), a two-sided claim-level grounding framework for RAG that returns separate support and refutation evidence sets, each with finite-sample inclusion coverage of at least 1-alpha under exchangeability, and a Bonferroni joint bound of 1-2alpha. It shows that calibrated evidence inclusion and reliable verdicts are distinct properties: coverage holds across scorers, distractors, and seeds, while verdict accuracy tracks scorer quality and distribution shift. A live end-to-end pilot exposes how far retrieval-side failure can push verdicts past the calibration layer.

## Claims drawn from this source

- **CES calibrates support and refutation evidence sets separately.** Split-conformal thresholds tau per side give finite-sample inclusion coverage of at least 1-alpha on each side under exchangeability, with a joint Bonferroni bound of at least 1-2alpha (target joint 1-alpha by calibrating each side at alpha/2).
- **On VitaminC, coverage tracks nominal without test exposure.** Support coverage deviates from nominal by only 1.6 to 3.0 percentage points across alpha in {0.05,0.10,0.15,0.20,0.30}; refutation coverage is more conservative with largest deviation about 5.4 points at alpha=0.20. Empirically, joint contrastive coverage exceeds the bound and matches the product of per-side rates to within half a point.
- **CES matches a test-tuned fixed threshold's coverage-size frontier.** At coverage about 0.91, fixed-threshold at theta=0.10 uses on average 3.07 passages while CES at alpha=0.10 uses 3.26; CES achieves this with one calibration draw and a pointwise finite-sample guarantee, while the fixed threshold is an oracle constructed by sweeping theta against evaluation data.
- **Universal calibration trades set size for coverage.** Replacing the min-based nonconformity with a max-based one raises universal coverage from 0.457 to 0.916 at alpha=0.10 while increasing mean support-set size from 3.26 to 8.31 passages; on FEVER the change is smaller (0.766 to 0.879, 0.64 to 1.14 passages).
- **Distribution shift degrades coverage; group-stratified recalibration helps the support side.** Transfer to FEVER under-covers both sides: support falls 3-7 points below nominal (0.914, 0.833, 0.747) and refutation under-covers by up to 12.7 points (0.902, 0.815, 0.673). Group-stratified recalibration by first letter of the Wikipedia page name, with per-group thresholds when at least 30 calibration examples are available, recovers near-nominal support coverage at alpha=0.05 and substantially reduces the support gap at alpha=0.10 and 0.20, but does not address the refutation-side gap.
- **Coverage is stable across scorers; verdict accuracy is not.** Under a weaker roberta-large-mnli scorer, support coverage stays within 1.4-3.1 points of nominal (0.936, 0.877, 0.769) but sets grow (6.71 vs 3.26 passages) and verdict accuracy falls from 0.898 to 0.516; increasing the dominance margin delta raises selective accuracy from 0.901 to 0.929 under the default scorer but drops it from 0.516 to 0.363 under the weak scorer, where |Delta| is negatively associated with correctness (point-biserial -0.20 vs +0.33).
- **Cross-dataset transfer drifts; recalibration from the deployment distribution is required.** At alpha=0.10, within VitaminC calibration reaches 0.919, FEVER-to-FEVER stays below target at 0.833, and off-diagonal transfer drifts to 0.779 (FEVER to VitaminC) and 0.935 (VitaminC to FEVER); CES requires a labeled calibration draw from the deployment distribution, though recalibration is one quantile computation rather than a grid search.
- **The live end-to-end pilot shows the guarantee is conditional on retrieval.** On 60 VitaminC validation claims rephrased as questions with BM25 top-8 retrieval and Qwen2.5-7B-Instruct decomposition into 194 atomic claims, 176 atomic claims retrieve no supporting passage; on the small evidence-eligible subsets, inclusion is high (support 17/18, refutation 35/36), but verdict transfer is poor: 0.545 of claims with no labeled support are still labeled supp, and none of the 142 evidence-free claims trigger abstention.
