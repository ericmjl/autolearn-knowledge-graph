---
type: "evergreen"
title: "Named human approval gates the promotion of flaky tests back into the merge gate"
created_at: "2026-12-27T21:10:24Z"
updated_at: "2026-12-27T21:10:24Z"
inputs: ["notes-on-quarantine-queues-let-flaky-tests-sneak-back-in-agents-too", "flake-budgets-and-variance-gates-keep-the-merge-gate-honest"]
provenance_urls: ["https://itestbdd.dev/cicd/how-quarantine-queues-let-flaky-tests-re-enter-suites-unreviewed/", "https://pnakhat.com/writing/flaky-agent-evals-ci.html", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://arxiv.org/html/2607.14890v1"]
refutation_status: "untested"
answers_questions: ["How should a flake quarantine path decide when a case is promoted back into the merge gate after a rubric fix?"]
---

# Named human approval gates the promotion of flaky tests back into the merge gate

Agent synthesis

A flaky test re-enters the blocking suite through named human approval and a boring stability check, not through green reruns. The mechanism is the quarantine registry: without a recorded reason, owner, and approval, the queue is a list with no memory. In [[notes-on-quarantine-queues-let-flaky-tests-sneak-back-in-agents-too|the quarantine queue source]], the minimum viable gate requires three parts: a stability window of N consecutive passes over M days, a human approval tied to a named owner, and a CI enforcement check that blocks promotion while the approval stays missing.

A test passing ten times in the quarantine job is not evidence, because the job often runs against a reduced fixture set, a stubbed third-party dependency, or a lower-concurrency runner. The fix is at least one full-suite non-blocking dry run before the test earns blocking status again, the same principle behind canary deployments. This complements the merge-side discipline in [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|the flake-budget evergreen]], which gates on pass rates with margin instead of one roll.

Agents can read the failure history, group the flakes by cause, and propose promotions with evidence: the pass count in full-suite runs since quarantine, the change believed to fix it, and the run links. What they must never do is fill in the approval field. Route registry changes through the owning team with CODEOWNERS, instruct the agents in the repo instruction file to propose but never approve, and fail the build when a bot-authored pull request sets approved_by. A registry without a mandatory owner rots within two sprints; a test quarantined more than 30 days ago with no approval should page the owner's team rather than silently continue.

Treat quarantine as a permanent classification until proven otherwise. Record the reason, owner, and evidence in the manifest, enforce the gate in CI before test collection, and keep promotion a human decision. Track mean time in quarantine by team, since it surfaces services with real instability that no amount of test rewriting fixes (see: [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|flake budgets and variance gates keep the merge gate honest]]).

## Where it comes from

- [[notes-on-quarantine-queues-let-flaky-tests-sneak-back-in-agents-too|Quarantine Queues Let Flaky Tests Sneak Back In, Agents Too]]

## What this builds on

- [[flake-budgets-and-variance-gates-keep-the-merge-gate-honest|Flake budgets and variance gates keep the merge gate honest]]
