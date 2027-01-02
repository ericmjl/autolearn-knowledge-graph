---
type: "source-note"
title: "Notes on: GitHub - enchanter-ai/mimir: Verifiable provenance for MCP tool-call results — signed envelopes + σ-bound quality scoring + on-chain anchoring with EigenLayer slashing. Live on Sepolia."
raw: "github-enchanter-ai-mimir-verifiable-provenance-for-mcp-tool-call-results-signed"
url: "https://github.com/enchanter-ai/mimir"
created_at: "2027-01-02T04:03:02Z"
updated_at: "2027-01-02T04:03:02Z"
---

# Notes on: GitHub - enchanter-ai/mimir: Verifiable provenance for MCP tool-call results — signed envelopes + σ-bound quality scoring + on-chain anchoring with EigenLayer slashing. Live on Sepolia.

- Source: [[github-enchanter-ai-mimir-verifiable-provenance-for-mcp-tool-call-results-signed]]
- Link: <https://github.com/enchanter-ai/mimir>

## What it says

Mimir is a Standards Track envelope spec for MCP tool-call provenance: one Ed25519 signature over RFC 8785 JCS-canonical (tool_id, tool_version, invoked_at, invoked_by, request_digest, result_digest, sources[]), with a σ-bound quality scoring oracle, three validation levels, a Sepolia-live on-chain anchor, and EigenLayer slashing for a lying issuer. Three failures motivated it: the citation that wasn't there, the swappable source list, and no economic cost to lying. The signing path signs unconditionally today; the DEPLOY verdict and real sources[] are tracked in ROADMAP.md, not yet wired in.

## Claims drawn from this source

- **Mimir signs the whole tool-call context under one canonical form.** Ed25519 over RFC 8785 JCS canonical (tool_id, tool_version, invoked_at, invoked_by, request_digest, result_digest, sources[]); standard JWT / COSE / ERC-8004 / EAS each sign only a piece of it, and Mimir proves the whole tuple binding across 15 adversarial vectors (14 destructive must REJECT, 1 canonical-whitespace must ACCEPT).
- **A σ-bound scoring oracle returns a DEPLOY verdict gated on axis consistency, not a single number.** Claude Sonnet 4.6 scores 5 axes (clarity, specificity, faithfulness, safety, structure) plus 8 SAT assertions; DEPLOY requires σ across content axes < 0.75 and overall ≥ 9.0 and every axis ≥ 7.0 and 8/8 assertions pass. The 0.75 threshold was empirically calibrated against a 50-case labeled set (27 known-good, 23 known-bad): 100% precision, recall 0.20.
- **The DEPLOY verdict is advisory, not a signing precondition today.** The issuer's /v1/attest signs the request+result unconditionally regardless of what the scoring service returns (or whether it was ever called); sources[] in the resulting envelope is a hardcoded placeholder, not the scoring engine's evidence. Wiring DEPLOY into the signing path is tracked in ROADMAP.md, not implemented.
- **Three validation levels let a consumer pick the depth its threat model demands.** Syntactically well-formed, cryptographically valid (Ed25519 verifies against the issuer's published JWK), and trust-anchored (a DPoP ClientIdentityProof extension proves which client actually invoked the tool, not just that the issuer is willing to sign for it); each level subsumes the previous.
- **The on-chain anchor turns a fraud proof into real slashing.** MimirValidationRegistry (ERC-8004 shape) anchors envelope digests; a successful revoke(digest, proof) routes through EigenLayerSlasherAdapter into an EigenLayer v2 AllocationManager.slash(SlashingParams) call that reduces the issuer's restaked allocation, proven live on Sepolia with 4/4 SlashingParams field assertions reading back correctly.
- **Three independent verifiers must agree on every vector.** Go, Rust and TypeScript verifiers all parse the same canonical form from the spec alone; the cross-impl round-trip proves 6/6 PASS and the adversarial suite 15/15.
- **Honest-numbers contract.** Every README claim is backed by a runnable test, a calibration artifact or a live transaction; numbers like the 0.75 σ threshold, 1500 RPS throughput (measured under 500-goroutine concurrency), 97-112 ms p50 KMS latency and the 14/14 anchor assertions are tied to specific Sepolia transaction hashes.
