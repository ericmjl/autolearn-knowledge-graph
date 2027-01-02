---
type: "source-note"
title: "Notes on: Agent Delegation Receipts"
raw: "agent-delegation-receipts"
url: "https://datatracker.ietf.org/doc/draft-nelson-agent-delegation-receipts/"
created_at: "2027-01-02T03:01:25Z"
updated_at: "2027-01-02T03:01:25Z"
---

# Notes on: Agent Delegation Receipts

- Source: [[agent-delegation-receipts]]
- Link: <https://datatracker.ietf.org/doc/draft-nelson-agent-delegation-receipts/>

## What it says

The IETF draft defines the Agent Delegation Receipt, a signed record of what a human principal authorized an AI agent to do: the scope, hard boundaries, a validity window, and a hash of the operator's stated instructions, signed by the authorizing key. Described as Execution Layer Evidence for a Grant Layer Authority, it covers multi-agent delegation chains with scope attenuation rules, a revocation registry with cascade semantics, and an explicit statement of what receipts cannot prove.

## Claims drawn from this source

- **Receipt carries scope, boundaries, window, instruction hash.** The receipt body carries a scope, hard boundaries, a validity window, and a hash of the operator's stated instructions, all signed by the authorizing key. It is a small, self-contained, verifiable claim: this key authorized this scope for this agent during this window under these instructions.
- **Two standard signature profiles replace custom format.** Version -11 replaces the earlier custom signature format with a JWS profile (RFC 7515) over JCS-canonicalized JSON (RFC 8785) as the primary wire format, plus a COSE_Sign1 profile (RFC 9052) for constrained environments.
- **Child scope must be a strict proper subset of the parent.** In a delegation chain, the child scope MUST be a strict proper subset of the parent scope, checked on literal operation::resource keys with exact string comparison. Every child allowedActions entry must exist in the parent, the child must have strictly fewer entries, child denials must cover at least the parent's authority, and constraints must carry no more authority than the parent's. Violation aborts issuance.
- **Depth limit and holder binding on sub-receipts.** The root receipt sits at depth 0 with a default maxDepth of 3. Sub-receipt issuance requires holder binding: the issuer's signing key must be the key named in the parent's delegateeKey ([RFC7638] SHA-256 thumbprints), and the child MUST carry parentReceiptId. A parent without delegateeKey is terminal and issuance fails.
- **Revocation and one-time-use are fail-closed.** Revocation lives in an append-only registry with signed revocation records; revoking any receipt denies all descendants at check time via the ancestor walk. Offline verifiers must not treat unknown as not revoked, and receipts with revocationRequired are denied. One-time-use receipts require a durable, shared consumption store or they fail closed with CONSUMPTION_STORE_REQUIRED.
- **Pre-execution gate is ordered and fail-closed.** The gate runs signature, revocation, time window, scope, instruction-hash, program-hash, and sub-receipt containment checks in order, stopping at the first failure. It signs every permit and deny decision and appends to an immutable audit log, and blocks concurrent duplicate checks on the same receipt hash as a replay guard. The reference implementation has a known deviation resolving parent and child scope from unsigned log metadata instead of the signed body.
- **Receipts cannot stop a malicious operator.** The document states without hedging that receipts do not give control over malicious operators: the verifier is same-process software and an operator who controls the runtime can simply not run it. Revocation distribution is unsolved, text scope is advisory and not enforced, the instruction-drift check can be skipped when the caller omits claimed instructions, and receipts provide audit and attribution, not prevention.
