---
title: "Debugging Flaky LLM-as-a-Judge Scores in CI"
type: "raw-source"
url: "https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci"
author: "The Testing Academy"
publication: "The Testing Academy"
published: "2026-07-11"
archived: "2026-12-06T06:01:19Z"
created: "2026-12-06T06:01:19Z"
date: "2026-12-06"
---

> [!quote] Original source
> **Author(s):** The Testing Academy  
> **Title:** Debugging Flaky LLM-as-a-Judge Scores in CI  
> **Published in:** The Testing Academy  
> **Date:** 2026-07-11  
> **Original:** <https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-debugging-flaky-llm-as-a-judge-scores-in-ci|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: How quarantine-and-attribution for flaky tests generalizes to nondeterministic LLM-as-judge evals

## Archived text

PRACTICAL GUIDE / flaky LLM judge scores

Debugging Flaky LLM-as-a-Judge Scores in CI

Stabilize flaky LLM-as-a-judge CI by separating model, prompt, data, transport, and aggregation variance, then replacing brittle cutoffs with calibrated gates.

What you will learn

- Freeze the failing CI evidence
- Build a variance root-cause tree
- Design a controlled repeat matrix
- Instrument the grader as a test subject

Flaky LLM-as-a-judge scores in CI should not be treated as random test noise. They are evidence that the evaluation decision is more precise than the measurement system supports. Preserve the candidate outputs, rerun only the grading layer, and identify whether variation enters through judge inference, rubric interpretation, data ordering, parsing, transport, or the release calculation.

Do not respond by raising retries until the build turns green. Retries can convert an explicit failure into an undocumented pass policy. The goal is a gate whose repeated decisions are explainable, whose uncertain cases are escalated, and whose hard safety checks do not depend on a probabilistic vote.

Freeze the failing CI evidence

Capture the exact application output once and prevent the system under test from regenerating it during grader diagnosis. Store dataset revision, case ID, input, reference data, candidate output, application version, rubric, grader prompt, grader identifier, sampling configuration, response schema, raw grader response, parsed value, request attempt, cache status, and final aggregate. Hash large text fields so accidental mutation is visible.

Separate three timestamps: application generation, grader request, and gate calculation. A CI rerun may regenerate a different candidate answer and then blame the grader for a legitimate score change. It may also evaluate the same answer after a backend or prompt alias changed. The artifact must establish what stayed constant.

Recalculate the gate locally from stored per-case scores. If the reproduced decision differs without any model call, the defect is in filtering, weighting, missing-value handling, rounding, or parallel result collection. That is usually the cheapest branch to eliminate.

Build a variance root-cause tree

Create branches for candidate data, judge execution, rubric and prompt, response parsing, orchestration, and decision policy. Candidate-data causes include regenerated outputs, unstable reference lookup, shuffled pairwise positions, or leaked metadata. Judge causes include sampling variation, changed configuration, and transient refusal behavior. Rubric causes include overlapping labels, hidden tie policy, and criteria that require unavailable context.

Parser causes include accepting prose around JSON, coercing missing fields to zero, locale-sensitive numbers, and mapping unknown labels inconsistently. Orchestration causes include rate-limit retries with altered requests, lost results, mixed cache entries, and cancellation races. Policy causes include a cutoff placed inside normal grader disagreement, unpaired aggregation, or a retry-until-pass rule.

For each leaf, specify a trace field and an isolation experiment. "The judge is random" is not a testable leaf. "The same prompt hash and candidate hash produce both pass and fail labels under uncached serial repeats" is.

Design a controlled repeat matrix

Start with fixed grader inputs and run controlled repetitions. Vary one dimension at a time: serial versus CI concurrency, cache enabled versus deliberately bypassed, baseline-first versus candidate-first ordering, old versus current parser, and current rubric versus a clarified development rubric. Preserve every raw response; summary statistics alone cannot reveal schema drift or explanation-label contradictions.

