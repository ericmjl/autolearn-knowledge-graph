---
type: "source-note"
title: "Notes on: Uncovering errors in AI’s most popular benchmarks"
raw: "uncovering-errors-in-ai-s-most-popular-benchmarks"
url: "https://www.withbeaker.ai/blog/benchmark-defects-before-the-first-rollout"
created_at: "2026-11-29T04:01:25Z"
updated_at: "2026-11-29T04:01:25Z"
created: "2026-11-29T04:01:25Z"
date: "2026-11-29"
---
- Archived full text: [[uncovering-errors-in-ai-s-most-popular-benchmarks|Full archived text, with credits]]
- Link: <https://www.withbeaker.ai/blog/benchmark-defects-before-the-first-rollout>

## What it says

Beaker ran a dataset review of five widely used AI benchmarks, comparing task instructions, grading rules, and source files. It found more than 100 flagged errors in instructions and grading, with at least one verified error in each benchmark: a grader that accepts 5.9 as exact match for 5, a scheduling task graded only on email checks, a legal-diligence criterion that expects $0 where the source spreadsheet records $8 million, an unstated tie-break that flips a score across the 53% threshold, and a task whose instructions define only two of three requested fields. According to the article, misleading scores put model selection, ship decisions, and agent tuning on shaky ground; the recommendations are to audit the specific dataset a team uses, check each finding's cited evidence, and decide whether to correct the expected answer, add a missing check, or clarify the instruction.

## Claims drawn from this source

- **Beaker found more than 100 flagged errors in task instructions and grading across five major benchmarks, with at least one verified error in each.** The review compares task instructions, grading rules, and source files, flags mismatches, cites the evidence, and suggests corrections.
- **Agents' Last Exam scores only the JSON file, so correct metrics earn full credit even if the Metabase dashboard is missing.** The task asks for six charts and a heading card plus a JSON file of metrics, but the grader only scores the JSON file.
- **Agents' Last Exam truncates decimals before exact-count comparison, accepting 5.9 when the expected count is 5.** Its exact-count check drops the decimal part before comparing the values.
- **AutomationBench grades a scheduling task with nine email checks and never verifies the office hours actually exist.** The agent must create weekly Calendly office hours for department managers and email their teams; all nine grading checks concern email.
- **Harvey LAB criterion C-233 expects $0 accrual while the source spreadsheet records $8 million for the same claim.** For Prairie's Cascade Air plug-event claim on June 30, 2024, criterion C-233 demands $0 but the Q2 legal-contingency spreadsheet records an $8,000,000 ending accrual; reporting the recorded amount fails as written.
- **An unstated tie-break in Terminal Bench Science flips a constructed report from 52.94% (fail) to 53.07% (pass) against a 53% threshold.** The grader pairing reported dust events with known events uses an extra tie-break rule the instructions never mention; the other two metrics stay the same across the two pairings.
- **A Terminal Bench 2.0 task asks for three report fields but the instructions name and show only two.** Beaker flagged the missing definition; the task instructions do not define the third field.
- **A misleading benchmark score puts model selection, ship decisions, and agent tuning on shaky ground.** A wrong answer key makes a correct answer look like an agent failure; a missing check lets unfinished work pass; either way the score gives an incomplete picture of what the agent did.

## Entities mentioned

- [[Entities/Concept/criterion-c-233|criterion C-233]] (Concept)
- [[Entities/Concept/three-report-fields|three report fields]] (Concept)
- [[Entities/Concept/unstated-tie-break|unstated tie-break]] (Concept)
- [[Entities/Method/exact-count-comparison|exact-count comparison]] (Method)
- [[Entities/Tool/calendly|Calendly]] (Tool)
- [[Entities/Tool/metabase|Metabase]] (Tool)
- [[Entities/Dataset/agents-last-exam|Agents' Last Exam]] (Dataset)
- [[Entities/Dataset/automationbench|AutomationBench]] (Dataset)
- [[Entities/Dataset/harvey-lab|Harvey LAB]] (Dataset)
- [[Entities/Dataset/terminal-bench-science|Terminal Bench Science]] (Dataset)
- [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] (Dataset)
- [[Entities/Organization/beaker|Beaker]] (Organization)
