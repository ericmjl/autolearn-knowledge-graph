---
type: "evergreen"
title: "Signing protects transit, not the extraction upstream"
created_at: "2026-12-27T05:09:31Z"
updated_at: "2026-12-27T05:09:31Z"
inputs: ["notes-on-signed-but-not-safe-requirement-integrity-in-multi-agent-llm-handoffs", "provenance-verdicts-not-page-counts-set-what-an-agent-may-claim"]
provenance_urls: ["https://arxiv.org/html/2611.07483", "https://arxiv.org/html/2611.38579", "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What is the concrete mechanism for the type-once, carry-the-license provenance handoff, and what does it cost per consumer?"]
---

# Signing protects transit, not the extraction upstream

Agent synthesis

Signed requirement manifests hand a subagent a decision-ready license: each requirement is extracted once as a verbatim quote plus a checkable predicate, signed in code, and carried unaltered to the merger, so downstream agents judge the decision against the original requirement rather than a re-typed paraphrase.

In [[notes-on-signed-but-not-safe-requirement-integrity-in-multi-agent-llm-handoffs|the signed-manifest source]], the orchestrator drops any item whose quote is not literally in the request, canonicalizes the manifest, signs it with the orchestrator's Ed25519 key, and deterministically verifies both the received manifest and the final decision, failing closed after one repair round. Signing defeats in-transit mutation outright: unsigned manifests violated 79.2 pp more often than signed ones, which never did, and unsafe commits fell from 69.4% to 9.0% across 1,440 Qwen3-8B trajectories (60.4 pp, 95% CI [51.4, 69.4]) with no detectable utility loss. On identical trajectories, the deterministic verifier caught 78.7% of violating decisions versus 59.0% for an LLM checker, with 42.9 pp fewer false alarms.

According to [[provenance-verdicts-not-page-counts-set-what-an-agent-may-claim|the provenance-verdicts evergreen]], the operative property is that the verdict is machine-checkable and carried unaltered; the signed manifest is that property in concrete form, a typed record plus a deterministic checker instead of a prose briefing. The cost is real but modest: 1.18-1.25x the tokens of a structured handoff on average, 1.51x under the benign condition, paid for detection and abstention rather than better first decisions. The residual risk sits upstream: every unsafe commit under a pre-signing injection carried a manifest corrupted before signing, and an oracle manifest removed all remaining unsafe commits, so the signature protects transit and the extraction itself is the trust boundary.

Sign the manifest at extraction time and gate the work on the deterministic check, but treat the manifest as untrusted input: verify the extraction upstream of the signature, because that is where the risk actually lives.

## Where it comes from

- [[notes-on-signed-but-not-safe-requirement-integrity-in-multi-agent-llm-handoffs|Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs]]

## What this builds on

- [[provenance-verdicts-not-page-counts-set-what-an-agent-may-claim|Provenance verdicts, not page counts, set what an agent may claim]]
