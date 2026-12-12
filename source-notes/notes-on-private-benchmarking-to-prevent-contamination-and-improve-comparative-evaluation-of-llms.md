---
type: "source-note"
title: "Notes on: Private Benchmarking to Prevent Contamination and Improve Comparative Evaluation of LLMs"
raw: "private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms"
url: "https://arxiv.org/html/2403.00393v1"
created_at: "2026-12-12T23:03:23Z"
updated_at: "2026-12-12T23:03:23Z"
---

# Notes on: Private Benchmarking to Prevent Contamination and Improve Comparative Evaluation of LLMs

- Source: [[private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms]]
- Link: <https://arxiv.org/html/2403.00393v1>

## What it says

The authors propose private benchmarking: keep the test dataset private from the model by keeping either the model weights or the dataset private, and audit the private benchmark remotely so the owner cannot pass a bad dataset off as good.

## Claims drawn from this source

- **Most open benchmarks have leaked into pretraining or fine-tuning data.** Surveys find 42% of reviewed papers may have inadvertently leaked benchmark data to GPT-3.5 and GPT-4 through API access mechanisms, a total of 4.7M benchmark samples across 263 benchmarks. Cross-lingual translations of English benchmarks can leak the original English source, and pretrained models can recover answers by cross-lingual transfer even when the multilingual set itself is clean.
- **Contamination also leaks through evaluation access paths, not just pretraining.** Indirect leakage happens when researchers evaluate via APIs whose usage policy permits model improvements from user interaction data. Heuristic detectors (post-release checks, web availability, masked-answer completion, membership inference, meaning-preserving perturbations) are not foolproof and fail in multilingual settings.
- **Private benchmarking has three trust scenarios.** Trusted model owner: evaluate via API and trust the publisher not to train on benchmarks. Trusted dataset owner: an open-source model is evaluated by the dataset owner hosting it. Trusted third party: a trusted environment hosts the evaluation of both model and benchmark. Detection-era approaches cannot guarantee this, so prevention by construction is needed.
- **TEE confidential computing hides weights and architecture while keeping the benchmark private.** Hub and spoke with Azure Confidential Computing, Google Confidential Computing, or AWS Nitro: model and benchmark are encrypted under the public key of the TEE, decrypted only inside, evaluated, and only the results are revealed. Both model weights and model architecture stay hidden from the benchmark owner.
- **Secure multi-party computation keeps everything private without trusting any party.** EzPC computes the evaluation through an interactive cryptographic protocol; unless the cryptography breaks (e.g., AES-128), no entity learns anything beyond the results. It assumes semi-honest participants and known architecture, with protocols that remove that assumption.
- **Auditing private benchmarks is possible by sampling.** An auditor samples kappa indices, the owner reveals those points, and the auditor tests each one; if all pass, at least alpha percent of the dataset is good except with probability roughly (alpha/100)^kappa. For a 95% guarantee, 100 points suffice, with failure probability about 0.006.
- **Commitments and zero-knowledge proofs extend auditing to malicious owners.** A somewhat-honest owner commits cryptographically to every data point, so sampled openings cannot be swapped after the audit; the same commitment binds the evaluation phase, with a zero-knowledge proof that the committed benchmark is the one evaluated, or simply the TEE receiving the commitment and opening.
