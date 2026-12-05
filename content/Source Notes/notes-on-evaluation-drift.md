---
type: "source-note"
title: "Notes on: Evaluation drift"
raw: "evaluation-drift"
url: "https://arize.com/glossary/evaluation-drift/"
created_at: "2026-11-30T02:01:30Z"
updated_at: "2026-11-30T02:01:30Z"
created: "2026-11-30T02:01:30Z"
date: "2026-11-30"
---
- Archived full text: [[evaluation-drift|Full archived text, with credits]]
- Link: <https://arize.com/glossary/evaluation-drift/>

## What it says

Arize AI explains evaluation drift: when the instrument stops measuring the behavior the team cares about while the system under test may not have changed at all. It distinguishes evaluation drift from data drift and model drift, and shows that the failure mode presents as stable or improving numbers while the product degrades, which is why green dashboards lie. The page lists five concrete causes (stale sets, judge model version changes, rubric and grader shift, label rot, and optimization against the eval), then gives detection methods: frozen replay, human agreement tracking, score-versus-outcome checks, and set-versus-traffic comparison. It recommends a frozen regression suite that rarely changes alongside a rotating set refreshed from recent production records every few weeks.

## Claims drawn from this source

- **Evaluation drift is a loss of measurement validity, not a drop in scores.** Model drift and data drift are changes in inputs or behavior; evaluation drift is the change in validity of the measurement, and it is the only one of the three that corrupts monitoring of the other two.
- **The tell is stable or rising scores with rising complaints.** Evaluation drift shows up as stable or improving numbers while the product degrades, so green dashboards and angrier users coexist. Rising scores are the more dangerous direction, from adaptation to the test, a more lenient judge, stale reference answers, or a relaxed rubric.
- **Five concrete causes.** Set staleness (golden dataset no longer matches live traffic), judge model version changes behind floating aliases, rubric and grader shift (prompt edits and annotator cohort changes), label rot (reference answers expire after policy or corpus changes), and optimization against the eval itself (overfitting or leakage).
- **Pin exact judge versions and record them with every score.** A judge called through a floating alias can change under you with no commit in your repository; even with pinned versions, refusal behavior, decoding defaults, or system prompt handling during SDK upgrades shifts results. Re-run a fixed sample after any provider or SDK change.
- **Frozen replay is the core detection method.** Keep a sample of prepared evaluation inputs and their original scores, re-score them with today's judge and configuration; inputs are identical by construction, so any divergence is the instrument moving.
- **Human agreement tracking is the clearest single signal.** Score a small labeled audit set on a fixed cadence and track agreement between scorer and human labels; a falling agreement rate catches both loss of annotator care and drifting human graders.
- **A panel of judges gives a disagreement rate as a leading indicator.** Running a panel of judges rather than one gives a disagreement rate; a rising one is a leading indicator of a rubric that has become ambiguous.
- **Refresh via a frozen suite plus a rotating set.** Tie refresh cadence to the rate of change in product and traffic, not calendar default: a frozen regression suite that rarely changes to keep historical comparisons valid, plus a rotating set refreshed from recent production records every few weeks. Any policy or corpus change should trigger a review of the affected reference answers immediately.
- **Score against an independent production signal.** Plot eval score alongside escalation rate, retries, or thumbs-down. When quality scores rise while retries, escalations, or thumbs-down also rise, believe the users.

## Entities mentioned

- [[Entities/Concept/data-drift|Data drift]] (Concept)
- [[Entities/Concept/evaluation-drift|evaluation drift]] (Concept)
- [[Entities/Concept/model-drift|Model drift]] (Concept)
- [[Entities/Method/frozen-replay|frozen replay]] (Method)
- [[Entities/Method/human-agreement-tracking|Human agreement tracking]] (Method)
- [[Entities/Organization/arize-ai|Arize AI]] (Organization)
