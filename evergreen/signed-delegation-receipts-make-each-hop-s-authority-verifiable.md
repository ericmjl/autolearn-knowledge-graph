---
type: "evergreen"
title: "Signed delegation receipts make each hop's authority verifiable"
created_at: "2027-01-02T03:04:29Z"
updated_at: "2027-01-02T03:04:29Z"
inputs: ["notes-on-agent-delegation-receipts", "delegation-breaks-the-single-chain-action-baseline", "intent-verification-on-each-delegation-hop-is-the-mitigation-floor-under-delegation"]
provenance_urls: ["https://datatracker.ietf.org/doc/draft-nelson-agent-delegation-receipts/", "https://arxiv.org/html/2602.09433", "https://www.armosec.io/blog/detecting-intent-drift-in-ai-agents-with-runtime-behavioral-data/", "https://arxiv.org/abs/2601.04170", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://arxiv.org/html/2505.24201v1", "https://arxiv.org/pdf/2604.02767"]
refutation_status: "untested"
answers_questions: ["What is the evidence for distributed tracing and federated receipt verification under agent delegation?"]
---

# Signed delegation receipts make each hop's authority verifiable

Agent synthesis

Signed delegation receipts turn multi-hop authority into a verifiable chain: each hop carries a signed record of what the principal authorized, so a receiving agent can check scope instead of trusting the delegation. In [[notes-on-agent-delegation-receipts|the receipts source]], the receipt body carries a scope, hard boundaries, a validity window, and a hash of the operator's stated instructions, all signed by the authorizing key, with a JWS (RFC 7515) profile over JCS-canonicalized JSON (RFC 8785) as the primary wire format and COSE_Sign1 (RFC 9052) for constrained environments.

Sub-receipt issuance holds the chain together rather than only recording it. The issuer's signing key must match the key the parent named in delegateeKey (an RFC 7638 SHA-256 thumbprint comparison), and the child must carry parentReceiptId. In [[notes-on-agent-delegation-receipts|the receipts source]], scope attenuation is checked on literal operation::resource keys: every child allowedActions entry must exist in the parent, the child must hold strictly fewer entries, child denials must cover at least the parent's authority, and constraint values must not exceed the parent's. A parent without delegateeKey is terminal, and the default maxDepth is 3, so a default chain holds the root and at most two delegation levels.

Revocation adds a check that holds across the chain. In [[notes-on-agent-delegation-receipts|the receipts source]], a parent revocation denies its whole subtree at check time through the ancestor walk, and offline verifiers must not treat unknown as not revoked, since a receipt with revocationRequired is denied immediately. A pre-execution gate runs signature, revocation, window, scope, instruction-hash, program-hash, and parent-containment checks in order, stops at the first failure, and signs every permit and deny decision into an immutable audit log. This is the audit half of the picture that [[delegation-breaks-the-single-chain-action-baseline|the delegation evergreen]] leaves open: that note says the unit of detection under delegation is the full delegation graph, and the receipt carries the signed artifact that lets a verifier re-check each hop against the original request, as [[intent-verification-on-each-delegation-hop-is-the-mitigation-floor-under-delegation|the hop-verification note]] frames it (see: [[intent-verification-on-each-delegation-hop-is-the-mitigation-floor-under-delegation|intent verification on each delegation hop is the mitigation floor under delegation]]).

The receipt is not prevention. The document states without hedging that a verifier is same-process software that a malicious operator can skip, that revocation distribution is unsolved, and that text scope is advisory while only scopeSchema is machine-enforced. Deploy receipts with scopeSchema enforced, holder binding pinned, a durable revocation registry, and an offline fail-closed mode: walk the chain on every hop, sign every check decision, and treat the gap between revocation and enforcement as a declared risk rather than a silent pass.

## Where it comes from

- [[notes-on-agent-delegation-receipts|Agent Delegation Receipts]]

## What this builds on

- [[delegation-breaks-the-single-chain-action-baseline|Delegation breaks the single-chain action baseline]]
- [[intent-verification-on-each-delegation-hop-is-the-mitigation-floor-under-delegation|Intent verification on each delegation hop is the mitigation floor under delegation]]
