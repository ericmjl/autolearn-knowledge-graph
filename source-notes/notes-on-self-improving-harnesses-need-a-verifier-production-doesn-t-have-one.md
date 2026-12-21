---
type: "source-note"
title: "Notes on: Self-Improving Harnesses Need a Verifier. Production Doesn't Have One."
raw: "self-improving-harnesses-need-a-verifier-production-doesn-t-have-one"
url: "https://selfship.ai/blog/self-improving-harness-production/"
created_at: "2026-12-21T22:05:13Z"
updated_at: "2026-12-21T22:05:13Z"
---

# Notes on: Self-Improving Harnesses Need a Verifier. Production Doesn't Have One.

- Source: [[self-improving-harnesses-need-a-verifier-production-doesn-t-have-one]]
- Link: <https://selfship.ai/blog/self-improving-harness-production/>

## What it says

Selfship argues that the self-improving-harness loop from the research literature (ACE, AHE, Self-Harness, the Darwin Gödel Machine) cannot run as-is in production: research loops evaluate against a benchmark verifier, while a product has users whose evaluation signal is distributed across thousands of conversations and never announces itself as a score. The production version rebuilds the same three organs around evidence: generation becomes deterministic assembly of raw traces into user-level stories, reflection becomes adjudication by a model that quotes evidence and then aggregates by SQL (never by the model), and curation becomes a reviewed pull request with clustered failures, attached evidence, and a post-deploy verification step that confirms the fix moved the resolution rate.

## Claims drawn from this source

- **Every self-improving harness in Weng's survey shares one load-bearing assumption: a function that takes the agent's output and returns a score.** Terminal-Bench has pass/fail task checkers, SWE-bench has unit tests, KernelBench has correctness-plus-speed, and Self-Harness mines verifier-grounded failure patterns. Weng is honest that weak and fuzzy evaluators remain an open boundary.
- **Generation in production is deterministic assembly of traces into user-level stories, not a model.** Raw traces and spans get grouped into what a user would recognize as a unit of work - one person's attempt to get one job done. Session grouping, turn counting, and structural signals like tool errors and loops are deterministic code, not a model.
- **Reflection is adjudication, not scoring.** For each story, a model reads the transcript and answers whether the user got what they came for (resolved, failed, abandoned, looped), quoting evidence from the conversation. A second pass classifies intent against a taxonomy built from actual production demand so the output is a map of intents and failure modes, not a pile of labels. The model judges; it never counts.
- **Weakness mining needs causal evidence, not symptoms.** Self-Harness found two runs can share the same surface error (a timeout, a missing artifact) while having different causal mechanisms. Failure stories get clustered by intent, outcome, failure mode, and dominant friction; the bundle given to the fixing agent includes full transcripts for exemplars plus a contrast sample of resolved stories.
- **Curation in production is a reviewed PR, not a mutation.** The analysis agent works in an ephemeral sandbox with no git write access, no network access, and no credentials. Branch creation, commit, push, and PR creation are done by deterministic orchestration code, and every diff passes guardrails - file allow-lists, secret scans, a second review agent - before a human ever sees it.
- **The verification metric lives outside the loop that proposes fixes.** The fixing agent never sees the scoring function, cannot mark its own homework, and cannot move the number by gaming the judge. The metric - post-deploy resolution rate, computed by deterministic code over new production stories - is measured on real users who do not know the experiment exists. Rejected and failed fixes are logged, not silently retried.
- **Aggregate numbers are computed by SQL, never estimated by a model.** The adjudication model is required to evidence-quote its verdicts, and every story links back to the raw conversations underneath it. Aggregate claims - resolution rates, week-over-week deltas - are computed by SQL over those adjudicated stories, so any number on the dashboard can be drilled down to the exact sessions that produced it.
- **Verification is the part benchmarks get for free.** After a fix deploys, the same measurement runs again on post-deploy conversations - did the resolution rate for that intent, that failure mode, actually move? A fix that merges but does not move the number is a failed experiment, not a win.
