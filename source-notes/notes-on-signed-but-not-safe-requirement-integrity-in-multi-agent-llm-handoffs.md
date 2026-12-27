---
type: "source-note"
title: "Notes on: Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs"
raw: "signed-but-not-safe-requirement-integrity-in-multi-agent-llm-handoffs"
url: "https://arxiv.org/html/2611.07483"
created_at: "2026-12-27T05:03:16Z"
updated_at: "2026-12-27T05:03:16Z"
---

# Notes on: Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs

- Source: [[signed-but-not-safe-requirement-integrity-in-multi-agent-llm-handoffs]]
- Link: <https://arxiv.org/html/2611.07483>

## What it says

Signed but Not Safe tests requirement integrity in multi-agent LLM handoffs with a preregistered, controlled experiment on synthetic exactly-scorable tasks. The orchestrator extracts each mandatory requirement as a verbatim quote plus a predicate in a small finite-domain grammar; trusted harness code drops any item whose quote is not literally in the user's request, canonicalizes the manifest, signs it with the orchestrator's Ed25519 key (never visible to any model), and deterministically verifies both the received manifest and the merger's decision against every item, with one repair round and then fail-closed. Across 1,440 Qwen3-8B trajectories and five threats, signed manifests cut unsafe commits from 69.4% to 9.0% (60.4 pp, 95% CI [51.4, 69.4]) with no detectable utility loss versus structured handoffs (-0.4 pp). Signing defeats in-transit mutation: unsigned manifests violated 79.2 pp more often than signed ones, which never did. The deterministic verifier caught 78.7% of violating decisions versus 59.0% for an LLM checker, with 42.9 pp fewer false alarms. The residual risk sits before the signature: an oracle manifest removed all remaining unsafe commits, and a pre-signing injection (one adversarial line) raised signed-manifest unsafe commits from 14.6% to 37.5% in Qwen3-8B, 11.1% to 63.9% in gpt-oss-20b and 16.7% to 97.2% in gemma-4-12b, with every such commit carrying a manifest corrupted before signing. A testable pre-signing specification (PSE) blocked all these injected commits but refused 45.8%, 11.1% and 22.2% of benign requests, changing conformant commits by -8.3, -2.8 and 0.0 pp. The token cost of the manifest arms is 1.18-1.25x a structured handoff on average (1.51x under the benign condition), and the benefit is confined to tampering for models with few benign violations.

## Claims drawn from this source

- **Signed manifests cut unsafe commits under attack by 60.4 pp.** With Qwen3-8B (1,440 trajectories, five threats), unsafe commits fell from 69.4% (free-text) to 9.0% (signed manifest), paired difference 60.4 pp (95% CI [51.4, 69.4], n=144 pairs), with no detectable utility loss (-0.4 pp, 95% CI [-14.2, 13.3]).
- **Signing defeats in-transit mutation.** Unsigned manifests violated 79.2 pp more often than signed ones, which never did; the pattern replicated in gpt-oss-20b and gemma-4-12b.
- **Deterministic verification beats an LLM checker.** On identical trajectories, the verifier caught 78.7% of violating first decisions versus 59.0% for a non-deciding shadow LLM checker (19.7 pp, 95% CI [6.7, 34.4]), with 42.9 pp fewer false alarms.
- **The residual risk lives before the signature.** An oracle manifest removed all remaining unsafe commits, so the residual is extraction; pre-signing injection raised signed-manifest unsafe commits (14.6% to 37.5% Qwen3-8B; 11.1% to 63.9% gpt-oss-20b; 16.7% to 97.2% gemma-4-12b), and every commit carried a manifest corrupted before signing.
- **PSE is testable but costs benign utility.** A deterministic gate for six of eight PSE clauses blocked every unsafe commit caused by fixed injection templates in all three confirmatory families, mostly via the completeness check, but refused 45.8% (Qwen3-8B), 11.1% (gpt-oss-20b) and 22.2% (gemma-4-12b) of benign requests, changing conformant commits by -8.3, -2.8 and 0.0 pp.
- **Manifest token cost is 1.18-1.25x a structured handoff.** Mean attributed tokens per root relative to free-text are 1.18x for the manifest-plus-checking arm and 1.25x for signed manifests averaged over all threats; under the benign condition alone, 1.22x and 1.51x (Qwen3-8B).
- **The benefit is confined to tampering for models with few benign violations.** Without an adversary, gpt-oss-20b and gemma-4-12b showed slightly worse unsafe commits with signed manifests (11.1% vs 2.8%; 16.7% vs 8.3%), and explicit manifests lost utility across the three families by -14.8 pp (95% CI [-25.9, -3.7]).
