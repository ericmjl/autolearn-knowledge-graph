---
type: "evergreen"
title: "Audit benchmark instructions and graders before trusting scores"
created_at: "2026-11-29T04:01:58Z"
updated_at: "2026-11-29T04:01:58Z"
inputs: ["notes-on-uncovering-errors-in-ai-s-most-popular-benchmarks", "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits"]
provenance_urls: ["https://www.withbeaker.ai/blog/benchmark-defects-before-the-first-rollout", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do you detect grader failures and unstated requirements in public benchmarks, and what does a reliable eval harness do instead?"]
links: [{"to": "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits", "rel": "extends", "why": "A builds on B's warning about headline scores and grader noise by adding a concrete mechanical audit procedure and examples."}]
created: "2026-11-29T04:01:58Z"
date: "2026-11-29"
---
Agent synthesis

A benchmark score is only as trustworthy as the instructions and grading rules behind it, because a grader that misreads the task or a missing check makes a correct agent look failed and wrong agents look fine. Datasets ship as bundled specifications, not verified measurements: Beaker's review found more than 100 flagged instruction and grading errors across five major benchmarks, including an exact-count check that truncates 5.9 to 5, a scheduling task graded entirely on email checks with no verification that the office hours exist, a legal criterion that expects $0 where the source spreadsheet records $8 million, an unstated tie-break that flips a 52.94% result across the 53% threshold, and a task whose instructions define only two of three requested fields. Each error is invisible from the score alone: the headline reads clean while the underlying check is wrong, which is why public scores hide unstated requirements and grader noise (see: public eval headlines hide reliability, grader noise, and single-shot limits). The audit is mechanical rather than aspirational: pull the task instructions, grader, and source records for the subset you trust, and verify each check by running the examples yourself. A wrong answer key makes a correct answer look like an agent failure; a missing check lets unfinished work pass. Before treating any score as a verdict, correct the expected answer, add the missing check, or clarify the instruction, and let the fixed harness, not the vendor's headline, carry the decision.

## Where it comes from

- [[notes-on-uncovering-errors-in-ai-s-most-popular-benchmarks|Uncovering errors in AI’s most popular benchmarks]]

## What this builds on

- [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]

## How it relates

- Extends [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]: A builds on B's warning about headline scores and grader noise by adding a concrete mechanical audit procedure and examples.

## Entities mentioned

- [[Entities/Concept/benchmark-score|benchmark score]] (Concept)
- [[Entities/Concept/fixed-harness|fixed harness]] (Concept)
- [[Entities/Concept/grader-noise|grader noise]] (Concept)
- [[Entities/Concept/grading-rules|grading rules]] (Concept)
- [[Entities/Concept/missing-check|missing check]] (Concept)
- [[Entities/Concept/task-instructions|task instructions]] (Concept)
- [[Entities/Concept/unstated-requirements|unstated requirements]] (Concept)
- [[Entities/Concept/vendor-s-headline|vendor's headline]] (Concept)
- [[Entities/Concept/wrong-answer-key|wrong answer key]] (Concept)
- [[Entities/Method/audit|audit]] (Method)
- [[Entities/Organization/beaker|Beaker]] (Organization)
