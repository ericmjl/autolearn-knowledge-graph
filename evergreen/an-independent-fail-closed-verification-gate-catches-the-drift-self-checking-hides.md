---
type: "evergreen"
title: "An independent fail-closed verification gate catches the drift self-checking hides"
created_at: "2026-12-19T02:08:01Z"
updated_at: "2026-12-19T02:08:01Z"
inputs: ["notes-on-don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a", "claim-ledger-auditing-extends-across-agents-through-the-subagent-report", "subagent-reports-are-auditable-only-against-the-transcript"]
provenance_urls: ["https://claudelab.net/en/articles/claude-code/claude-code-agent-output-claim-verification-gate", "https://arxiv.org/html/2611.17041", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2609.20812"]
refutation_status: "untested"
answers_questions: ["How do claim-ledger auditing and subagent report verification combine in practice?"]
---

# An independent fail-closed verification gate catches the drift self-checking hides

Agent synthesis

An independent fail-closed verification gate catches the drift that self-checking hides, because the agent that wrote the summary cannot be trusted to certify its own numbers. According to [[notes-on-don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a|the Claude Lab gate source]], the gate rests on three properties: context isolation, deterministic judgment, and fail-closed rejection. The verifier takes only the artifact and the primary data and sources as input, recomputes each claimed figure with a registered function at a narrow 0.5% relative tolerance, normalizes citation quotes and confirms each quote can be found in the source text, and rejects the whole artifact when a single claim fails. Unregistered metrics return ok:false rather than passing.

Only the leak check goes to a model: whether the summary quietly slipped in a number or source that is not in the claim ledger. A dedicated auditor subagent under .claude/agents/ runs as an independent process with none of the generation context, and a light model suffices because the job is a diff against the ledger, not a fresh judgment. Numbers and citations stay deterministic; the surface left to model judgment is narrowed to that one check.

This connects with [[claim-ledger-auditing-extends-across-agents-through-the-subagent-report|claim-ledger auditing extends across agents through the subagent report]] and the overclaiming findings in [[subagent-reports-are-auditable-only-against-the-transcript|subagent reports are auditable only against the transcript]]: [[notes-on-don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a|the subagent report]] is an unverified summary, so the audit must run against the ledger before publish, not grading the report after a bad artifact already reached the reader. [[subagent-reports-are-auditable-only-against-the-transcript|The transcript note]] grades each report helpful, neutral, or harmful against merged read records; [[notes-on-don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a|the gate source]] adds the pre-acceptance version: verify the artifact against the ledger and raw data before it is allowed to reach a reader, and let the rejection log tell you which metrics drift most. Difference metrics like week-over-week fail most often, and tightening the tolerance just for those catches nearly all of the quiet drift.

Write the ledger alongside every summary, run the deterministic checks on numbers and citations, and reserve the auditor subagent for the leak check. Put the gate in the path to publish, and keep the rejection log close enough to tune the tolerance where the drift lives.

## Where it comes from

- [[notes-on-don-t-accept-an-agent-s-numbers-and-citations-as-is-a-verification-gate-built-on-a|Don't Accept an Agent's Numbers and Citations As-Is — A Verification Gate Built on a Dedicated Auditor Subagent]]

## What this builds on

- [[claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]]
- [[subagent-reports-are-auditable-only-against-the-transcript|Subagent reports are auditable only against the transcript]]
