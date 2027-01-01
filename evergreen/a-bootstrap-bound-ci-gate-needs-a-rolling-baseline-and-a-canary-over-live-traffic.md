---
type: "evergreen"
title: "A bootstrap-bound CI gate needs a rolling baseline and a canary over live traffic"
created_at: "2027-01-01T21:09:59Z"
updated_at: "2027-01-01T21:09:59Z"
inputs: ["notes-on-ci-cd-llm-eval-with-github-actions-2026-workflow", "a-regression-gate-blocks-an-llm-change-only-when-the-paired-drop-clears-a-bootstrap-bound"]
provenance_urls: ["https://futureagi.com/blog/ci-cd-llm-eval-github-actions-2026/", "https://github.com/jdanzig/model-regression-detection", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does a bootstrap-bound regression gate still hold when the change under test is a model swap rather than a prompt tweak, and is the re-validation cadence fast enough to keep up?"]
---

# A bootstrap-bound CI gate needs a rolling baseline and a canary over live traffic

Agent synthesis

A green merge gate can miss production drift for days. A 200-example suite returns 0.91 on suite groundedness while live traffic sits at 0.68 for hours, and a bootstrap-bound gate can pass every PR.

The mechanism behind that gap is the triangle of cheap, fast, and statistically significant: a gate that picks two of three corners becomes theater. In [[notes-on-ci-cd-llm-eval-with-github-actions-2026-workflow|the Future AGI workflow]], cheap and fast come from the deterministic and NLI-backed classifier layers that run on every PR; the frontier judge runs nightly and only on the low-confidence cases, so the cost drops by roughly an order of magnitude without losing signal. Absolute per-rubric floors catch catastrophic drift; the delta gate (Welch's t-test, p below 0.05, effect above a 0.03 noise floor) catches slow drift the floor misses, and a rolling 7-day baseline, refreshed nightly, keeps the gate pointed at what the product produces now.

The canary closes the second half of the story. A team-selected 5 percent sample of production traffic runs the candidate while the rest stays on the incumbent; captured traces score against the incumbent rolling mean on a paired bootstrap CI, and the rollout ramps 5 to 25 to 100 or rolls back. That is the only check that scores the live distribution. Together with [[a-regression-gate-blocks-an-llm-change-only-when-the-paired-drop-clears-a-bootstrap-bound|the bootstrap-bound gate note]], the merge decision comes from a statistical test on a baseline that keeps moving.

Run the gate on every change touching the app, keep the per-route baseline rolling and committed to git, and ramp the canary before trusting any green check.

## Where it comes from

- [[notes-on-ci-cd-llm-eval-with-github-actions-2026-workflow|CI/CD LLM Eval with GitHub Actions: 2026 Workflow]]

## What this builds on

- [[a-regression-gate-blocks-an-llm-change-only-when-the-paired-drop-clears-a-bootstrap-bound|A regression gate blocks an LLM change only when the paired drop clears a bootstrap bound]]
