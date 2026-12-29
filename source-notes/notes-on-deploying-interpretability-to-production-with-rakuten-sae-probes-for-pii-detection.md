---
type: "source-note"
title: "Notes on: Deploying Interpretability to Production with Rakuten: SAE Probes for PII Detection"
raw: "deploying-interpretability-to-production-with-rakuten-sae-probes-for-pii-detection"
url: "https://www.goodfire.com/research/rakuten-sae-probes-for-pii-detection"
created_at: "2026-12-29T20:01:24Z"
updated_at: "2026-12-29T20:01:24Z"
---

# Notes on: Deploying Interpretability to Production with Rakuten: SAE Probes for PII Detection

- Source: [[deploying-interpretability-to-production-with-rakuten-sae-probes-for-pii-detection]]
- Link: <https://www.goodfire.com/research/rakuten-sae-probes-for-pii-detection>

## What it says

Goodfire's Nam Nguyen et al. partnered with Rakuten to evaluate interpretability-based probes for PII detection on a multilingual (English and Japanese) AI agent platform, comparing SAE probes, activation probes, attention probes, and a fine-tuned DeBERTa baseline across a synthetic-to-real production distribution shift. SAE probes (probe classifiers over sparse autoencoder feature activations from a frozen Llama 3.1 8B sidecar) generalized best to real data and were deployed by Rakuten as the first known enterprise application of SAEs for language model guardrails.

## Claims drawn from this source

- **SAE probes generalize best across the synthetic-to-real production shift.** SAE probes outperformed activation probes and attention probes on real production data, which is substantially off-distribution in format, length, and PII class distribution; the papers' largest robustness gap was against raw activation probes, though attention probes also faulted on OOD performance despite sweeps.
- **Probes match fine-tuned baselines and beat black-box judges at a fraction of the cost.** The SAE probe matched the fine-tuned DeBERTa baseline on exact match while slightly underperforming on partial match, and ran 10-500x cheaper than LLM-as-judge setups (GPT-5 Mini and Claude Opus 4.1) with comparable accuracy. Visible white-box performance was about double the black-box output: probing the same Llama 3.1 8B model raised F1 from 51% to 96% at the same or lower cost.
- **Sequence-length control is built into the probe design.** Inputs are chunked into 128-token sections with 32 tokens of overlap and one forward pass per chunk; this mitigates the growing norm of activations as context length increases, a failure that otherwise hurts probe generalization.
- **SAE probes stay robust under label noise and non-English settings.** Across label-corruption percentages (1% to 50%), SAE probes generally outperformed activation probes in both English-only and multilingual/Japanese settings; on English-only on-distribution data the two were roughly comparable, but under shift and noise the SAE advantage held.
- **Probes act as an add-on toolkit instead of retraining a guardrail.** Because probes are lightweight, adaptable, and require minimal training data, new probes can be added on an already-probed sidecar model with negligible marginal inference cost while retaining existing probe performance; the SAE features are also interpretable for validation and debugging.
- **Rakuten deployed SAE probes for production guardrails.** The SAE probes detected PII in user-generated messages to Rakuten's AI agent so it can be filtered before further processing; this is the first known enterprise application of SAEs for language model guardrails, used on all interactions.
