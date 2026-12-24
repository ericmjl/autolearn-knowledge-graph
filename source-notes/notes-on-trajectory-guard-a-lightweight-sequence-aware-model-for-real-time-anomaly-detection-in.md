---
type: "source-note"
title: "Notes on: Trajectory Guard -- A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI"
raw: "trajectory-guard-a-lightweight-sequence-aware-model-for-real-time-anomaly-detection-in"
url: "https://arxiv.org/abs/2601.00516"
created_at: "2026-12-24T21:02:15Z"
updated_at: "2026-12-24T21:02:15Z"
---

# Notes on: Trajectory Guard -- A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI

- Source: [[trajectory-guard-a-lightweight-sequence-aware-model-for-real-time-anomaly-detection-in]]
- Link: <https://arxiv.org/abs/2601.00516>

## What it says

Trajectory Guard is a lightweight anomaly detector for multi-step agent plans. It pairs a Siamese Recurrent Autoencoder with a hybrid loss that jointly learns task-trajectory alignment via contrastive learning and sequential validity via reconstruction, so it can catch a wrong plan for the task and a malformed plan structure in the same model. On synthetic perturbations and real-world failure sets (RAS-Eval security audits, Who&When multi-agent systems), it reaches F1 of 0.88-0.94 on balanced sets and recall of 0.86-0.92 on imbalanced external benchmarks, at 32 ms inference latency, 17-27x faster than LLM Judge baselines. The paper positions this as real-time safety verification in production deployments rather than an end-of-run summary.

## Claims drawn from this source

- **Mean-pooling and contrastive-only methods are ill-suited to agent trajectories.** Mean-pooling embeddings dilutes anomalous steps, while contrastive-only approaches ignore sequential structure; standard unsupervised methods on pre-trained embeddings achieve F1-scores no higher than 0.69.
- **Trajectory Guard uses one model for two failure modes.** A Siamese Recurrent Autoencoder with a hybrid loss jointly learns task-trajectory alignment via contrastive learning and sequential validity via reconstruction, enabling unified detection of both wrong-plan-for-this-task and malformed-plan-structure failures.
- **Balanced benchmarks reach F1 0.88-0.94.** The authors report F1-scores of 0.88-0.94 on balanced sets spanning synthetic perturbations and real-world failures from security audits (RAS-Eval) and multi-agent systems (Who&When).
- **Imbalanced external benchmarks reach recall 0.86-0.92.** On imbalanced external benchmarks, recall is 0.86-0.92.
- **Inference runs in 32 ms, far faster than LLM judges.** At 32 ms inference latency, Trajectory Guard runs 17-27x faster than LLM Judge baselines, enabling real-time safety verification in production deployments.
