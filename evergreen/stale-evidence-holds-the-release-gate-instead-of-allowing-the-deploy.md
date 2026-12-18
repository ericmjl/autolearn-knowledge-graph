---
type: "evergreen"
title: "Stale evidence holds the release gate instead of allowing the deploy"
created_at: "2026-12-18T12:10:42Z"
updated_at: "2026-12-18T12:10:42Z"
inputs: ["notes-on-github-verifyrun-verify-run-deterministic-runtime-gating-and-replayable-decision-receipts", "fresh-state-bound-receipts-gate-release-not-green-tests", "repeated-paired-trials-beat-single-run-release-gates"]
provenance_urls: ["https://github.com/verifyrun/verify-run", "https://arxiv.org/html/2607.14890v1", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does a release gate do when the evidence receipt is stale but the tests are green?"]
---

# Stale evidence holds the release gate instead of allowing the deploy

Agent synthesis

A release gate holds instead of allowing once the evidence ages past its bound. The pipeline-gate rulebook declares the test evidence with a max age of 900 seconds and requires fresh(tests) inside the tests-green-on-main rule, so an aged, unreadable, or missing test result falls through to HOLD rather than promoting the deploy. The decision never guesses: rules are tried in order, the first true rule decides, and a rule that cannot be settled stops the walk with nothing executed.

The deterministic layer comes from [[notes-on-github-verifyrun-verify-run-deterministic-runtime-gating-and-replayable-decision-receipts|the verify-run source]]: the evidence is frozen at the instant it is acquired, the rulebook is pinned, and the decision is a pure function of those three inputs, with no clock, network, or environment read. On ALLOW, a single-use authorization bound to the exact command, rulebook, and evidence digests is consumed before the process starts; on BLOCK or HOLD nothing executes. Replay recomputes the recorded decision from its own inputs offline, and a receipt records that a runtime reported, not that a deploy succeeded, so a green badge never survives staleness.

The freshness conjunct in [[fresh-state-bound-receipts-gate-release-not-green-tests|the fresh state-bound receipts note]] already rejects a stale pass by re-deriving the receipt at the exact commit being merged, and the deterministic layer adds the freeze-and-hold logic underneath. The two together leave the gate honest against a lying agent, and the paired-trial design in [[repeated-paired-trials-beat-single-run-release-gates|repeated paired trials beat single-run release gates]] adds the statistical layer. The prescription is concrete: let the gate consume a bound receipt, never a green test run, and when the evidence cannot settle, hold the release open rather than guess.

## Where it comes from

- [[notes-on-github-verifyrun-verify-run-deterministic-runtime-gating-and-replayable-decision-receipts|GitHub - verifyrun/verify-run: Deterministic runtime gating and replayable decision receipts for consequential software.]]

## What this builds on

- [[fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]]
- [[repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]]
