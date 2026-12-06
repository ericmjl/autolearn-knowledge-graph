---
type: "source-note"
title: "Notes on: Debugging Flaky LLM-as-a-Judge Scores in CI"
raw: "debugging-flaky-llm-as-a-judge-scores-in-ci"
url: "https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci"
created_at: "2026-12-06T06:01:46Z"
updated_at: "2026-12-06T06:01:46Z"
created: "2026-12-06T06:01:46Z"
date: "2026-12-06"
---
- Archived full text: [[debugging-flaky-llm-as-a-judge-scores-in-ci|Full archived text, with credits]]
- Link: <https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci>

## What it says

A practical guide to stabilizing flaky LLM-as-a-judge scores in CI. The source argues that flaky judge scores are not random test noise but evidence that the evaluation decision is more precise than the measurement system supports. The stabilization recipe freezes the failing CI evidence first, then builds a variance root-cause tree, runs a controlled repeat matrix, instruments the grader as a test subject, isolates inference/rubric/parser effects, calibrates labels against blinded human decisions, and replaces brittle pass/fail cutoffs with a decision policy that defines deterministic vetoes, stable quality evidence, and an explicit inconclusive state routed to human review. It also covers ownership, treating candidate output as untrusted input, and proving the gate stable by replaying a sealed panel across clean CI runs.

## Claims drawn from this source

- **Flaky judge scores signal a decision that is more precise than the measurement system supports.** Such scores are not random test noise. Preserve the candidate outputs, rerun only the grading layer, and identify whether variation enters through judge inference, rubric interpretation, data ordering, parsing, transport, or the release calculation.
- **Freeze the failing CI evidence before diagnosis.** Capture the exact application output once and prevent the system under test from regenerating it during grader diagnosis. Store the dataset revision, case ID, rubric, grader prompt, sampling configuration, raw grader response, parsed value, cache status, and final aggregate, and separate three timestamps: application generation, grader request, and gate calculation.
- **A variance root-cause tree with trace fields and isolation experiments beats a single generic root cause.** Branches cover candidate data, judge execution, rubric and prompt, response parsing, orchestration, and decision policy. Each leaf specifies a trace field and an isolation experiment, so a claim like the judge is random is not a testable leaf, while the same prompt hash and candidate hash producing both pass and fail labels under uncached serial repeats is.
- **Controlled repeat matrices with paired evaluation and cache-bypassing repeats expose the variance source.** Start with fixed grader inputs and vary one dimension at a time: serial versus CI concurrency, cache enabled versus deliberately bypassed, baseline-first versus candidate-first ordering, old versus current parser, and current versus clarified rubric. Cache hits can make repeated runs look stable, so controlled uncached repeats are required to estimate grader variation.
- **Instrument the grader as a test subject with immutable input and raw-output retention.** Wrap every grader call so it has a stable case ID and configuration fingerprint. Record cache status and whether a retry reused an idempotency key, and never discard malformed or timed-out responses from the denominator without a declared policy.
- **Inference, rubric, and parser effects isolate differently and need different tests.** Inference variation is tested with byte-identical requests from stored fixtures, rubric ambiguity with blinded humans labeling the disagreement set, parser effects by replaying stored raw responses through old and new parsers, and positional sensitivity by swapping A and B while keeping content fixed.
- **Calibration requires a blinded panel and human review as a load-bearing layer.** Build a calibration panel with clear passes, clear failures, boundary cases, adversarial candidate text, and representative slices. Human labels are retained before adjudication and the judge is assessed by criterion and severity, because agreement on formatting does not establish agreement on factual support or safety.
- **Single mean cutoffs oscillate and get replaced by a decision policy.** Define deterministic vetoes first, then stable quality evidence, then an explicit inconclusive state. Near the boundary, gather a declared number of additional repetitions or request human review. Do not repeatedly sample until one favorable result appears, and do not assume a temperature of zero guarantees identical output.

## Entities mentioned

- [[Entities/Concept/flaky-judge-scores|flaky judge scores]] (Concept)
- [[Entities/Concept/human-review|human review]] (Concept)
- [[Entities/Concept/random-test-noise|random test noise]] (Concept)
- [[Entities/Concept/single-generic-root-cause|single generic root cause]] (Concept)
- [[Entities/Concept/single-mean-cutoffs|single mean cutoffs]] (Concept)
- [[Entities/Method/blinded-panel|blinded panel]] (Method)
- [[Entities/Method/decision-policy|decision policy]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/stabilization-recipe|stabilization recipe]] (Method)
- [[Entities/Method/variance-root-cause-tree|variance root-cause tree]] (Method)
