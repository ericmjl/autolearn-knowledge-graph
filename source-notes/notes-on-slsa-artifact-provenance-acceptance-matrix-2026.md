---
type: "source-note"
title: "Notes on: SLSA Artifact Provenance Acceptance Matrix (2026)"
raw: "slsa-artifact-provenance-acceptance-matrix-2026"
url: "https://www.stingrai.io/blog/slsa-artifact-provenance-acceptance-matrix-2026"
created_at: "2026-12-14T19:04:44Z"
updated_at: "2026-12-14T19:04:44Z"
---

# Notes on: SLSA Artifact Provenance Acceptance Matrix (2026)

- Source: [[slsa-artifact-provenance-acceptance-matrix-2026]]
- Link: <https://www.stingrai.io/blog/slsa-artifact-provenance-acceptance-matrix-2026>

## What it says

The source says a signed SLSA artifact provenance attestation is evidence to evaluate, not a deployment decision. The consumer must verify the signature, match the statement's subject digest to the exact artifact being accepted, accept only a trusted builder identity, and compare source, buildType and externalParameters against a policy the consumer controls. Without those gates, a cryptographically valid attestation can still belong to a test build, a different repository or a different package version. An SBOM complements but does not replace provenance, and neither replaces correctness or authorization checks on the deployed artifact.

## Claims drawn from this source

- **A valid provenance signature is not a safety claim.** Signature verification establishes the authenticity of the statement under the chosen trust root; it does not establish that the builder is approved for the release, the source repository is the expected one, or the artifact has no vulnerabilities.
- **The first acceptance gate binds the statement to the exact bytes.** The consumer should identify the immutable digest of the artifact being delivered and confirm the provenance statement's subject matches it; without that binding, the rest of the attestation may concern a different build.
- **Unrecognized external parameters fail verification.** A parameter the policy does not understand can change what was built, so SLSA's guidance says unrecognized external parameters should fail verification, and the consumer should record parameter names and approved values.
- **Build provenance and Source provenance answer different questions.** Build track provenance describes how the package was built, while Source track evidence concerns the trustworthiness and completeness of how the source revision was created; the consumer should only claim the latter when the corresponding source evidence has been checked.
- **Mutable labels cannot replace the digest.** A mutable version label can assist humans but cannot replace the digest link; image tags update, download pages serve new builds under familiar filenames, and procurement attachments may refer to a release candidate.
- **An acceptance record must be reproducible for a later reviewer.** The record carries both the familiar name and the immutable digest, with the digest controlling the decision, plus the verifier output, attestation reference and policy snapshot retained together so a release approver or auditor can reproduce the call.
- **An SBOM complements provenance but does not replace it.** An SBOM describes components in an artifact, while provenance describes the claimed origin and build process for a specific artifact; a vulnerable dependency can exist in a correctly attested build.
- **Passing provenance is not a certification of the supplier.** The evidence package should say what artifact was inspected, which policy was applied, what passed, what failed and what was outside the review, and should not be labeled a certification of the supplier's entire development process.
