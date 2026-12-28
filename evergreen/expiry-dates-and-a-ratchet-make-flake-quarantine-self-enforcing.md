---
type: "evergreen"
title: "Expiry dates and a ratchet make flake quarantine self-enforcing"
created_at: "2026-12-28T12:06:20Z"
updated_at: "2026-12-28T12:06:20Z"
inputs: ["notes-on-flaky-tests-quarantine-with-an-expiry-not-a-retry", "flake-budgets-and-variance-gates-keep-the-merge-gate-honest"]
provenance_urls: ["https://dev.to/codego_3211/flaky-tests-quarantine-with-an-expiry-not-a-retry-23oi", "https://pnakhat.com/writing/flaky-agent-evals-ci.html", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2607.14890v1"]
refutation_status: "untested"
answers_questions: ["How should unstable eval cases be quarantined and promoted back into the merge gate without re-gating on a single roll?"]
---

# Expiry dates and a ratchet make flake quarantine self-enforcing

Agent synthesis

A quarantine entry with a test ID, an owner, a quarantine date, and a bounded expiry date turns flake quarantine from a mute button into a gate that fails CI when an entry outlives its deadline. The mechanism lives in [[notes-on-flaky-tests-quarantine-with-an-expiry-not-a-retry|the quarantine-expiry source]]: the manifest lives in the repository and changes through normal review, entries carry a reason and a tracker link, and a cheap validation runs on every pull request, refusing entries with empty owners, expired dates, intervals outside 30 days, or stale test IDs. Quarantined tests keep running, stay counted, and never block the pipeline, so a quarantine is an observable number rather than a feeling.

That is the enforcement layer on top of the flake-budget discipline in [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|the flake-budgets evergreen]], which gates merges on pass rates with margin and routes unstable cases to a soak instead of a single roll. The expiry manifest adds the count ratchet on top: a merge requires all non-quarantined tests green, a valid manifest, and a quarantine count no higher than the recorded baseline unless the PR raises it explicitly. Raising the baseline stays visible in the diff as a second approval, and renewal without a changed reason is refused by the validator.

Quarantine creep, permanent renewal, a non-blocking job nobody reads, and the single-red quarantine are the failure modes. One failure is not evidence of flakiness, so the rule of thumb is to look for both passing and failing results on the same revision under comparable conditions, and to publish the quarantine count where a human sees it weekly. The ratchet converts "we will clean it up" into a visible cost, and the expiry date makes an open-ended entry a deletion with extra steps instead of a silent home. Treat quarantine as a lease, not a label, validate the manifest on every PR, and route promotion through the same evidence class the flake budget uses (see: [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|flake budgets and variance gates keep the merge gate honest]]).

## Where it comes from

- [[notes-on-flaky-tests-quarantine-with-an-expiry-not-a-retry|Flaky Tests: Quarantine With an Expiry, Not a Retry]]

## What this builds on

- [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|Flake budgets and variance gates keep the merge gate honest]]
