---
type: "evergreen"
title: "Per-slice MMD turns a stale-set trigger into a sized refresh"
created_at: "2026-12-07T19:05:59Z"
updated_at: "2026-12-07T19:05:59Z"
inputs: ["notes-on-eval-set-drift-how-to-know-when-your-golden-set-went-stale", "query-novelty-is-the-trigger-to-refresh-a-frozen-canary-set"]
provenance_urls: ["https://dev.to/gabrielanhaia/eval-set-drift-how-to-know-when-your-golden-set-went-stale-p8m", "https://what-is-rag.net/blogs/monitoring-rag-quality-production/", "https://www.shipwithjev.com/blog/judge-drift-monitoring", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["What query-novelty threshold or trigger says a frozen canary set has gone stale, and is there a published way to set it?"]
---

# Per-slice MMD turns a stale-set trigger into a sized refresh

Agent synthesis

Query novelty triggers the refresh; per-slice drift measurement sizes it. The canary answers the drift-mechanics question in minutes, but it cannot say which slice of the traffic has gone stale. The two instruments split the gap: one names the moment to refresh, the other names the scope of the refresh.

According to [[query-novelty-is-the-trigger-to-refresh-a-frozen-canary-set|the novelty note]], the share of live queries unlike anything in the eval set is the one signal that names the mismatch, and the set gets refreshed from logs once novelty climbs. According to [[notes-on-eval-set-drift-how-to-know-when-your-golden-set-went-stale|the drift source]], the shift can be measured per slice with Maximum Mean Discrepancy over sentence embeddings: p below 0.05 with a non-trivial MMD² means the golden set is no longer a fair sample, and slices whose MMD² runs 3 to 5 times above the noise floor get fresh queries, 30 to 50 per slice, appended to the set rather than replacing it.

Neither instrument alone is the whole protocol. Novelty says a set is stale and says nothing about scope, so a single global trigger would over-refresh four slices to fix one: the per-slice numbers separate the slice that moved from the slices still at the noise floor, and a slice with no production samples is dead weight to archive, not to keep scoring against. Append-don't-replace keeps the historical trend line readable, and versioning the set with a six-month-old baseline alongside the current one keeps a regression number you can trust at release time. The canary stays the falsifier of model-versus-input drift (see: [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|a frozen canary settles model drift apart from input drift in minutes]]); the refresh protocol keeps it measuring the live workload it names, and the archived slice stays in quarterly re-runs as a regression canary of its own.

The synthesis: novelty is the canary's smoke alarm and MMD is the diagnosis. Run both on the same schedule, refresh where the drift moved, archive the dead slice, keep the old baseline, and keep the canary narrow on the real serving path so a failure stays loud.

## Where it comes from

- [[notes-on-eval-set-drift-how-to-know-when-your-golden-set-went-stale|Eval Set Drift: How to Know When Your Golden Set Went Stale]]

## What this builds on

- [[query-novelty-is-the-trigger-to-refresh-a-frozen-canary-set|Query novelty is the trigger to refresh a frozen canary set]]
