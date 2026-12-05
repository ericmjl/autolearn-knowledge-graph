---
type: "source-note"
title: "Notes on: Monitoring Judge Drift"
raw: "monitoring-judge-drift"
url: "https://www.shipwithjev.com/blog/judge-drift-monitoring"
created_at: "2026-12-05T17:05:07Z"
updated_at: "2026-12-05T17:05:07Z"
created: "2026-12-05T17:05:07Z"
date: "2026-12-05"
---
- Archived full text: [[monitoring-judge-drift|Full archived text, with credits]]
- Link: <https://www.shipwithjev.com/blog/judge-drift-monitoring>

## What it says

The page sets out how to monitor an LLM verdict pipeline for drift. Verdicts shift because five things move: the inputs, the questions, the hosted model, the adversary, or the upstream data, often while every health check passes. The page ranks the signals that watch for it, explains the frozen canary set that separates model drift from input drift, gives a cheapest-first diagnosis order, and backs a no-auto-correct stance with cost receipts. The point is that drift is a routing problem of signals and a bounded diagnosis, not a dashboard tweak.

## Claims drawn from this source

- **Verdicts shift for five reasons: inputs, questions, model, adversaries, upstream data.** Input drift means the world changed; question drift means someone reworded a question, boundary clause, or label and every rewording is a new instrument; model drift means the hosted model was updated; adversarial drift means senders iterate until messages pass; upstream drift means parsers return empty bodies and the judge rules on garbage.
- **Escalation rate, watched on both edges, is the single most useful signal.** A rising escalation rate means questions and reality diverge. A rate falling toward zero usually means the gate broke, a threshold was edited, or inputs went empty and started producing confident nonsense.
- **Distribution shift, probability shape, input statistics and human-audit agreement all tell you where to look, but only human-audit agreement measures correctness.** The label mix per day is the first alarm and the least specific; probability shape watches the uncertain band and median top-choice probability while labels hold steady; input statistics (length, language, empty-field rate, source mix) spot upstream drift; a weekly sample checked by a human tracks correctness.
- **A frozen canary set settles input drift from model drift in minutes.** A fixed set of a few hundred inputs, never updated, re-run on a schedule with pinned questions. If canary verdicts move while nothing in config changed, the model moved. If the canary holds steady while production shifts, the inputs moved. Distribution signals alone cannot separate the two.
- **The canary can double as a daily accuracy check when seeded from the gold set.** 500 emails classified for 3.5 cents, as reported, so a daily canary of that size is pennies a month. Seed it from the gold set so it carries human labels.
- **The diagnosis order is cheapest first: config, input statistics, canary, concentration, business humans.** Diff the config first (question drift is self-inflicted and fastest to confirm), then input statistics for upstream breakage, then the canary (if it moved with no config change, suspect a model update and check the provider changelog), then whether it is concentrated in one source or segment (adversarial drift clusters), and finally check with the humans who know the business.
- **Do not silently re-tune thresholds to restore last month's verdict mix.** Auto-correcting erases real change along with the drift. Open an incident, decide deliberately, and add the cases that surfaced it to the eval set. Distribution and escalation metrics run daily, the canary daily or weekly, and human-audit agreement weekly.

## Entities mentioned

- [[Entities/Concept/diagnosis-order|diagnosis order]] (Concept)
- [[Entities/Concept/distribution-shift|distribution shift]] (Concept)
- [[Entities/Concept/distribution-signals|Distribution signals]] (Concept)
- [[Entities/Concept/eval-set|eval set]] (Concept)
- [[Entities/Concept/input-drift|input drift]] (Concept)
- [[Entities/Concept/judge-drift|judge drift]] (Concept)
- [[Entities/Concept/model-drift|Model drift]] (Concept)
- [[Entities/Method/frozen-canary-set|Frozen canary set]] (Method)
- [[Entities/Dataset/gold-set|gold set]] (Dataset)
- [[Entities/Metric/escalation-rate|escalation rate]] (Metric)
- [[Entities/Metric/human-audit-agreement|human-audit agreement]] (Metric)
