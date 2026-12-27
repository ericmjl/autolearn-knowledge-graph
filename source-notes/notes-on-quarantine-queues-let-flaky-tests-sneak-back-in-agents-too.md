---
type: "source-note"
title: "Notes on: Quarantine Queues Let Flaky Tests Sneak Back In, Agents Too"
raw: "quarantine-queues-let-flaky-tests-sneak-back-in-agents-too"
url: "https://itestbdd.dev/cicd/how-quarantine-queues-let-flaky-tests-re-enter-suites-unreviewed/"
created_at: "2026-12-27T21:02:29Z"
updated_at: "2026-12-27T21:02:29Z"
---

# Notes on: Quarantine Queues Let Flaky Tests Sneak Back In, Agents Too

- Source: [[quarantine-queues-let-flaky-tests-sneak-back-in-agents-too]]
- Link: <https://itestbdd.dev/cicd/how-quarantine-queues-let-flaky-tests-re-enter-suites-unreviewed/>

## What it says

The article argues that quarantine queues without promotion rules leak: tests tagged out of the blocking suite quietly return to trusted status with no record of why or when. Coding agents widen the gap by proposing mass re-entry, so the article builds a promotion gate with a YAML registry, stability criteria, and named human approval, plus three controls that keep promotion a human decision.

## Claims drawn from this source

- **Quarantine without promotion rules is an amnesty programme.** Most implementations store only two bits per test, quarantined or active, with no provenance, and agents asked to clean up quarantined tests can remove tags and propose the lot for merge.
- **The minimum viable gate has three parts.** A stability window (N consecutive passes over M days), a human approval step tied to a named owner, and a CI enforcement check that blocks promotion if either condition is unmet.
- **Threshold-only promotion is a common mistake.** A test passing 10 times in a quarantine job ignores the reduced fixture set or stubbed dependency; at least one full-suite non-blocking run is required before it earns blocking status.
- **Registries without a mandatory owner rot within two sprints.** Enforce owner rotation in the manifest; if quarantined_since is more than 30 days old and approved_by is null, the CI check should page the owner's team.
- **Agents propose, humans approve.** Route registry changes through the owning team via CODEOWNERS, tell agents in the instruction file to never set approved_by or remove markers, and fail the build when a bot-authored PR sets an approval.
- **Quarantine is a permanent classification.** In practice tests spend months in quarantine before being fixed or deleted, so tooling should treat it as permanent until proven otherwise.
- **Flakiness is not always a test problem.** A significant fraction of quarantined tests are stable tests exposing real intermittent infrastructure issues; capture the full OpenTelemetry trace on failure before rewriting assertions.
- **Track mean time in quarantine by team.** Once the gate exists, mean time in quarantine by team surfaces services with systemic instability that no amount of test rewriting fixes.
