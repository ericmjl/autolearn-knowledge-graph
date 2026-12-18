---
type: "source-note"
title: "Notes on: GitHub - verifyrun/verify-run: Deterministic runtime gating and replayable decision receipts for consequential software."
raw: "github-verifyrun-verify-run-deterministic-runtime-gating-and-replayable-decision-receipts"
url: "https://github.com/verifyrun/verify-run"
created_at: "2026-12-18T12:02:49Z"
updated_at: "2026-12-18T12:02:49Z"
---

# Notes on: GitHub - verifyrun/verify-run: Deterministic runtime gating and replayable decision receipts for consequential software.

- Source: [[github-verifyrun-verify-run-deterministic-runtime-gating-and-replayable-decision-receipts]]
- Link: <https://github.com/verifyrun/verify-run>

## What it says

verify-run is an open, auditable execution boundary that sits between a proposed action and the action itself, evaluates the action against a declared rulebook and frozen evidence, and leaves a signed receipt that anyone can recompute offline. It is a deliberately small alpha (Python 3.11+, PyYAML and cryptography only) whose whole value is that the decision never depends on a clock, a network, or a platform database.

## Claims drawn from this source

- **A decision is a pure function of three inputs.** Evaluation is a pure function of the pinned rulebook, the candidate (the exact proposed action), and the frozen evidence snapshot. It reads no clock, no randomness, no environment, no network, and no locale; the same canonical inputs produce byte-identical outputs, which is what makes replay checkable at all.
- **Four terminal classes, never blurred together.** A decision is always one of four things, never blurred together. The walk stops the moment a rule that cannot be settled is reached: a rule that cannot be settled stops the walk and holds, a different answer from a hard no.
- **HOLD is the honest answer when evidence cannot settle.** The CLI output distinguishes ALLOW (rule_allow: Tests green on main within freshness bound), BLOCK (rule_block: Deploys only from main, nothing executed), and HOLD (evidence_unsettled: Evidence could not settle this rule, nothing executed). The default outcome is HOLD, and a missing evidence source is recorded as missing rather than faked.
- **Freshness binds evidence to a staleness bound.** The bundled pipeline-gate rulebook declares a tests evidence source with max_age_seconds: 900, and the tests-green-on-main rule fires only when identity.branch == "main" and fresh(tests) and evidence.tests == "passed". A stale test result falls through to HOLD rather than to ALLOW.
- **Authorization is issued only on ALLOW and is single-use.** On ALLOW, a single-use authorization is issued, bound to the exact command, rulebook, and evidence digests, with ttl_seconds 300 and consumed before the process starts. Nothing is issued on BLOCK or HOLD.
- **Replay recomputes the decision from its own recorded inputs.** vfy replay verifies the signature and recomputes the decision offline; it does not re-run the command, re-acquire evidence, or establish that the world changed. A receipt records that a runtime reported an exit status, not that a deploy succeeded.
- **Rules are tried in order; first true rule decides.** Rules are tried in order; the first one that is true decides. The tests-red rule fires when fresh(tests) and evidence.tests == "failed" and yields BLOCK; if no rule fires, the default outcome HOLD holds.
- **Nothing certifies itself.** Trust roots are key registries you control. The current reference result is PASS, 30/30 fixtures, verify-run 0.1.0a7, fixture manifest 756029f681ad7587..., and the receipt unit is a 0.1.0a6-to-a7 local successor whose publication remains on hold; every receipt written by an earlier alpha still verifies and replays.
