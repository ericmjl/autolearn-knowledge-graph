---
type: "source-note"
title: "Notes on: How to build agent evals from traces"
raw: "how-to-build-agent-evals-from-traces"
url: "https://arize.com/resources/agent-evals-from-traces/"
created_at: "2026-12-04T01:05:24Z"
updated_at: "2026-12-04T01:05:24Z"
created: "2026-12-04T01:05:24Z"
date: "2026-12-04"
---
- Archived full text: [[how-to-build-agent-evals-from-traces|Full archived text, with credits]]
- Link: <https://arize.com/resources/agent-evals-from-traces/>

## What it says

Arize's tutorial builds agent evals from traces as a closed loop. It starts with manual trace review and open/axial coding to derive a failure taxonomy, covers the capability-versus-regression split, calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage, and turns confirmed failures into a regression suite. It then moves the same criteria onto sampled live traffic, segments results by workflow, tool, risk level, language, agent version, and failure category, and uses scheduled pattern discovery only after the manual loop is understood.

## Claims drawn from this source

- **Read traces before automating judgment.** Automation written before error analysis tends to measure what is easy to count; trace review tells you what actually matters. A trace records what the agent did; an eval applies a repeatable judgment to that behavior, and the evaluator should operate at the smallest scope that contains the evidence it needs.
- **Open coding then axial coding builds a taxonomy the evidence supports.** Record each trace's failure in plain language without forcing it into a predefined taxonomy, then group related observations into categories. Predefined categories can make you overlook unexpected failures; open coding lets the evidence lead, axial coding turns it into an automate-able taxonomy.
- **Prioritize failures by frequency x severity, plus detectability.** priority is roughly frequency x severity, with a third factor, difficulty of detection, when the failure is hard for users or operators to notice. Start with a failure that matters, appears often enough to measure, and has evidence you can inspect.
- **The same bad final answer has different causes.** Retrieval failure, reasoning failure, grounding failure, scope failure, state-verification failure, and latency/tool failures all produce an identical-looking wrong report; the trace shows the cause and the fix, so output-level evidence misleads.
- **Confirmed production failures graduate into regression cases.** A regression eval protects behavior the agent already performs reliably, and a confirmed production failure often becomes a regression case after the team fixes it. A capability eval can graduate into the regression suite once the behavior is stable; keep the distinction visible in test metadata so teams know which failures block a release.
- **Judges need calibration sets and rerun validation after any change.** Build a calibration set: representative traces, a fixed rubric, 75/25 iteration-versus-holdout split, raw counts alongside rates, and disagreement review. Rerun validation whenever the rubric, judge model or harness, data mappings, or agent behavior changes; a judge validated six months ago on a different agent version is an unvalidated judge.
- **Production evals sample traffic, alert on sustained changes, and promote confirmed failures.** Keep the evaluator definition stable and configure the task, mappings, trigger, and sampling. Code checks run broadly; costlier LLM judges are sampled by risk, volume, and budget. Alert on sustained changes, segment results by workflow, tool, risk level, language, agent version, and failure category, and promote confirmed failures into the regression suite.
- **Failure-only datasets miss regressions in working behavior.** A candidate that fixes every known failure while breaking working behavior is not an improvement; keep passing datasets alongside failure datasets, and keep the dataset and evaluators unchanged across the baseline and candidate experiment so the comparison is attributable.

## Entities mentioned

- [[Entities/Concept/agent-evals|agent evals]] (Concept)
- [[Entities/Concept/predefined-categories|Predefined categories]] (Concept)
- [[Entities/Concept/regression-suite|regression suite]] (Concept)
- [[Entities/Concept/taxonomy|taxonomy]] (Concept)
- [[Entities/Method/axial-coding|axial coding]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/open-coding|open coding]] (Method)
- [[Entities/Method/trace-review|trace review]] (Method)
- [[Entities/Metric/coverage|coverage]] (Metric)
- [[Entities/Metric/precision|precision]] (Metric)
- [[Entities/Metric/recall|recall]] (Metric)
- [[Entities/Organization/arize|Arize]] (Organization)
