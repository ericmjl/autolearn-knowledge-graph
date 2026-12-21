---
type: "source-note"
title: "Notes on: GitHub - RuneLabAI/linear-probe-transfer: Code, verified metrics, and pre-registration records for \"Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer\" (RuneLab.ai & Boğaziçi University)"
raw: "github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records"
url: "https://github.com/RuneLabAI/linear-probe-transfer"
created_at: "2026-12-21T21:03:25Z"
updated_at: "2026-12-21T21:03:25Z"
---

# Notes on: GitHub - RuneLabAI/linear-probe-transfer: Code, verified metrics, and pre-registration records for "Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer" (RuneLab.ai & Boğaziçi University)

- Source: [[github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records]]
- Link: <https://github.com/RuneLabAI/linear-probe-transfer>

## What it says

A cross-model linear-probe transfer pipeline across six dense and hybrid language models from four families (Qwen, Gemma, Llama 3.1, OLMo 3) over 30 directed pairs. Maps a frozen source probe onto unseen targets with only unlabeled anchor prefill activations: Orthogonal Procrustes rotations retain 94%-99.5% matched native above-chance AUROC on core input-property tasks and beat full multi-layer global Relative Representations by +0.11 matched logistic and +0.19 matched mean-shift AUROC. Zero-hyperparameter mean-shift probes (gamma = 1.0) transfer best across hh-rlhf, XSTest, TruthfulQA, and MATH-500. Ridge, ResMLP, MLP, and RBF Kernel Ridge maps fit the rotation better in validation (R^2 0.58-0.66 vs 0.41, cosine 0.77-0.81 vs 0.65) yet transfer worse, because anisotropic shrinkage compresses Q4 anchor modes 7.1x harder than Q1 and lowers target probe cosine 3.1x-6.7x (0.065-0.141 vs 0.434).

## Claims drawn from this source

- **Orthogonal Procrustes retains 94%-99.5% matched native AUROC.** With 600-sentence Orthogonal Procrustes rotations, probes mapped across six models and 30 directed pairs retain 94%-99.5% of the matched native above-chance AUROC on core input-property tasks.
- **Orthogonal Procrustes beats global Relative Representations.** Folded Procrustes beats full multi-layer global Relative Representations by +0.11 matched logistic and +0.19 matched mean-shift AUROC on canonical all-30 SQuAD, with +0.1076 matched logistic (CI [+0.0514, +0.1980]).
- **Zero-hyperparameter mean-shift probes transfer best.** Across hh-rlhf, XSTest, TruthfulQA, and MATH-500, zero-hyperparameter mean-shift probes (gamma = 1.0) transfer best, +0.054 over source-CV L2-logistic probes with two-way cluster CI > 0.
- **Better map-side fit does not transfer better.** At 20,000 anchors Ridge, ResMLP, MLP, and RBF Kernel Ridge beat Scaled Procrustes in validation R^2 (0.58-0.66 vs 0.41) and cosine (0.77-0.81 vs 0.65) yet trail Orthogonal Procrustes on every core task.
- **Anisotropic shrinkage distorts target directions.** At 20,000 anchors, Ridge and nonlinear maps compress Q4 anchor modes 7.1x harder than Q1 and lower target probe cosine 3.1x-6.7x (0.065-0.141 vs 0.434).
- **Transfer folds into a single target dot product.** A frozen source mean-shift probe folds into one 16 KB fp32 target-space dot product at serving time, with 0 MB extra VRAM.
- **Transfer holds across four families and 30 directed pairs.** The pipeline covers Qwen, Gemma, Llama 3.1, and OLMo 3, with 16 pre-registered evaluations (v3-v9b) backing the canonical, in-domain, and two-way bootstrap results.
- **In-domain and OOD limits are honestly flagged.** Short-trained last-token probes drop on 4K-token indirect injections (0.72 l2_lr / 0.76 mean_shift vs 0.84 TF-IDF) and 20-query adaptive suffix evasion (0.99 to 0.95 AUROC); a 4-layer zero-VRAM ensemble cuts loss by 35%.
