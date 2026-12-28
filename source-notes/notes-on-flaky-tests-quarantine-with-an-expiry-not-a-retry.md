---
type: "source-note"
title: "Notes on: Flaky Tests: Quarantine With an Expiry, Not a Retry"
raw: "flaky-tests-quarantine-with-an-expiry-not-a-retry"
url: "https://dev.to/codego_3211/flaky-tests-quarantine-with-an-expiry-not-a-retry-23oi"
created_at: "2026-12-28T12:02:48Z"
updated_at: "2026-12-28T12:02:48Z"
---

# Notes on: Flaky Tests: Quarantine With an Expiry, Not a Retry

- Source: [[flaky-tests-quarantine-with-an-expiry-not-a-retry]]
- Link: <https://dev.to/codego_3211/flaky-tests-quarantine-with-an-expiry-not-a-retry-23oi>

## What it says

The article argues that automatic retries buy silence, while quarantine buys a name, an owner, and a deadline. It describes a quarantine manifest kept in the repository, validated on every pull request, with quarantined failures kept running, reported, and counted but not blocking. Expiry dates bound the quarantine: entries outlive their expiry trigger a build failure, and the quarantine count is ratcheted against a recorded baseline so adding a second flaky entry needs a second approval.

## Claims drawn from this source

- **Automatic retries buy silence; quarantine buys a name, an owner, and a deadline.** Retries answer 'ignore this' while quarantine writes down who owns the flake and when it dies, so a red-flagged test never becomes an invisible retry.
- **The manifest lives in the repo and changes through normal review.** A quarantine list editable outside code review is a mute button; entries carry test ID, owner, quarantine date, expiry date, and an optional reason.
- **Quarantined tests keep running and are still counted, not blocked.** The full suite runs once, results are classified against the manifest, and quarantined failures do not fail the pipeline while being reported and counted.
- **Expiry is the enforcement mechanism and must stay short.** A thirty-day default forces a decision; an open-ended entry is a deletion with extra steps, and expired or owner-less entries fail the build.
- **The quarantine count ratchets against a baseline.** A merge requires all non-quarantined tests green, a valid manifest, and a quarantine count no higher than the recorded baseline unless the PR raises it explicitly.
- **Failure modes to watch: creep, permanent renewal, invisible non-blocking jobs, and the single-red quarantine.** One failure is not evidence of flakiness; look for both passing and failing results on the same revision under comparable conditions, and publish the failure count weekly where a human sees it.
