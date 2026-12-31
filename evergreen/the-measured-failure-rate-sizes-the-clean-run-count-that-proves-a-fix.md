---
type: "evergreen"
title: "The measured failure rate sizes the clean-run count that proves a fix"
created_at: "2026-12-31T10:05:08Z"
updated_at: "2026-12-31T10:05:08Z"
inputs: ["notes-on-flaky-test-quarantine-policy-rate-owner-expiry-exit", "expiry-dates-and-a-ratchet-make-flake-quarantine-self-enforcing"]
provenance_urls: ["https://testland.io/blog/flaky-test-quarantine-policy", "https://dev.to/codego_3211/flaky-tests-quarantine-with-an-expiry-not-a-retry-23oi", "https://pnakhat.com/writing/flaky-agent-evals-ci.html", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2607.14890v1"]
refutation_status: "untested"
answers_questions: ["How do quarantine expiry dates handle fast-moving test suites, and what is the right expiry horizon?"]
---

# The measured failure rate sizes the clean-run count that proves a fix

Agent synthesis

A recorded failure rate, not a calendar guess, decides how many clean runs prove a quarantine fix. Entry requires at least 10 main-branch runs in the last 14 days at a 5% to 50% first-attempt failure rate, with the rate, a run count, an owner and a deadline recorded next to the test. The exit count is sized from the lower of the entry rate and the combined rate (all first-attempt failures over all runs, entry window plus lane runs before the fix): n = ln(0.05) / ln(1-p) clean runs for 95% confidence, 24 at 12%, 59 at 5%, 149 at 2%, and never below 1% (299 runs).

The lane must reach the count before the expiry date, and a nightly lane does not do it on its own. About 30 runs in 30 days is enough for 12% (24) but short of the 59 needed at 5%, which needs two runs a day; a 14-day expiry needs five a day for the same count. When the lane is short, the fixed commit is rerun with Playwright --repeat-each or a shell loop over pytest -m quarantine, and pushes to main add runs.

In [[expiry-dates-and-a-ratchet-make-flake-quarantine-self-enforcing|the expiry-and-ratchet evergreen]], quarantine is a named, gated artifact: entries carry owners and expiries, a validator refuses stale entries, and the merge requires the quarantine count to stay at or below the recorded baseline. The exit arithmetic lives in [[notes-on-flaky-test-quarantine-policy-rate-owner-expiry-exit|the Testland source]]: the count of clean runs is set by the measured rate, not by a fixed bar, and the lane must actually reach it. The two combine into a lease whose renewal bar is the arithmetic, not the calendar.

At each expiry, the test is fixed, renewed for one more period with an updated rate at most twice in a row, or deleted, which caps a stay at about 90 days by default. Exit needs a named cause, and in the week after exit a first-attempt failure on a main-branch run puts the test back with its old record. Size the exit from the lower of the entry and combined rate, check that the lane can reach the count before the deadline, and let the renewal bar follow the arithmetic.

## Where it comes from

- [[notes-on-flaky-test-quarantine-policy-rate-owner-expiry-exit|Flaky Test Quarantine Policy: Rate, Owner, Expiry, Exit]]

## What this builds on

- [[expiry-dates-and-a-ratchet-make-flake-quarantine-self-enforcing|Expiry dates and a ratchet make flake quarantine self-enforcing]]
