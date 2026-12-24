---
type: "evergreen"
title: "Flake budgets and variance gates keep the merge gate honest"
created_at: "2026-12-24T02:09:48Z"
updated_at: "2026-12-24T02:09:48Z"
inputs: ["notes-on-your-agent-eval-suite-is-a-coin-flip-treat-it-like-one", "repeated-paired-trials-beat-single-run-release-gates", "fresh-state-bound-receipts-gate-release-not-green-tests"]
provenance_urls: ["https://pnakhat.com/writing/flaky-agent-evals-ci.html", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2607.14890v1"]
refutation_status: "untested"
answers_questions: ["How do paired-trial release gates handle flaky tests, inconclusive slices, and how does the receipt freshness binding scale across multi-file repos?"]
---

# Flake budgets and variance gates keep the merge gate honest

Agent synthesis

A stochastic eval suite earns a merge verdict only when it is gated on measured pass rates and baseline deltas, not on a single green run. The mechanism is sampling: temperature, decoding, tool-choice jitter, and judge-model variance move the same case between pass and fail with no code change, so a hard cut at 0.80 fails clean PRs and passes dirty ones depending on the roll. According to [[notes-on-your-agent-eval-suite-is-a-coin-flip-treat-it-like-one|the flake-budget source]], a suite that gets re-run until green is a slot machine with a merge button.

The controls are concrete. Each gated stochastic case runs N times in one CI job (odd N, 5 or 7 for consequential workflows, 3 as a floor), requires a minimum pass rate with margin (at least 4 of 5), records successes and attempts rather than a boolean after silent retries, and prefers majority or rate over best-of-N. CI may retry infrastructure failures such as a dead runner or a provider 503 before the first token, but never assertion failures on the same commit without an explicit flake counter; the retries belong to the product under test, never to the evaluator. Per-case agreement is then tracked across repeats and builds: a case passing 5/5 on main and 2/5 on the PR is a regression even if one lucky run went green, a case flip-flopping 50/50 on an unchanged commit is a tax, and a spread widening after a prompt edit can signal ambiguous instructions. Unstable cases move to a nightly soak for a rubric fix rather than blocking merges at random, with QA/Quality Engineering owning flake detection, quarantine, and the promotion path back into the gate.

This is the flake-side complement to paired trials and evidence binding. In [[repeated-paired-trials-beat-single-run-release-gates|the paired-trials evergreen]], paired baseline and candidate trials on the same cases and fixtures keep the result an experiment rather than a sample. In [[fresh-state-bound-receipts-gate-release-not-green-tests|the receipts evergreen]], a receipt bound to the tree makes the verdict about the exact code being merged. The combination is pass rates with margin, honest inconclusive inside the noise band, and quarantine instead of retry (see: [[repeated-paired-trials-beat-single-run-release-gates|repeated paired trials beat single-run release gates]]). Stop gating stochastic behavior on one roll; make the merge button earn a rate.

## Where it comes from

- [[notes-on-your-agent-eval-suite-is-a-coin-flip-treat-it-like-one|Your Agent Eval Suite Is a Coin Flip. Treat It Like One.]]

## What this builds on

- [[repeated-paired-trials-beat-single-run-release-gates|Repeated paired trials beat single-run release gates]]
- [[fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]]
