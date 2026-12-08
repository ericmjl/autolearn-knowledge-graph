---
type: "evergreen"
title: "Promoting production failures needs frozen evidence and reviewer agreement"
created_at: "2026-12-08T02:09:27Z"
updated_at: "2026-12-08T02:09:27Z"
inputs: ["notes-on-turn-production-ai-agent-failures-into-regression-tests", "eval-suites-stay-honest-when-production-failures-feed-back-into-them"]
provenance_urls: ["https://agnost.ai/blog/production-failures-regression-tests/", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/"]
refutation_status: "untested"
answers_questions: ["How do teams decide what makes a production failure confirmed enough to promote into the offline regression suite?"]
---

# Promoting production failures needs frozen evidence and reviewer agreement

Agent synthesis

Promoting a production failure into the regression suite takes two gates: a frozen, reproducible case and reviewer agreement on the expected behavior before the candidate output is shown. The first gate runs at the loop; the second runs at the case.

In [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|the eval-honesty note]], confirmed failures feed back into the offline dataset: an online score drops or a user complains, you read the failing traces, and the offline run guards against the same failure. In the [[notes-on-turn-production-ai-agent-failures-into-regression-tests|Agnost source]], the case file holds the exact user request, the tool fixture with the retrieved policy version, the expected behavior, the failure type, and the regression split. Mocks validate the expected inputs and fail on unrecognized operations, so a candidate that re-queries the tool cannot pass behind a stale recorded answer. Hold back the related cases during the fix, so a prompt that always answers the right number cannot pass either.

Read together, the two give the promotion rule: the failure earns a place in the suite once it is confirmed, and only when the case is reproducible and agreed. Replay the case against the baseline and the candidate with the same fixture contract, compare case by case rather than on an average, and record which cases changed. Add the confirmed failure permanently with its provenance and redaction record, linked to the production finding and to the pull request that introduced the fix, so the suite grows by confirmed evidence instead of by speculation. Before you trust any promotion, freeze the evidence, hold back the related cases, and have reviewers agree on the expected behavior before the candidate output is shown.

## Where it comes from

- [[notes-on-turn-production-ai-agent-failures-into-regression-tests|Turn Production AI Agent Failures Into Regression Tests]]

## What this builds on

- [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]]
