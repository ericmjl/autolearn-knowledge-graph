---
type: "source-note"
title: "Notes on: Don't Accept an Agent's Numbers and Citations As-Is — A Verification Gate Built on a Dedicated Auditor Subagent"
raw: "don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a"
url: "https://claudelab.net/en/articles/claude-code/claude-code-agent-output-claim-verification-gate"
created_at: "2026-12-19T02:02:29Z"
updated_at: "2026-12-19T02:02:29Z"
---

# Notes on: Don't Accept an Agent's Numbers and Citations As-Is — A Verification Gate Built on a Dedicated Auditor Subagent

- Source: [[don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a]]
- Link: <https://claudelab.net/en/articles/claude-code/claude-code-agent-output-claim-verification-gate>

## What it says

Masaki Hirokawa of Claude Lab argues that agent-generated summaries must never be trusted because they are self-produced: a pre-acceptance verification gate separates generation from verification with a dedicated auditor subagent, recomputes numbers deterministically from raw data with a narrow relative tolerance, and fail-closed matches citation quotes against the source text. A single failing claim rejects the whole artifact.

## Claims drawn from this source

- **Self-checking defeats verification.** Asking the generating model itself 'Is this correct?' leads it to treat its own numbers as a correct premise, so it overlooks the drift; the verifier must be an independent role, not a continuation of generation.
- **The verifier gets air-gapped input.** The verifier takes only the artifact and the primary data and sources as input; it inherits none of the generation-time reasoning. In Claude Code the auditor is placed under .claude/agents/ and invoked as an independent process that carries none of the generation context.
- **Numbers are recomputed by functions, not by the model.** Each metric registers a function that derives the answer uniquely from raw data, and the model's quoted value is compared against the recomputed figure. The default relative tolerance is narrow at 0.5% so meaningful drift fails; an unregistered metric returns ok:false rather than passing.
- **Citations are verified by quote matching.** The verifier normalizes the quoted text and confirms it actually exists inside the designated source snippet. Quotes under 8 characters are rejected on purpose, since they would hit almost any source by coincidence.
- **The auditor subagent handles only what string checks cannot.** The dedicated auditor checks whether the summary quietly slips in a number or source that is not in the ledger, narrowing the surface left to model judgment; only a light model is needed because it is a diff against the ledger, not a fresh judgment.
- **A fail-closed gate rejects the whole artifact on any single failure.** The gate combines number checks, citation checks, and the leakage audit into one function; a claim that cannot be verified is treated as failing, not as 'probably fine', and publish is only ever called from an artifact that passed verification.
- **Rejection logs identify which metrics drift most.** Difference metrics like week-over-week were the most error-prone in the author's runs; tightening the tolerance just for those metrics caught nearly all of the quiet drift.
