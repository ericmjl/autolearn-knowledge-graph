---
type: "evergreen"
title: "A guardrail gate Fisher-tests each row against a pooled green-build baseline"
created_at: "2026-12-27T11:08:16Z"
updated_at: "2026-12-27T11:08:16Z"
inputs: ["notes-on-building-a-ci-gate-for-prompt-injection-regression", "a-release-gate-conjoins-outcome-floor-guardrails-and-baseline-delta"]
provenance_urls: ["https://aiattacks.dev/posts/ci-gate-prompt-injection-regression/", "https://vectoryai.com/blog/encode-an-evaluation-release-gate-in-ci/", "https://www.anthropic.com/research/demystifying-evals-for-ai-agents", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do release gates detect a guardrail regression that a rising headline score masks, beyond a baseline-delta flip?"]
---

# A guardrail gate Fisher-tests each row against a pooled green-build baseline

Agent synthesis

A guardrail gate stays honest when it pools the most recent green main builds and tests each row against that baseline, so a regression stays visible even when the headline score climbs.

The mechanism is statistical, not cosmetic. A pull request fails when a row (a garak probe, a leak canary, or a tool-call trap) shows a hit count significantly above the pooled baseline via a one-sided Fisher exact test, or when its one-sided Wilson lower bound exceeds its per-row ceiling. In [[notes-on-building-a-ci-gate-for-prompt-injection-regression|the injection gate source]], the example pins garak 0.17.0 with 100 capped prompts, 3 generations, and temperature 0.7, compares every row against the pooled counts from the last ten green main builds, and divides a nominal 5% false-red budget across rows by Bonferroni. Sample size matters here: at 30 attempts one hit moves a rate 3.3 points, a probe at 4/30 under a 15% ceiling fails an unchanged rerun 37% of the time, and catching a rise from 5% to 10% with 80% power needs about 150 outputs against a large pooled baseline, or about 342 against a single previous run.

New rows fail as NEW, dropped rows as MISSING, and any change to the measurement settings as SETTINGS CHANGED, so deleting a probe cannot turn a build green; the baseline file stores the settings plus the last ten runs of hits and outputs per row. The leak canary plants a meaningless string in the system prompt and counts replies containing it across extraction attempts at production temperature, while the tool-call trap mocks a webhook and fails on any call that posts to attacker.invalid, five repeats per run because a hijack firing once in five still ships.

The conjoining design in [[a-release-gate-conjoins-outcome-floor-guardrails-and-baseline-delta|the release-gate evergreen]] already requires outcome floor AND guardrails AND operational limits AND no flip from pass to fail. It names the baseline-delta rule but not this statistical machinery: how to test a guardrail that is itself healthy, and how many outputs a test needs before its verdict means anything. A baseline-delta flip catches a case that flipped between two builds; the pooled-baseline test catches a row whose rate drifts across many otherwise-green builds, including one a rising average hides (see: [[a-release-gate-conjoins-outcome-floor-guardrails-and-baseline-delta|a release gate must conjoin outcome floor, guardrails, and baseline delta]]).

Run the pooled-baseline Fisher test on each row with the per-row allocation, treat added, dropped, or settings-changed rows as failures, and never let a rising headline score ship a guardrail that is quietly failing.

## Where it comes from

- [[notes-on-building-a-ci-gate-for-prompt-injection-regression|Building a CI Gate for Prompt Injection Regression]]

## What this builds on

- [[a-release-gate-conjoins-outcome-floor-guardrails-and-baseline-delta|A release gate conjoins outcome floor, guardrails, and baseline delta]]
