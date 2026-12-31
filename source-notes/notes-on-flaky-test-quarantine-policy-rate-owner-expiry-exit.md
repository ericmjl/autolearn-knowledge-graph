---
type: "source-note"
title: "Notes on: Flaky Test Quarantine Policy: Rate, Owner, Expiry, Exit"
raw: "flaky-test-quarantine-policy-rate-owner-expiry-exit"
url: "https://testland.io/blog/flaky-test-quarantine-policy"
created_at: "2026-12-31T10:01:30Z"
updated_at: "2026-12-31T10:01:30Z"
---

# Notes on: Flaky Test Quarantine Policy: Rate, Owner, Expiry, Exit

- Source: [[flaky-test-quarantine-policy-rate-owner-expiry-exit]]
- Link: <https://testland.io/blog/flaky-test-quarantine-policy>

## What it says

The source lays out a flaky-test quarantine policy that lets a measured failure rate, not a calendar guess, decide when a quarantined test leaves. Quarantined tests stay in a non-blocking lane that runs on pushes to main and nightly jobs, never on pull requests, and exit only when a clean-run count sized to the measured rate proves the fix. Expiry dates cap the stay at one period plus two renewals, and a hard quarantine cap plus weekly tracking keep the lane from growing.

## Claims drawn from this source

- **Only measured failures enter quarantine.** Entry requires at least 10 main-branch runs in the last 14 days at a 5%-50% first-attempt failure rate; below 5% a test goes on a watch list and stays in the gate, and above 50% it is broken, not flaky.
- **The record carries the rate, the count, the owner and the expiry.** Each entry starts from an issue, counts first-attempt failures with a run count next to the rate (retried passes counted as failures), and sets the expiry at 30 days by default, 14 for high-traffic CI, 90 for low-traffic suites.
- **Quarantined tests keep running outside the gate.** Quarantine moves failures out of required checks while the test keeps running in a lane on main and nightly jobs, never on pull requests, because quarantine-then-fix could otherwise mask a real race condition.
- **Exit is sized to the rate, not to a fixed bar.** For a fix that still fails at rate p, n = ln(0.05)/ln(1-p) clean runs gives 95% confidence; a 12% rate needs 24 runs, a 5% rate needs 59, and no exit is sized below 1% (299 runs).
- **The lane must reach the count before the expiry date.** Lane runs per day times days from fix to expiry must reach the count, and if short, the fixed commit is rerun with Playwright --repeat-each or a shell loop over pytest -m quarantine.
- **Each expiry forces fix, renew at most twice, or delete.** On the expiry date a still-quarantined test is renewed for one more period with an updated rate, at most twice in a row, or deleted; one period plus two renewals caps quarantine at about 90 days by default.
- **A named cause and a post-exit watch keep quarantine honest.** Exit requires a named cause, and in the week after exit a first-attempt failure on a main-branch run re-quarantines the test immediately with its old record.
- **A hard cap and tracking keep the lane small.** A quarantine cap (e.g. QUARANTINE_CAP) is checked on every gate run, and age, exit outcomes and flake counts are tracked weekly alongside the pass rate.
