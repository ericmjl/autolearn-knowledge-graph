---
type: "source-note"
title: "Notes on: Your Agent Eval Set Is Rotting: Build a Failure-Mining Loop for Google ADK"
raw: "your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk"
url: "https://dev.to/raju_dandigam/your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk-1moc"
created_at: "2026-12-19T18:02:01Z"
updated_at: "2026-12-19T18:02:01Z"
---

# Notes on: Your Agent Eval Set Is Rotting: Build a Failure-Mining Loop for Google ADK

- Source: [[your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk]]
- Link: <https://dev.to/raju_dandigam/your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk-1moc>

## What it says

The author argues that a static eval set rots silently: six months in, new tools, rephrased requests and a 30%-of-traffic fallback leave CI green on twelve stale examples. The fix is a controlled loop, not an automatic data pipe: observed run becomes a bounded FailureCandidate (intent, terminal outcome, first failure role, tool sequence, reason code), candidates are mined across intent, tool role, recovery vs escalation, trajectory shape, version and severity, deduplicated with a trajectory-signature hash (a grouping candidate for human review, never a proof of shared cause), then converted after human review into sanitized synthetic regression cases with provenance and a review clock. The suite also needs retirement rules, suite-health metrics and a tracked promotion funnel (detected, reviewed, accepted, rejected, retired).

## Claims drawn from this source

- **Static eval sets rot silently as production drifts.** Six months later, new tools exist, users phrase requests differently, and a fallback now handles 30% of traffic, yet CI still runs the same twelve examples and reports green.
- **Failures enter the suite through a controlled review boundary.** The loop runs observed run -> candidate -> human review -> sanitization -> eval case -> CI -> release comparison, not an automatic copy of production conversations.
- **Failure candidates are bounded triage records, not raw data.** A FailureCandidate carries candidateId, detectedAt, intent, terminalOutcome, firstFailureRole, toolSequence, reasonCode and a restricted sourceReference, and is not automatically an eval case.
- **Mining patterns, not anecdotes.** Candidates are selected across intent and workflow, tool and failure role, recovery versus escalation, common and rare trajectory shapes, model/prompt/policy/dataset version, and outcome severity, with a sha256 trajectory signature for dedup that stays a grouping candidate for review, not proof of shared cause.
- **Promotion requires a checklist.** The promotion checklist confirms the failure is real rather than an instrumentation defect, finds the smallest reproducible input and state, removes personal and transient data, labels expected tool behavior and outcome, records the long-term coverage reason, and assigns an owner and review date.
- **Eval cases should carry provenance and a review clock.** EvalCaseMetadata stores caseId, promotedFrom, owner, addedAt, reviewAfter, intent and firstFailureRole, so a dashboard can expose coverage by intent, age, failure role and last meaningful failure.
- **Suites need retirement rules and a promotion-funnel metric.** Cases are retired when the feature is gone, the fixture schema is obsolete, cases duplicate an invariant, or the expected behavior is no longer correct; the funnel tracks candidates detected, reviewed, accepted, rejected and retired, and a drop between detection and review signals an ownership problem.
- **Evaluate trajectory, not only the final answer.** Google's Agents CLI distinguishes tool-use quality, multi-turn tool use, trajectory quality, task success and final-response quality; deterministic checks cover stable facts such as absent protected tools, authorization-before-execution and controlled call budgets, while semantic graders handle helpfulness or groundedness.
