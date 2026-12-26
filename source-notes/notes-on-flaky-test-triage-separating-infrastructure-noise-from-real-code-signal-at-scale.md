---
type: "source-note"
title: "Notes on: Flaky Test Triage: Separating Infrastructure Noise from Real Code Signal at Scale"
raw: "flaky-test-triage-separating-infrastructure-noise-from-real-code-signal-at-scale"
url: "https://openthunder.dev/articles/flaky-test-triage-signal-versus-noise-at-scale"
created_at: "2026-12-26T13:03:16Z"
updated_at: "2026-12-26T13:03:16Z"
---

# Notes on: Flaky Test Triage: Separating Infrastructure Noise from Real Code Signal at Scale

- Source: [[flaky-test-triage-separating-infrastructure-noise-from-real-code-signal-at-scale]]
- Link: <https://openthunder.dev/articles/flaky-test-triage-signal-versus-noise-at-scale>

## What it says

The article argues that CI flakiness is two different phenomena wearing one label: infrastructure-origin failures that are noise, and application-origin failures that are signal, and that teams who treat both as the same class end up retrying away real defects. It lays out a three-stage classification pipeline (timing histograms, run-level environment fingerprinting, cross-branch flake correlation) with concrete thresholds, then ties each class to a distinct response: capped single retries for infra noise, quarantine with a defect and a two-week SLA for application signal, and a weekly triage rotation that re-evaluates quarantined tests for promotion back to blocking once the SLA has lapsed.

## Claims drawn from this source

- **Infrastructure and application flakiness are different failure classes.** Infrastructure-origin failures come from the environment lying (shared host file-descriptor exhaustion, container startup latency, DNS timeout); application-origin failures come from real timing dependencies, shared mutable state, or non-deterministic data access in the code under test. Blind retries treat both identically and hide the defects.
- **Stage 1: timing histograms per test separate infra from code flakes.** Record wall-clock duration on every run and persist it. Flag a test for infrastructure review if its p95 duration exceeds 3x its p50 across the last 500 runs; flag it for application review if it fails at least 3 times in 100 runs with duration inside 1.5x its p50. A test that occasionally takes 4x its median and fails is on an infrastructure ceiling, not a code defect.
- **Stage 2: environment fingerprinting at the run level.** Capture runner metadata on failure (CPU steal, memory pressure, available file descriptors, container startup latency). Failures clustered on a specific runner label, time of day, or resource-contention pattern are infrastructure noise; uniformly distributed failures are application signal.
- **Stage 3: cross-branch correlation catches the Friday-afternoon merge.** A test failing only on a feature branch is more likely application-origin nondeterminism introduced by that branch. Failing at the same rate on main and every feature branch is almost certainly infrastructure noise.
- **Infrastructure-origin failures get one capped retry and an alert.** Retry once at most, and alert when sustained retry rates exceed roughly 5% (more than one in twenty runs). Sustained retries above that mean the environment has a reliability problem that retries are papering over and need their own remediation track.
- **Application-origin failures are quarantined, never retried.** Move the test to a non-blocking suite, file a defect with the full failure trace, and set a two-week SLA for investigation. Quarantine is a staging area for acknowledged-but-unfixed defects, and a quarantine list that grows without bound is a broken defect SLA, not wrong tests.
- **A quarantined test past its SLA is re-evaluated for promotion, not deleted.** The article defends re-evaluating a quarantined test that is not fixed within its SLA for promotion back to blocking, rather than deleting it. Deleting removes coverage; keeping it non-blocking indefinitely trains engineers to ignore quarantine alerts. Neither outcome is acceptable.
- **Weekly triage rotation runs as a query, not a meeting.** A classification table with test_id, failure_class, first_seen_commit, last_seen_commit, flake_rate_30d, and current_status feeds a weekly rotation: show application-origin flakes quarantined more than fourteen days ago, ordered by flake rate. Track retry rate as a first-class pipeline metric; a rising trend over 90 days means the verification gate is degrading.
