---
type: "evergreen"
title: "An eval suite that only grows keeps its coverage from rotting backward"
created_at: "2026-12-07T04:04:15Z"
updated_at: "2026-12-07T04:04:15Z"
inputs: ["notes-on-agent-regression-eval-set-the-ratchet-rule-the-provenance-schema-and-the-80-line-lint", "eval-suites-stay-honest-when-production-failures-feed-back-into-them"]
provenance_urls: ["https://fde10x.com/t/agent-regression-eval-set", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/"]
refutation_status: "untested"
answers_questions: ["When production failures feed back into an eval suite, what stops the suite from going stale the moment the fix lands and the failure case disappears from traffic?"]
---

# An eval suite that only grows keeps its coverage from rotting backward

Agent synthesis

An eval suite stays honest when every removal needs a recorded rationale: the set grows on every PR and shrinks only through a ledger, so coverage never silently rots backward. The mechanism is a provenance contract per case, an enumerated deletion ledger, and an 80-line lint wired into the merge gate with CODEOWNERS, so a disappearing case shows up as a blocked commit, not a quiet line in a diff.

According to [[notes-on-agent-regression-eval-set-the-ratchet-rule-the-provenance-schema-and-the-80-line-lint|the ratchet source]], five provenance sources (poc, tail, inc, cust, sec) get ID prefixes and per-source required fields, and the lint diffs case IDs between HEAD and the merge base to refuse any ID that vanishes without a matching cases_removed.yaml row. Removal rationales are enumerated, so a cleanup cannot hide behind the phrase "no longer relevant", and the engineering lead is pulled into the review automatically through CODEOWNERS. A scheduled Monday chart of |cases.yaml| minus |cases_removed.yaml| pages the owner if the curve bends down two weeks running.

In [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|the feedback-loop note]], the suite grows by confirmed production failures, cases promoted only after the trace is read and the fix lands. The two moves are complementary: the loop supplies what to add, and the ratchet guards the set from silent loss of what it already holds. A production failure landing as a confirmed case is only half of honesty; the other half is the case never vanishing without a traceable reason.

Keep the loop and the ledger together: alert, read the trace, add the case with provenance and an incident URL, and let the lint, the ledger, and the CODEOWNERS review gate every deletion.

## Where it comes from

- [[notes-on-agent-regression-eval-set-the-ratchet-rule-the-provenance-schema-and-the-80-line-lint|Agent Regression Eval Set: The Ratchet Rule, the Provenance Schema, and the 80-Line Lint That Stops Your Cases File From Rotting Backward]]

## What this builds on

- [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]]
