---
type: "source-note"
title: "Notes on: Agent Regression Eval Set: The Ratchet Rule, the Provenance Schema, and the 80-Line Lint That Stops Your Cases File From Rotting Backward"
raw: "agent-regression-eval-set-the-ratchet-rule-the-provenance-schema-and-the-80-line-lint"
url: "https://fde10x.com/t/agent-regression-eval-set"
created_at: "2026-12-07T04:01:42Z"
updated_at: "2026-12-07T04:01:42Z"
---

# Notes on: Agent Regression Eval Set: The Ratchet Rule, the Provenance Schema, and the 80-Line Lint That Stops Your Cases File From Rotting Backward

- Source: [[agent-regression-eval-set-the-ratchet-rule-the-provenance-schema-and-the-80-line-lint]]
- Link: <https://fde10x.com/t/agent-regression-eval-set>

## What it says

A guide to keeping an agent regression eval set from rotting backward: instead of only growing the cases file, teams encode per-case provenance, gate deletions behind an enumerated rationale ledger and a pre-commit lint, and put a human in the loop with CODEOWNERS so the set only shrinks with a recorded reason.

## Claims drawn from this source

- **Eval sets rot by losing cases, not by gaining bad ones.** The failure mode seen across engagements around month four is someone deleting old POC rows, churned-account cases, or rubric-refactor casualties, shrinking coverage 20-40 percent with no audit trail.
- **The ratchet rule: the set grows on every PR and shrinks only via a deletion ledger.** Every case removed from cases.yaml must have a matching row in cases_removed.yaml with one of four enumerated rationales (superseded, rubric_change, false_positive, and one more), approved by the engineering lead.
- **Cases carry provenance: five sources, five ID prefixes.** poc for week-2 scoping cases, tail for weekly tail-miner clusters, inc for incidents (required before post-mortem close), cust for customer tickets, sec for security/red-team cases. The incident URL is pinned in the YAML, not in memory.
- **An 80-line lint enforces the contract at pre-commit and in CI.** scripts/lint-cases.py diffs case IDs between HEAD and the merge base, refuses any ID that disappeared without a ledger row, enforces the ID regex and per-source required fields, and runs as both a hook and a required GitHub Actions check.
- **CODEOWNERS is the human gate; the lint alone gets bypassed.** Without CODEOWNERS, a tired engineer can disable the hook with --no-verify or force-push; the engineering lead is pulled into every removal review automatically.
- **Net case count should be monotonically non-decreasing, with a Monday chart.** A scheduled job posts |cases.yaml| - |cases_removed.yaml| each Monday; if the curve bends down two weeks in a row, the engagement owner is paged.
- **The provenance contract is filled in before the case lands.** lint-cases.py refuses to merge if a case is missing per-source required fields (account + incident_url for cust, cluster_size + incident_url for tail, incident_url for inc, reviewer for sec); the PR cannot be opened with TODOs.
