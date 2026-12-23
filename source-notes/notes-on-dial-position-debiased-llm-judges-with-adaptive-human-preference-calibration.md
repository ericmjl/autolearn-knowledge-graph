---
type: "source-note"
title: "Notes on: DIAL: Position-Debiased LLM Judges with Adaptive Human Preference Calibration"
raw: "dial-position-debiased-llm-judges-with-adaptive-human-preference-calibration"
url: "https://arxiv.org/html/2609.31215"
created_at: "2026-12-23T22:04:07Z"
updated_at: "2026-12-23T22:04:07Z"
---

# Notes on: DIAL: Position-Debiased LLM Judges with Adaptive Human Preference Calibration

- Source: [[dial-position-debiased-llm-judges-with-adaptive-human-preference-calibration]]
- Link: <https://arxiv.org/html/2609.31215>

## What it says

DIAL is a unified framework for position debiasing and human-preference calibration in multi-judge evaluation. It separates judge-specific position effects from latent LLM preferences, learns a shared consensus-plus-disagreement structure across judges, and calibrates that structure toward a latent human target using limited human comparisons. Theory covers identification, a first-order approximation-estimation tradeoff, fixed-weight inference, and GACV tuning of the LLM-human weight. Empirically, on 21 judges queried in both display orders across three benchmarks, DIAL stays robust to order imbalance and achieves strong human-aligned rankings with few human labels where the unrestricted human-only fit is not even finite.

## Claims drawn from this source

- **Order effects are identified separately from latent scores.** Judge-specific order effects are separable from latent scores via a rank criterion: the augmented comparison design [D_k, z_k] must have rank N, equivalently some cycle in the comparison multigraph has nonzero signed order sum. A pair queried under both display orders is the length-2 cycle.
- **Order averaging is generically misspecified.** Averaging probabilities across the two display orders attenuates preferences toward 1/2 whenever the order effect is nonzero, and the resulting averaged probabilities are not exactly representable by a single Bradley-Terry score vector, so averaging is not a substitute for debiasing.
- **Shared structure across judges: consensus plus rank-r disagreement.** The position-debiased score matrix admits a decomposition S = gamma mu^T + UV^T, where mu is the common LLM preference direction, gamma the judge loadings on it, and UV^T a rank-r heterogeneous disagreement with columns of V marking where judges systematically disagree.
- **Human calibration reduces N-1 free coordinates to d.** Holding the human score to the learned LLM space (d = 1 for consensus-only, d = r+1 for full-space), human estimation drops from N-1 free score coordinates to d calibration coordinates; the rank condition on human comparisons only needs to distinguish those d directions, so incomplete human coverage is tolerable.
- **Adaptive GACV tuning balances LLM and human evidence.** The LLM-human weight is tuned by GACV, approximating leave-one-human-out loss while retaining all LLM comparisons; without tuning, the anchored estimator plateaus under LLM misspecification while DIAL-Ada keeps improving.
- **Strong human-aligned rankings at small human budgets.** On 21 judges (18 open-weight via Ollama, 3 commercial) across Chatbot Arena, MT-Bench, and PandaLM, DIAL-Anc and DIAL-Ada achieve strong held-out Kendall tau even at small human-label budgets where the unrestricted human fit is not finite in every split; AtC gains only 0.017-0.056 tau over Human and stays within 0.013 of DIAL-Ada.
- **Real-data study yields over 410K judgments.** The real-data study collects over 410K judgments from 21 LLM judges across three benchmarks (20, 6, and 5 candidate models after preprocessing), each comparison queried in both display orders, as a resource for future studies of LLM-judge bias and human alignment.
