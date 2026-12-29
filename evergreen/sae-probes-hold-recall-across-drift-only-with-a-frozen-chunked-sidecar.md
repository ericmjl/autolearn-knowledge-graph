---
type: "evergreen"
title: "SAE probes hold recall across drift only with a frozen chunked sidecar"
created_at: "2026-12-29T20:04:44Z"
updated_at: "2026-12-29T20:04:44Z"
inputs: ["notes-on-deploying-interpretability-to-production-with-rakuten-sae-probes-for-pii-detection", "probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix"]
provenance_urls: ["https://www.goodfire.com/research/rakuten-sae-probes-for-pii-detection", "https://learnmechinterp.com/topics/probes-in-production/", "https://arxiv.org/html/2506.10805v1", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["When a probe's recall envelope collapses under sequence-length drift, can production detect the drift from traffic alone, or does it need a fixed recall audit cadence?"]
---

# SAE probes hold recall across drift only with a frozen chunked sidecar

Agent synthesis

Probes hold recall across synthetic-to-real drift only when the probe architecture controls the input, not when traffic alone carries the guardrail. The architecture from the Rakuten deployment is frozen-sidecar, chunked, and cheap: a frozen Llama 3.1 8B sidecar runs in parallel with the primary model, activations are harvested at an intermediate layer in 128-token sections with 32 tokens of overlap, and a random-forest classifier over sparse autoencoder feature activations predicts token-level PII. That setup is what lets SAE probes beat raw activation probes in format, length, and class-distribution shift, and in Japanese and label-noise settings, not any property of the model itself (see: [[notes-on-deploying-interpretability-to-production-with-rakuten-sae-probes-for-pii-detection|the Rakuten SAE-probe deployment]]).

The generalization gain is real and measured: the SAE probe matched the fine-tuned DeBERTa baseline on exact-match coverage and nudged below it on partial match, with F1 up from 51% to 96% against the same model as a black-box judge, and ran 10-500x cheaper than GPT-5 Mini and Claude Opus 4.1 guardrails. The aggregation-side point from [[probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|probe recall collapses under sequence-length drift]] makes the same shape of argument: a fixed softmax average dilutes concentrated signal, so the fix sits in the aggregation and chunking architecture rather than in recall tuning or in training on longer contexts, which costs 22x.

Traffic alone cannot vet that envelope. A drift detector, a canary or a batch-trend line, tells you that the regime changed, not whether the probe still sees the harmful tokens. A probe that drops from strong to a coin flip under a format or length shift is the same failure the aggregation-side argument names: the architecture fixes the mean, but the recall guarantee is a measured property of the live cascade. The honest instrument is a fixed recall audit against a held-out set that mirrors the deployed distribution, re-run on a cadence tied to drift alarms rather than trusted from traffic volume alone. The Rakuten result shows that the architecture can transfer; it does not show that the transfer is stable, so production keeps the audit even when the probe keeps passing.

Keep the probe as an architectural decision, and the recall envelope as a schedule-verified property: chunk the input, freeze the sidecar, prefer SAE features when the shift is wider than the training data, and re-verify recall on a drift-triggered audit instead of from traffic alone (see: [[probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|probe recall collapses under sequence-length drift]]). Gate the release on the audit, not on the probe's passing default.

## Where it comes from

- [[notes-on-deploying-interpretability-to-production-with-rakuten-sae-probes-for-pii-detection|Deploying Interpretability to Production with Rakuten: SAE Probes for PII Detection]]

## What this builds on

- [[probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]]
