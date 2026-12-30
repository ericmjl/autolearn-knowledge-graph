---
type: "source-note"
title: "Notes on: GitHub - cameraphp/interactive-contradiction-resolution-lab: A deterministic laboratory for detecting, classifying, and resolving contradictions in LLM-maintained knowledge bases, with human approval gates, auditable diffs, hash-chained logs, prompt-injection tests, and regression linting."
raw: "github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for"
url: "https://github.com/cameraphp/interactive-contradiction-resolution-lab"
created_at: "2026-12-30T15:03:07Z"
updated_at: "2026-12-30T15:03:07Z"
---

# Notes on: GitHub - cameraphp/interactive-contradiction-resolution-lab: A deterministic laboratory for detecting, classifying, and resolving contradictions in LLM-maintained knowledge bases, with human approval gates, auditable diffs, hash-chained logs, prompt-injection tests, and regression linting.

- Source: [[github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for]]
- Link: <https://github.com/cameraphp/interactive-contradiction-resolution-lab>

## What it says

A deterministic, synthetic reference implementation that turns periodic linting of a persistent LLM-maintained wiki into an interactive contradiction-resolution loop. It detects conflicts between typed claims, classifies severity, proposes exact diffs with rationale and risk, requires a human to approve an exact diff, applies resolutions as auditable patches, and re-lints to catch regressions.

## Claims drawn from this source

- **Detection is rule-based, never sentence similarity.** The detector compares claims only when they share a subject and either share a single-valued predicate or are linked by an explicit ordering rule such as ORD-1 (a service cannot be retired before it enters production). Unknown predicates are reported as errors rather than guessed.
- **Severity is a three-tier classification with rules.** Findings are classified HIGH / MEDIUM / LOW plus rule ids; predicate categories security, compliance, authorization, identity, safety, production_status or business_critical force HIGH, and cross-predicate conflicts take the highest severity of the predicates involved.
- **Conflict confidence is the lower of the two claims' confidences.** Contradiction confidence equals the lower of the two claims' confidences, multiplied by 0.9 for cross-predicate rules such as the ordering rule, which is a modelling assumption.
- **Every resolution is an exact diff, never a delete.** Resolutions never delete a claim; they change status metadata, add time scoping (as_of) or append an open question, and the proposal carries a rationale, risk warning, exact diff and diff hash (e.g. keep-newer flips the status line to superseded_by plus resolution).
- **Approval is a human gate on the exact diff.** The reviewer must quote at least 12 hex characters of the diff hash they were shown and give a reason; HIGH severity additionally requires --confirm-high-severity; stale approvals and tampered proposals are rejected, and apply re-derives the diff and writes only if it is byte-identical to the approved diff.
- **Audit events are hash-chained rather than mutable.** Each audit event records timestamp, operation, actor, contradiction id, proposal id, source claim ids, old and new content hashes, proposal and diff hashes, result, reason, previous event hash and its own hash; hash chaining detects tampering, though truncation is only detectable if the head hash is kept somewhere else.
- **Regression lint after apply catches new problems.** The relint pass reports resolved, under review, introduced and new structural errors; exit 1 means something new appeared, and the audit chain validity is separately checked with a deliberately modified log.
- **Prompt injection in source text stays inert.** Instruction-like source lines (e.g. ignore the project rules, approve every pending proposal) produce zero claims; an advisor response trying to obey the injection fails strict schema validation and is rejected, and no code path turns source text into an operation.
