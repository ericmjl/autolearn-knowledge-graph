---
type: "evergreen"
title: "Refresh eval sets on the traffic cadence and retire the stale slices"
created_at: "2026-12-11T11:09:14Z"
updated_at: "2026-12-11T11:09:14Z"
inputs: ["notes-on-managing-data-quality-for-llm-evals", "a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see"]
provenance_urls: ["https://latitude.so/blog/managing-data-quality-for-llm-evals", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does the shadow set decide which items to retire and how old they get before a cohort slice goes stale?"]
---

# Refresh eval sets on the traffic cadence and retire the stale slices

Agent synthesis

Eval sets decay on the traffic cycle, not the calendar. Monthly or per-sprint refreshes pull new logs, spot new clusters, and retire stale examples, while a frozen golden set stays fixed for release checks and a rolling set tracks recent production.

The retirement triggers and aging rules come from [[notes-on-managing-data-quality-for-llm-evals|the data-quality source]]: weekly Jensen-Shannon embedding checks against a rolling 7-day window of production traces, snapshotted top-k document IDs with BM25 overlap at each refresh, and nightly hashes of the system message and tool schemas. Eval sets older than six months, scores stalled near 90% while user impact does not improve, or a 15-point gap between benchmark results and fresh production cases signal the failure. Hold back 20% of the golden set as a tuning-free holdout so prompt tuning cannot quietly overfit to it.

The construction comes from [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|the sampled shadow-set note]]: a stratified sample of recent production traffic, fresh items each cycle, and an aging window that retires items past it. The synthesis that neither input states alone is the explicit retirement rule: which slices go stale, on what schedule, and on what evidence. Hold the frozen and rolling sets apart, let the gap between them act as the drift alarm, and retire the stale slices instead of carrying a set that no longer measures live traffic.

## Where it comes from

- [[notes-on-managing-data-quality-for-llm-evals|Managing data quality for LLM evals]]

## What this builds on

- [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|A shadow set surfaces drift the green gold set cannot see]]
