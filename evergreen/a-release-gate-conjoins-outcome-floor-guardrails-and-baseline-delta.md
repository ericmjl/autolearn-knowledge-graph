---
type: "evergreen"
title: "A release gate conjoins outcome floor, guardrails, and baseline delta"
created_at: "2026-12-16T14:10:34Z"
updated_at: "2026-12-16T14:15:47Z"
inputs: ["notes-on-encode-your-ai-evaluation-release-gate-in-ci", "capability-evals-climb-regression-suites-hold-the-line"]
provenance_urls: ["https://vectoryai.com/blog/encode-an-evaluation-release-gate-in-ci/", "https://www.anthropic.com/research/demystifying-evals-for-ai-agents", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do capability evals and regression evals interact once capability tasks saturate, and when do teams graduate tasks between the two roles?"]
---

# A release gate conjoins outcome floor, guardrails, and baseline delta

Agent synthesis

A release gate must be a conjunction of rules, not a score. The primary outcome must clear a floor, guardrails must stay under ceilings, operational limits must hold, and no previously passing gated case may flip to fail against a pinned baseline, or the build fails regardless of the headline number.

In [[notes-on-encode-your-ai-evaluation-release-gate-in-ci|the Vectory source]], the conjunction is the enforcement rule: a named gate statistic with a fixed trial count recorded with the result, a capability suite reported while the regression suite is gated, isolated trials so leftover files and caches cannot correlate failures, and a gate written as outcome floor AND every guardrail below its ceiling AND operational limits respected. A rising headline score must never ship an unauthorized action, because average success can mask rare critical failures.

Working the hardening through [[capability-evals-climb-regression-suites-hold-the-line|the capability-to-regression note]], the two layers sit at different points of the same lifecycle. Low-pass capability tasks climb and graduate into the regression suite once they pass consistently, per [[capability-evals-climb-regression-suites-hold-the-line|the capability-to-regression note]], and the decision rule that feeds that path comes from [[notes-on-encode-your-ai-evaluation-release-gate-in-ci|the Vectory source]]: saturated capability cases graduate into the gated regression suite, beginning from 20 to 50 simple tasks drawn from real failures and growing as the agent matures. In [[capability-evals-climb-regression-suites-hold-the-line|the capability-to-regression note]], the lifecycle and saturation are described; the decision rule is what the lifecycle feeds, and a suite that graduates tasks without a conjunction gate converts a rising capability into a green number, not a release control.

The delta half of the gate closes the loop. In [[notes-on-encode-your-ai-evaluation-release-gate-in-ci|the Vectory source]], the baseline is pinned as a tuple (candidate version, dataset version, evaluator set, run config), the gate blocks on any flip from pass to fail, and the first divergence point is surfaced so review starts at the cause. Regression cases captured from confirmed production failures carry input, relevant context, available tools, expected behavior, observed failure, failure category, and the source trace id, with hygiene before promotion: confirm, deduplicate, anonymize, minimize state, run the fix against the case before merging, then retain it permanently. Regression-case hygiene keeps the gate fed with the failures the system actually saw.

Start with 20 to 50 tasks drawn from real failures, write the gate as a conjunction of outcome floor, guardrail ceilings, operational limits, and baseline delta, and graduate capability tasks into the gated regression suite only once they pass consistently across trials.

## Where it comes from

- [[notes-on-encode-your-ai-evaluation-release-gate-in-ci|Encode your AI evaluation release gate in CI]]

## What this builds on

- [[capability-evals-climb-regression-suites-hold-the-line|Capability evals climb; regression suites hold the line]]
