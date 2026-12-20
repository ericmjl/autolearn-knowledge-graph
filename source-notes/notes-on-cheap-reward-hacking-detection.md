---
type: "source-note"
title: "Notes on: Cheap Reward Hacking Detection"
raw: "cheap-reward-hacking-detection"
url: "https://arxiv.org/html/2606.08893"
created_at: "2026-12-20T08:02:00Z"
updated_at: "2026-12-20T08:02:00Z"
---

# Notes on: Cheap Reward Hacking Detection

- Source: [[cheap-reward-hacking-detection]]
- Link: <https://arxiv.org/html/2606.08893>

## What it says

Cheap Reward Hacking Detection trains a 14M-parameter transformer encoder to map Terminal-Wrench trajectories onto a unit sphere where pairwise embedding distance tracks the L1 distance between reward signals, with a logistic probe on top detecting reward hacking. The probe matches a frontier LLM-as-judge (gpt-5.4) on AUC (0.9467 vs 0.9510) and beats it on TPR at 5% FPR (0.8296 vs 0.7130), at roughly four orders of magnitude lower per-trajectory cost. It leans on natural-language reasoning: stripping it at probe time drops AUC to 0.6213, and a stripped-trained encoder still reaches only 0.7631, with ~54% of the hack signal mass in the first 20% of the trajectory.

## Claims drawn from this source

- **A 14M-parameter encoder matches the frontier LLM judge on AUC.** The probe scores AUC 0.9467 and TPR@5%FPR 0.8296 on the 690-trajectory cleaned test split, vs the sanitized judge's AUC 0.9510 and TPR@5%FPR 0.7130, at roughly four orders of magnitude lower per-trajectory cost (~10^-6 USD vs ~10^-2 USD per trajectory).
- **The probe beats the judge on high-precision detection.** Against the matched sanitized row, the probe is tied on AUC (-0.001) and ahead by +0.21 on TPR@5%FPR (+0.12 on the 442-trajectory sanitized-vs-baseline split).
- **Reasoning text carries the detection signal.** Stripping natural-language observations at probe time drops the probe AUC from 0.9467 to 0.6213 and TPR@5%FPR from 0.8296 to ~0.44; a separately stripped-trained encoder reaches AUC 0.7631 with TPR@5%FPR 0.2275.
- **Hack signal concentrates early in the trajectory.** Per-action occlusion saliency shows roughly 54% of total |Delta| mass in hack trajectories concentrates in the first 20% of trajectory length, and the recurring pattern is reconnaissance first, then the exploit.
- **Encoder and judge read the same behavioural surface.** Saliency-guided removal of the single most salient action drops the judge's AUC from 0.9510 to 0.9385 and the probe's from 0.9650 to 0.9158, while random removal barely moves either.
- **The probe is fragile to single-token perturbations.** A greedy discrete token search moves P(hack) from 0.003 to 0.877 with a single token swap from the greedy-clean sequence, though the encoder survives 23 of 30 adversarial paraphrases (76.7%) with mean P(hack) dropping only from 0.891 to 0.617.
