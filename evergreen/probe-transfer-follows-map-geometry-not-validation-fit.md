---
type: "evergreen"
title: "Probe transfer follows map geometry, not validation fit"
created_at: "2026-12-21T21:11:16Z"
updated_at: "2026-12-21T21:11:16Z"
inputs: ["notes-on-github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records", "construction-validity-does-not-guarantee-a-probe-fires-pre-action"]
provenance_urls: ["https://github.com/RuneLabAI/linear-probe-transfer", "https://arxiv.org/html/2606.30449", "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors", "https://www.goodfire.com/blog/probe-monitors-101"]
refutation_status: "untested"
answers_questions: ["Why does a pre-action probe validated on construction data fail in-context, and what would make it transfer?"]
---

# Probe transfer follows map geometry, not validation fit

Agent synthesis

A probe that transfers cleanly across models is decided by map geometry, not by validation fit. According to [[notes-on-github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records|the linear-probe transfer source]], a frozen source probe can move onto a target model of any width with only unlabeled anchor prefill activations and fold into one target-space dot product (16 KB fp32, 0 MB extra VRAM), while Orthogonal Procrustes rotations retain 94% to 99.5% of matched native above-chance AUROC on the core input-property tasks. The harder-fitted maps transfer worst. At 20,000 anchors, Ridge, ResMLP, MLP, and RBF Kernel Ridge all beat Scaled Procrustes in validation R^2 (0.58 to 0.66 vs 0.41) and cosine (0.77 to 0.81 vs 0.65), yet they trail Orthogonal Procrustes on every core task, because anisotropic shrinkage compresses Q4 anchor modes 7.1x harder than Q1 and drops target probe cosine 3.1x to 6.7x (0.065 to 0.141 vs 0.434). Zero-hyperparameter mean-shift probes (gamma = 1.0) also transfer best, ahead of source-CV L2-logistic probes by +0.054 across hh-rlhf, XSTest, TruthfulQA, and MATH-500, with two-way cluster CI above zero.

The map that fits the validation set best is not the map that preserves the probe's direction. A Ridge or nonlinear fit can hug the validation set while rotating the source signal toward the target's high-variance modes, which is exactly the shrinkage that lowers SNR on held-out states. An orthogonal map keeps the angle structure intact, so the folded target head stays aligned with the source. In [[notes-on-github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records|the linear-probe transfer source]], folded Procrustes also beats full multi-layer global Relative Representations by +0.11 matched logistic and +0.19 matched mean-shift AUROC, with paired 4-task deltas whose two-way 95% CIs stay strictly positive.

The monitor-side evidence in [[construction-validity-does-not-guarantee-a-probe-fires-pre-action|the probe-firing evergreen]] is the same defect: an AUC 1.000 disposition direction on Qwen2.5-Coder separates the insecure fine-tune from the base yet crosses its midpoint threshold in 0 of 143 audited pre-action contexts and 0 of 342 prefill rows. A probe can separate classes on its construction population and still never fire in the states where the alert must act: validation never sees the target model's state space, so a direction fitted on source states is not a direction the target can express.

Transfer is real but partial, per [[notes-on-github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records|the linear-probe transfer source]]. Short-trained last-token probes drop on 4K-token indirect injections (0.72 to 0.76 vs 0.84 TF-IDF) and on 20-query adaptive suffix evasion (0.99 to 0.95 AUROC), even though a 4-layer zero-VRAM ensemble cuts that loss by 35%. In [[construction-validity-does-not-guarantee-a-probe-fires-pre-action|the probe-firing evergreen]], the fix has the same shape: require the probe to survive scenario and action generalization before it sits on the eligibility path, never merely AUC on its own construction split.

Require an Orthogonal Procrustes-style map built from unlabeled anchors, a zero-hyperparameter mean-shift probe, and a held-out transfer test before trusting a probe on a new model or context. Where the states sit far outside the training domain, treat the probe as a filter with a known failure budget, not a gate. (see: [[construction-validity-does-not-guarantee-a-probe-fires-pre-action|construction validity does not guarantee a probe fires pre-action]])

## Where it comes from

- [[notes-on-github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records|GitHub - RuneLabAI/linear-probe-transfer: Code, verified metrics, and pre-registration records for "Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer" (RuneLab.ai & Boğaziçi University)]]

## What this builds on

- [[construction-validity-does-not-guarantee-a-probe-fires-pre-action|Construction validity does not guarantee a probe fires pre-action]]
