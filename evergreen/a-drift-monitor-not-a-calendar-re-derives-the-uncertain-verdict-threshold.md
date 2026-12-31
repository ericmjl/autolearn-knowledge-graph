---
type: "evergreen"
title: "A drift monitor, not a calendar, re-derives the uncertain-verdict threshold"
created_at: "2026-12-31T07:06:40Z"
updated_at: "2026-12-31T07:06:40Z"
inputs: ["notes-on-monitoring-models-in-production-data-drift-and-concept", "a-three-way-uncertain-verdict-routes-the-flagged-tail-and-re-derives-as-traffic-drifts"]
provenance_urls: ["https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift", "https://dev.to/anis_meziani_52aab42304a8/how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide-k7i", "https://alpeshnakrani.com/blog/human-in-the-loop-evaluation/", "https://www.fiddler.ai/blog/human-in-the-loop-evaluation-llm-apps", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does the three-way uncertain verdict threshold (0.7) stay calibrated as traffic drifts, and who re-derives it?"]
---

# A drift monitor, not a calendar, re-derives the uncertain-verdict threshold

Agent synthesis

An uncertain-verdict threshold stays honest only when a drift monitor re-derives it, not when a calendar forces a re-tune.

In [[notes-on-monitoring-models-in-production-data-drift-and-concept|the drift-monitoring source]], four layers monitor a live model: system health, inputs, predictions, and outcomes. The first three give early warning before labels arrive; the fourth measures correctness and arrives late. The source builds PSI, the two-sample Kolmogorov-Smirnov statistic, and a chi-square test from scratch, each comparing a fixed reference window with a sliding current window. On a synthetic payment stream, covariate drift on the amount feature fired the PSI and KS alerts at event 3500 while accuracy held between 0.89 and 0.95, because the label rule did not change.

In [[a-three-way-uncertain-verdict-routes-the-flagged-tail-and-re-derives-as-traffic-drifts|the three-way verdict note]], the verdict threshold is a standing measurement problem: label a sample by hand first, measure accuracy above the threshold rather than only overall, and re-check the uncertain share on every drift alarm. A rising share with scores clustered just below the gate points to a description to rewrite or a threshold to revisit, not a model to change. The limit appears in the drift-monitoring demo: concept drift leaves the inputs untouched, the input monitors stay quiet, and the accuracy monitor catches the fall, from 0.946 to between 0.76 and 0.79, only at event 7500, 1000 events after the change, with 500 of those events from the label delay. A calendar-driven re-tune misses that case.

In [[notes-on-monitoring-models-in-production-data-drift-and-concept|the drift-monitoring source]], the alert policy that makes the re-derivation cheap applies four rules: correct for multiple tests (family alpha of 0.01 across two tests), require an effect size (PSI, D, or Cramér's V above threshold), require persistence after k consecutive drift windows (k = 2 in the demo), and separate dashboard warnings from person-facing alerts, so the alert rate stays useful instead of becoming 60 false alarms a day with 50 features at alpha of 0.05.

Run the input monitors on the features that feed the verdict, measure accuracy above the threshold on a labeled sample, and re-derive the gate from the current window on every drift alarm. When an alarm fires but labels lag, treat the widening uncertain band as the early warning, not a settled loss (see: [[a-three-way-uncertain-verdict-routes-the-flagged-tail-and-re-derives-as-traffic-drifts|a threshold that re-derives as traffic drifts]]).

## Where it comes from

- [[notes-on-monitoring-models-in-production-data-drift-and-concept|Monitoring Models in Production — Data Drift and Concept…]]

## What this builds on

- [[a-three-way-uncertain-verdict-routes-the-flagged-tail-and-re-derives-as-traffic-drifts|A three-way uncertain verdict routes the flagged tail and re-derives as traffic drifts]]
