---
type: "evergreen"
title: "Provenance attestation proves origin, not that the build is safe"
created_at: "2026-12-14T19:13:30Z"
updated_at: "2026-12-14T19:13:30Z"
inputs: ["notes-on-slsa-artifact-provenance-acceptance-matrix-2026", "verify-the-artifact-with-a-checker-the-agent-cannot-edit"]
provenance_urls: ["https://www.stingrai.io/blog/slsa-artifact-provenance-acceptance-matrix-2026", "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How do teams verify provenance of an artifact, and does any checker today certify origin alongside correctness?"]
---

# Provenance attestation proves origin, not that the build is safe

Agent synthesis

Provenance attestation proves where an artifact's bytes come from, not that the build is safe: the acceptance decision stays with the consumer, not with the signature. The first gate is the digest: the consumer computes the digest of the bytes being deployed and confirms that the statement's subject matches it, because a valid attestation for a different package version or a different build does not bless the binary in hand. Signature validity proves that the statement arrived through an accepted signing mechanism; it says nothing about whether the builder is approved for this release, whether the source repository is the expected one, or whether the artifact is free of vulnerabilities. According to [[notes-on-slsa-artifact-provenance-acceptance-matrix-2026|the SLSA source]], unrecognized external parameters fail verification because a parameter the policy does not understand can change what was built, and the consumer should record the source, buildType and external parameter checks against a policy it controls rather than a level label.

In [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|the sampled verify-the-artifact note]], the checker certifies that the work matches the spec the agent was given, and nothing more: a checkable artifact settles correctness, not provenance, because an answer that looks right may have been derived from the wrong data or recalled from training. The SLSA mechanics close exactly that gap, and the division stays clean: correctness and origin are two separate decisions, each with its own gate, and a green result from one says nothing about the other. Both instruments also share a failure shape: in both cases the green signal is a fact about a measurement, not about the system it certifies.

An SBOM rides alongside provenance, never instead of it: it lists components while provenance claims origin and build process, and a vulnerable dependency can live inside a correctly attested build. Mutable labels cannot replace the digest: tags update, download pages serve new builds under familiar filenames, and procurement attachments may point at a release candidate rather than the signed production artifact, so the familiar name assists the human while the immutable digest controls the decision.

Pin the policy before reading the attestation, keep the digest binding and the trusted-builder map versioned, record pass and fail against a named disposition, and re-run the gates when the digest, builder, repository or workflow changes, because a previous sign-off does not cover a different build. An attestation is evidence to evaluate, not a deployment decision by itself.

## Where it comes from

- [[notes-on-slsa-artifact-provenance-acceptance-matrix-2026|SLSA Artifact Provenance Acceptance Matrix (2026)]]

## What this builds on

- [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|Verify the artifact with a checker the agent cannot edit]]
