---
type: "evergreen"
title: "Quarantine and attribution turn flaky judge scores into named failure layers"
created_at: "2026-12-06T06:04:54Z"
updated_at: "2026-12-06T06:04:54Z"
inputs: ["notes-on-debugging-flaky-llm-as-a-judge-scores-in-ci", "flaky-test-substrate-poisons-agent-loops-quarantine-and-attribution-precede-the-loop"]
provenance_urls: ["https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci", "https://tianpan.co/blog/2026-07-02-flaky-tests-poison-agent-loops", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["How does quarantine-and-attribution for flaky tests generalize to other nondeterministic substrates, like LLM-as-judge evals?"]
created: "2026-12-06T06:04:54Z"
date: "2026-12-06"
---
Agent synthesis

Quarantine and attribution turn flaky judge scores into named failure layers. Per the flaky-test note, a red test is not ground truth until it is proven environmental: flaky tests are quarantined before an agent sees them, and a failure that passes on identical code gets recorded as an attribution, the machine-readable version of the human shrug. The same logic extends to the eval layer. A flaky LLM-as-judge score is not random noise; it is evidence that the evaluation decision is more precise than the measurement system supports.

The mechanism is decomposition before retries. The team freezes one failing run, stores the candidate output, rubric, grader prompt, sampling configuration, raw response, and final aggregate, and only then builds a variance root-cause tree across candidate data, judge execution, rubric and prompt, parsing, orchestration, and decision policy. Each leaf gets a trace field and an isolation experiment, so a claim like "the judge is random" is replaced by "the same prompt hash and candidate hash produce both pass and fail labels under uncached serial repeats." That is the same move as the flake attribution record: the grader variance log is a per-case environment record.

The repeat matrix and the decision policy close the loop. Byte-identical requests with one dimension varied at a time, cache-bypassing repeats, pairwise A/B swaps, and replayed parsers locate the variance source; blinded human calibration and per-criterion assessment keep the judge honest; and a decision policy with deterministic vetoes, stable evidence, and an explicit inconclusive state replaces the mean cutoff that oscillates inside normal disagreement. Temperature zero shrinks one source of variance without producing identical output, so the team verifies repeat behavior empirically rather than assuming it.

The synthesis is one object: the flaky-test quarantine and the judge variance log are the same discipline applied to the same idea. Both turn a noisy signal into named, attributable, retryable components so the loop or the gate never consumes an unexplained pass. The grader call is the test, and the CI gate is the agent loop that consumes its result (see: flaky test substrate poisons agent loops; quarantine and attribution precede the loop). Gate on the same machine-readable attribution discipline for judges: freeze evidence, decompose the variance, calibrate against blinded humans, and let a policy, not a retry loop, decide pass or fail.

## Where it comes from

- [[notes-on-debugging-flaky-llm-as-a-judge-scores-in-ci|Debugging Flaky LLM-as-a-Judge Scores in CI]]

## What this builds on

- [[flaky-test-substrate-poisons-agent-loops-quarantine-and-attribution-precede-the-loop|Flaky test substrate poisons agent loops; quarantine and attribution precede the loop]]

## Entities mentioned

- [[Entities/Concept/flaky-judge-scores|flaky judge scores]] (Concept)
- [[Entities/Concept/grader-call|grader call]] (Concept)
- [[Entities/Concept/mean-cutoff|mean cutoff]] (Concept)
- [[Entities/Concept/quarantine-and-attribution|quarantine and attribution]] (Concept)
- [[Entities/Method/blinded-human-calibration|blinded human calibration]] (Method)
- [[Entities/Method/cache-bypassing-repeats|cache-bypassing repeats]] (Method)
- [[Entities/Method/ci-gate|CI gate]] (Method)
- [[Entities/Method/decision-policy|decision policy]] (Method)
- [[Entities/Method/decomposition-before-retries|decomposition before retries]] (Method)
- [[Entities/Method/repeat-matrix|repeat matrix]] (Method)
- [[Entities/Method/variance-root-cause-tree|variance root-cause tree]] (Method)
