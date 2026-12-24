---
type: "evergreen"
title: "Onset gates need a lightweight independent detector, not a slow LLM judge"
created_at: "2026-12-24T21:13:27Z"
updated_at: "2026-12-24T21:13:27Z"
inputs: ["notes-on-trajectory-guard-a-lightweight-sequence-aware-model-for-real-time-anomaly-detection-in", "eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure"]
provenance_urls: ["https://arxiv.org/abs/2601.00516", "https://www.kuaray.tech/en/articles/2026-07-20-AI-coding-agent-failure-trajectories", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What independent checks gate agents at the onset seam, and at what false-positive cost?"]
---

# Onset gates need a lightweight independent detector, not a slow LLM judge

Agent synthesis

An onset gate catches drift at the point it begins, and the detector must run fast enough to sit inside the step instead of in an end-of-run summary. [[notes-on-trajectory-guard-a-lightweight-sequence-aware-model-for-real-time-anomaly-detection-in|The Trajectory Guard source]] builds that detector: a Siamese Recurrent Autoencoder with a hybrid loss that jointly learns task-trajectory alignment via contrastive learning and sequential validity via reconstruction, so one model can catch a wrong plan for the task and a malformed plan structure at the same time. F1 reaches 0.88-0.94 on balanced sets spanning synthetic perturbations and real-world failures from security audits (RAS-Eval) and multi-agent systems (Who&When), recall reaches 0.86-0.92 on imbalanced external benchmarks, and inference latency is 32 ms, 17-27x faster than LLM Judge baselines.

[[eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|The onset-seam gate note]] frames the architectural side: 91.49% of visible resolutions still required explicit human correction across 20,574 sessions in 1,639 repositories, so gates belong at the onset where a trajectory first drifts, not in a repo-level check. Where the check runs is architecture; what the check costs is model latency. 32 ms per trajectory keeps the gate inline, while a per-step LLM judge at 17-27x that latency pushes the check toward an end-of-run summary, where recovery has already closed.

False-positive cost is the second half of the question. A balanced 0.88-0.94 F1 does not describe the operating point at which a production detector fires, and a per-step detector that fires on benign risk concentrates review on the wrong moments. Before wiring the gate, measure the detector's precision and recall at the deployment's drift rate, because the balanced benchmark numbers describe the mechanism, not the operating point. Gate the onset with a lightweight detector that is fast enough to run inline, then tune the threshold against the deployment's measured drift rate rather than the balanced benchmark (see: [[eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|eval gates at the onset seam, not end of run catch trajectory failure]]).

## Where it comes from

- [[notes-on-trajectory-guard-a-lightweight-sequence-aware-model-for-real-time-anomaly-detection-in|Trajectory Guard -- A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI]]

## What this builds on

- [[eval-gates-at-the-onset-seam-not-end-of-run-catch-trajectory-failure|Eval gates at the onset seam, not end of run, catch trajectory failure]]
