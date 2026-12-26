---
type: "evergreen"
title: "Quarantined flakes return to the gate on triage evidence, not on retry-green"
created_at: "2026-12-26T13:11:19Z"
updated_at: "2026-12-26T13:11:19Z"
inputs: ["notes-on-flaky-test-triage-separating-infrastructure-noise-from-real-code-signal-at-scale", "flake-budgets-and-variance-gates-keep-the-merge-gate-honest"]
provenance_urls: ["https://openthunder.dev/articles/flaky-test-triage-signal-versus-noise-at-scale", "https://pnakhat.com/writing/flaky-agent-evals-ci.html", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2607.14890v1"]
refutation_status: "untested"
answers_questions: ["How should flake-quarantine cases be promoted back into the merge gate, and what evidence does the team need before re-enabling them?"]
---

# Quarantined flakes return to the gate on triage evidence, not on retry-green

Agent synthesis

Quarantined flakes return to the merge gate on triage evidence, not on a retry-green re-run. The [[notes-on-flaky-test-triage-separating-infrastructure-noise-from-real-code-signal-at-scale|triage source]] gives the mechanism: classify failures first, respond second. Timing histograms, run-level environment fingerprinting, and cross-branch correlation split failure into infrastructure-origin noise and application-origin signal. A test whose p95 runtime tops 3x its p50 across the last 500 runs leans infrastructure; a test that fails three times in 100 runs with runtime inside 1.5x its median leans application. Infrastructure failures earn one capped retry, with an alert once sustained retry rates pass roughly 5 percent. Application failures go non-blocking with a full failure trace and a two-week SLA, and any test that misses its SLA gets re-evaluated for promotion back to blocking, not deleted.

The [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|flake-budget evergreen]] covers the gate side. It holds pass rates with margin, per-case agreement across repeats, and quarantine for unstable cases, so the merge button earns a rate rather than a single roll. A classification table with test id, failure class, first and last seen commit, 30-day flake rate, and status feeds a weekly rotation that surfaces application-origin flakes quarantined more than fourteen days ago, ordered by flake rate. Deleting a quarantined case removes coverage; keeping it non-blocking forever trains engineers to ignore the alert. The combination is reject by rate on the way in, promote by evidence on the way back (see: [[notes-on-flaky-test-triage-separating-infrastructure-noise-from-real-code-signal-at-scale|quarantine is a staging area, not a permanent home]]). Stop letting a retry-green hide a real defect; run the weekly query, flip the SLA cases back to blocking, and keep the quarantine list honest.

## Where it comes from

- [[notes-on-flaky-test-triage-separating-infrastructure-noise-from-real-code-signal-at-scale|Flaky Test Triage: Separating Infrastructure Noise from Real Code Signal at Scale]]

## What this builds on

- [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|Flake budgets and variance gates keep the merge gate honest]]