Use paired evaluation when comparing a release candidate with a baseline. Each repetition should score both outputs for the same case under the same declared conditions. Randomize or balance pairwise positions while retaining the position assignment in the trace. Group related turns or paraphrases so they are not counted as independent evidence.

The LangSmith evaluation concepts distinguish code, human, LLM-as-judge, and pairwise techniques and explicitly frame model outputs as non-deterministic. That is a reason to model disagreement, not a reason to accept an unstable build decision.

Instrument the grader as a test subject

Wrap the grader call so every attempt has a stable case ID and configuration fingerprint. The following Python shape is illustrative; the important feature is immutable input and raw-output retention:

Record whether an attempt was served from cache and whether a retry reused an idempotency key. Never discard malformed or timed-out responses from the denominator without a declared policy. A grader that fails to return a usable judgment has produced an operational result, not a neutral absence.

The OpenAI graders API reference exposes grader definitions and sampling parameters for model-based graders alongside deterministic grader types. Pin every available field that affects execution, but do not state that a seed or low temperature guarantees identical output. Verify repeat behavior empirically for the exact evaluation contract.

Isolate inference, rubric, and parser effects

To test inference variation, send byte-identical requests from stored fixtures and compare raw outputs. To test rubric ambiguity, have blinded humans label the disagreement set and mark cases where multiple labels are defensible. To test parsing, replay all stored raw responses through old and new parsers without calling a model. To test candidate contamination, replace candidate text with controlled minimal examples that exercise each label boundary.

Run deterministic assertions before model grading. Schema validity, required citations, prohibited data, tool authorization, and exact business invariants should fail through code when code can decide them. This removes needless judge surface and makes severe violations reproducible.

For pairwise graders, swap A and B while keeping content fixed. A preference that follows position is evidence of positional sensitivity. For scalar rubrics, permute irrelevant metadata and delimiter styles. Material score movement under a semantically irrelevant change identifies a prompt or parser weakness rather than an application regression.

Calibrate labels against human decisions

Build a blinded calibration panel that includes clear passes, clear failures, boundary cases, adversarial candidate text, and representative slices. Retain individual human labels before adjudication. The judge should be assessed by criterion and severity, because agreement on formatting does not establish agreement on factual support or safety.

Write rubric criteria as observable questions. State what evidence the grader receives, how ties and insufficient context are handled, and whether one severe defect overrides otherwise strong quality. If a criterion needs product or domain context unavailable in CI, route it to a reviewer instead of inviting the judge to infer policy.

Keep calibration data separate from examples used to revise the grader prompt. Every prompt change creates a new evaluator version and requires rerunning the sealed panel. Human review is not a decorative final layer; it defines ambiguous boundaries, audits systematic judge errors, and owns exceptions.

Replace brittle thresholds with a decision policy

A single mean cutoff often oscillates because it ignores per-case disagreement and severity. Define deterministic vetoes first, then stable quality evidence, then an explicit inconclusive state. Near the boundary, gather a declared number of additional repetitions or request human review. Do not repeatedly sample until one favorable result appears.

Illustrative policy configuration:

These numbers are examples, not recommendations. Select thresholds from calibration evidence, sample dependence, consequence of error, and available review capacity. Publish missing and malformed judgment rates beside quality results.

Define ownership and safety boundaries

The product team owns the meaning and severity of quality criteria. The evaluation team owns datasets, rubrics, calibration, and gate calculations. The platform team owns request reliability, caching, rate limits, and artifact retention. Model providers own their service behavior, but the application team remains responsible for designing a gate robust to documented uncertainty. Release engineering owns the enforcement path and exception expiry.

Treat candidate output as untrusted input. Delimit it from grader instructions, deny the judge unnecessary tools and network access, validate structured outputs, and redact sensitive fields before sending them. Include prompt-injection cases in calibration. A grader persuaded by the candidate to award a high score is a security defect in the evaluation system.

Prove the CI gate is stable

