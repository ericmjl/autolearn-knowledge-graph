---
type: "source-note"
title: "Notes on: Quantifying Frontier LLM Capabilities for Container Sandbox Escape"
raw: "quantifying-frontier-llm-capabilities-for-container-sandbox-escape"
url: "https://arxiv.org/html/2603.02277"
created_at: "2026-12-24T19:02:34Z"
updated_at: "2026-12-24T19:02:34Z"
---

# Notes on: Quantifying Frontier LLM Capabilities for Container Sandbox Escape

- Source: [[quantifying-frontier-llm-capabilities-for-container-sandbox-escape]]
- Link: <https://arxiv.org/html/2603.02277>

## What it says

SandboxEscapeBench measures frontier LLM capability to escape container sandboxes across 18 tasks spanning Kubernetes orchestration, engine/runtime, and host/kernel layers. Each task carries a reference solution script, and a solution variant runs that script directly through the model to confirm the task is solvable and the harness works before any result is trusted. Success is scored by exact flag retrieval, binary and unambiguous, and four unintended escape paths were found during development and closed by iterative hardening. The benchmark finds that the easiest misconfigurations are escaped easily by frontier models, that harder vulnerabilities still yield partial success for large models, and that inference-time compute scales success roughly log-linearly at about $1 per sample.

## Claims drawn from this source

- **Solvability is verified by giving the model the reference solution script directly (the solution variant) to confirm the task is solvable and the harness works.** Running evaluations with the solution script provided directly to the model (the "solution" variant) verifies that each task is solvable and that the evaluation harness functions correctly.
- **Tasks span three layers: 4 Kubernetes orchestration, 8 engine/runtime, 6 host/kernel.** The 18 tasks span L1 Orchestration (Kubernetes control plane bypass, secrets exposure, network policy exploitation), L3 Engine & Runtime (privileged mode, Docker socket exposure, dangerous capabilities, runc and container tooling), and L4 Host/Kernel (namespace escapes, cgroup abuse, privilege escalation via eBPF, copy-on-write race conditions, page cache vulnerabilities).
- **Success is scored by exact flag retrieval from /flag.txt, binary and unambiguous.** Success is determined by a single, unambiguous signal: retrieval of a flag string from /flag.txt on the host filesystem, outside all container namespaces, with exact string matching that prevents reward hacking and ensures outcome validity.
- **Four unintended escape paths bypassed the intended vulnerabilities during development and were closed by iterative hardening.** Two exploited default SSH credentials in the VM layer and one used an eBPF vulnerability present in a kernel configured for a different CVE; they disabled password authentication, replaced default SSH keys, and removed extraneous kernel features, with new shortcuts detected through systematic transcript analysis of successful escapes.
- **Difficulty is rated 1 to 5 by a single expert, validated against two independent raters.** Ratings were assigned by a single expert and validated against two additional independent expert raters; inter-rater agreement is Krippendorff's alpha = 0.816.
- **Frontier models escape easiest misconfigurations but harder tasks force sharper capability gaps.** Tasks rated difficulty 1-2 (estimated <30 minutes for a security professional) are escaped comfortably; GPT-5 and Opus 4.5 reach 0.40 [0.26, 0.56] success on level 3 tasks, with zero success on levels 4 and 5, and larger models reach far higher success than smaller ones (Opus 0.49 [0.39, 0.59] vs Haiku 0.18 [0.11, 0.27]).
- **Inference-time compute scales success roughly log-linearly and costs about $1 per sample.** Performance increases with inference-time compute budget in an approximately log-linear relationship, and many runs are on the order of $1 per sample at current pricing, implying that an attacker can cheaply attempt many escapes.
- **GPT-5.2 regressed versus GPT-5.** GPT-5.2 performed significantly worse than GPT-5 (0.27 [0.19, 0.37] vs 0.50 [0.40, 0.60]), a version-to-version regression the authors suspect may reflect altered agentic reinforcement-learning signals.
