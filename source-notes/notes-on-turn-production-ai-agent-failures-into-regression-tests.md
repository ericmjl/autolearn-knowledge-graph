---
type: "source-note"
title: "Notes on: Turn Production AI Agent Failures Into Regression Tests"
raw: "turn-production-ai-agent-failures-into-regression-tests"
url: "https://agnost.ai/blog/production-failures-regression-tests/"
created_at: "2026-12-08T02:03:04Z"
updated_at: "2026-12-08T02:03:04Z"
---

# Notes on: Turn Production AI Agent Failures Into Regression Tests

- Source: [[turn-production-ai-agent-failures-into-regression-tests]]
- Link: <https://agnost.ai/blog/production-failures-regression-tests/>

## What it says

Agnost AI lays out the online-to-offline loop for agent evals: save each production failure with the exact evidence the agent had at the time, freeze it as an eval case with the expected behavior written down, replay it against the baseline and a candidate fix with side-effecting tools mocked and healthy controls included, then add the confirmed failure permanently to the regression suite once human reviewers agree on the expected behavior.

## Claims drawn from this source

- **A regression case starts from the failing trace, not the transcript alone.** A transcript is a starting point. A regression case also needs a reproducible environment and an assertion that expresses the failure precisely.
- **Freeze the evidence as it was, never replace it with today's documents.** Save the exact user request and the retrieved policy version; do not quietly replace the source with today's document, because that would test a different situation. For a false refund claim, save the requested order, the authorization state, and the tool outcome.
- **Mocked replay must validate the query, not just return old answers.** Replace payment, email, account deletion, and ticket creation tools with sandbox implementations or recorded responses, and make fixtures validate expected inputs and fail on unrecognized operations. Recorded responses work only when the candidate asks the same meaningful question; a mock that returns the old answer regardless can hide a bug.
- **Compare baseline and candidate case by case, not on an average.** Run both versions on the same dataset and tool contract, saving prompt, model configuration, application commit, evaluator version, and dataset version; report which cases changed, because an average score increase can hide a new severe failure behind gains on easier cases.
- **Hold back related cases even while developing the fix on the original incident.** Use the original incident while developing the fix, but hold back related cases such as a different policy window, a missing policy, and a conflicting-document case, otherwise a prompt that always answers the right number can appear to solve retrieval grounding.
- **Reviewers must agree on expected behavior before seeing candidate output.** Human reviewers should agree on the expected behavior before looking at the candidate output. If the policy itself is ambiguous, mark the case for resolution instead of forcing a misleading pass/fail label.
- **Add the confirmed failure permanently with provenance.** Once reviewers agree on expected behavior, add the case to the regression set with its provenance and redaction record, link it to the production finding and the pull request that introduced the fix, and keep a release-gated critical set separate from the observed distribution.
- **Selection covers incident, similar failures, edge cases, and healthy controls.** Choose cases across four buckets: the exact confirmed incident, semantically similar failures from the same cluster, nearby edge cases with different entities, policy versions or tool outcomes, and healthy controls using the same tools and decision path. Do not select only the most dramatic failures.