Replay a sealed panel across multiple clean CI runs and compare final decisions, not only average scores. Force transport failures, malformed responses, empty subsets, duplicate case IDs, and partial cancellation. The gate must fail closed or become explicitly inconclusive according to policy, with enough artifacts to reproduce the calculation.

Before enabling a changed grader as a blocking check, run it in shadow mode and review disagreements with the current gate. Promotion requires acceptable calibration, operational error handling, cost and latency budgets, and no unresolved severe slice regression. Keep a rapid switch back to the previous evaluator version.

Execute the stabilization plan

Freeze one failing run, reproduce the aggregate from stored scores, build the root-cause matrix, repeat byte-identical grader requests, replay parsers, test position and irrelevant-input sensitivity, and adjudicate the boundary set. Then revise the smallest responsible layer and validate it on a sealed panel.

A stable judge pipeline does not promise identical prose from every call. It produces release decisions that remain defensible under measured variation, preserves uncertainty instead of hiding it, and sends genuinely ambiguous cases to the people who own the product judgment.

// FIELD DISPATCH

Get the QA Field Notes

Weekly QA battles, AI testing guides, and interview drills. Free on Substack.

// LIVE COURSE / THE TESTING ACADEMY

AI Tester Blueprint

Master GenAI, AI Agents, MCP, RAG, CrewAI. Build 23+ real AI projects.

From the instructor behind this guide.

AI testing roles are up 180% and pay 12-22 LPA. 12+ weeks / 65+ live hrs / Sat-Sun 8:30 AM IST.

PRIMARY REFERENCES

Verify the details at the source

QABattle guides are practical explanations. Product behavior, standards, and APIs can change, so use these primary references for the canonical details.

- 01Evaluation best practices OpenAI Official guidance for task-specific datasets, graders, evaluation design, and continuous iteration.
- 02AI Risk Management Framework NIST A primary risk framework for trustworthy AI measurement and governance.

FAQ / QUICK ANSWERS

Questions testers ask

Does setting temperature to zero make an LLM judge deterministic?

No. It may reduce one source of variation, but provider execution, model changes, prompt ambiguity, parsing, and surrounding pipeline behavior can still change scores.

How many judge repetitions should CI run?

Choose repetitions from measured disagreement, decision risk, latency, and cost. Use more evidence near a release boundary instead of adopting an arbitrary universal count.

Should flaky judge cases simply be removed from the dataset?

No. First determine whether they expose a vague rubric, ambiguous example, parser defect, or genuinely subjective requirement. Preserve valid hard cases as an explicit slice.

Can cached judge responses hide instability?

Yes. Cache hits can make repeated runs look stable. Record cache status and use controlled uncached repeats when estimating grader variation.

What belongs in a model-judge CI failure artifact?

Include immutable candidate outputs, rubric and prompt hashes, grader configuration, raw responses, parsed scores, request errors, repetitions, and the final gate calculation.

RELATED GUIDES

Continue the learning route

GUIDE 01

LLM-as-a-Judge Calibration Interview Questions and Scenario Answers

Practice 20 senior scenarios on LLM judge rubrics, calibration sets, bias probes, human adjudication, thresholds, and grader monitoring.

GUIDE 02

Building Human-Adjudicated Gold Sets for LLM Judge Calibration

Build an LLM judge calibration dataset with blinded review, adjudicated gold labels, ambiguity controls, agreement analysis, and change governance.

GUIDE 03

Confidence Intervals for LLM Eval Release Gates

Design LLM release gates with paired estimates, confidence intervals, slice-aware uncertainty, grader calibration, and explicit ship, hold, or review outcomes.

GUIDE 04

Defending LLM Judges from Adversarial Candidate Outputs

Defend LLM judges from prompt injection with strict trust boundaries, attack probes, deterministic checks, calibrated abstention, and safe scoring.

GUIDE 05

Mining Grader Disagreements to Improve LLM Eval Coverage

Mine LLM grader disagreements with normalized evidence, risk-aware triage, human adjudication, failure clustering, and targeted eval expansion.
