---
type: "source-note"
title: "Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings"
raw: "cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings"
url: "https://jianyuh.github.io/security/llm/2026/08/15/Cracking-The-Vault-Encrypted-Reasoning-Extraction.html"
created_at: "2026-12-05T16:01:37Z"
updated_at: "2026-12-05T16:01:37Z"
created: "2026-12-05T16:01:37Z"
date: "2026-12-05"
---
- Archived full text: [[cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Full archived text, with credits]]
- Link: <https://jianyuh.github.io/security/llm/2026/08/15/Cracking-The-Vault-Encrypted-Reasoning-Extraction.html>

## What it says

The article audits how frontier LLMs hand encrypted reasoning blocks to clients and why a single global key makes them portable across sessions, users, and model siblings. It covers the extraction protocol (fuzzy decoding via small sibling models), the four attack vectors, the style-drift findings, and a staged mitigation framework from cryptographic binding to stateful server-side storage.

## Claims drawn from this source

- **A single global key across model families is the root cause of portable reasoning.** The audit found AEAD envelopes using one global key for encryption and authentication across model families, a single point of failure that invalidates the confidentiality claim and yields in-session/cross-session, cross-user, and cross-model tiers.
- **Security equals the least-hardened sibling model.** Frontier models are hardened with anti-distillation and refusal training, but optimized siblings for cost and latency lack the same guardrails while sharing the same key; two injection schemes (current assistant turn or past turns) coerce the weaker model to copy the reasoning verbatim.
- **Extraction is high-fidelity, not a paraphrase.** Fidelity is audited against API-reported token counts treated as ground truth; across 120 Codeforces problems, extracted token counts track reported counts almost exactly.
- **Decoding 10,000 proprietary traces costs roughly $720.** The article reports decoding 10,000 traces costs about $720 using a small sibling, making capability distillation by far the cheapest attack vector.
- **315,320 thinking blocks leaked PII and credentials from public repositories.** An audit of blocks scraped from public repos found 1,028 leakage events across 6,708 sessions involving 912 distinct artifacts, including 62 API keys, 33 passwords, and 24 access tokens.
- **Output-level safety review measures the wrong artifact.** Decoded traces expose a safe-answer/unsafe-reasoning split: the visible answer can pass filters while the hidden trace carries the harmful detailed reasoning.
- **A four-token prefix can shift open-weight models into frontier-style reasoning.** Prefilling Kimi-K3 and GLM-5.2 with 4 tokens of frontier reasoning collapses reasoning length (Kimi-K3 from 5.7k to 2.5k tokens), lifts STEM Best-of-k overlap by 0.15, and is detected by classifiers with AUC 0.94 (GLM-5.2) and 0.93 (Kimi-K3).
- **Mitigations are ordered from cheap to robust.** Bind AEAD associated data to user_id and session_id to close tier 2, reject foreign-model envelopes at the gateway to close tier 3, Merkle-chain session blocks for ordinality and integrity to close tier 1, and move to stateful server-side storage to eliminate the client-side asset entirely.

## Entities mentioned

- [[Entities/Concept/aead-envelopes|AEAD envelopes]] (Concept)
- [[Entities/Concept/global-key|global key]] (Concept)
- [[Entities/Concept/portable-reasoning|portable reasoning]] (Concept)
- [[Entities/Method/extraction-protocol|extraction protocol]] (Method)
- [[Entities/Method/fuzzy-decoding|fuzzy decoding]] (Method)
- [[Entities/Tool/glm-5.2|GLM 5.2]] (Tool)
- [[Entities/Tool/kimi-k3|Kimi K3]] (Tool)
- [[Entities/Dataset/codeforces-problems|Codeforces problems]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/best-of-k-overlap|Best-of-k overlap]] (Metric)
- [[Entities/Paper/cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]] (Paper)
