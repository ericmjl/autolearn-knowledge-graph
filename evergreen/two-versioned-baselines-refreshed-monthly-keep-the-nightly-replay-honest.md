---
type: "evergreen"
title: "Two versioned baselines, refreshed monthly, keep the nightly replay honest"
created_at: "2026-12-24T23:15:18Z"
updated_at: "2026-12-24T23:15:18Z"
inputs: ["notes-on-monitoring-a-bedrock-pilot-in-production", "a-decayed-golden-set-must-be-re-baselined-before-any-score-can-be-compared"]
provenance_urls: ["https://barkingiguana.com/writing/monitoring-a-bedrock-pilot-in-production/", "https://tianpan.co/blog/2026/04/20/golden-dataset-decay-eval-liability", "https://github.com/aton-of-data/retrieval-eval", "https://tianpan.co/blog/2026/05/07/rag-eval-invalidation-corpus-update-paradox", "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How often should a decayed golden set be re-baselined in practice, and what does the re-baseline actually re-measure against the current distribution?"]
---

# Two versioned baselines, refreshed monthly, keep the nightly replay honest

Agent synthesis

A re-baseline is a cadence with an owner, not an event: a versioned golden set and a versioned input profile, re-measured against a pinned model, refreshed monthly. In [[notes-on-monitoring-a-bedrock-pilot-in-production|the Lodgewise monitoring source]], both artifacts live in S3 with a date on them, so a shift in the numbers is never ambiguous about whether the model moved or the ruler did.

The nightly replay is the mechanism. An EventBridge-scheduled Lambda replays the golden set against the pinned model id, the same eval that gates a merge, so a provider-side drift surfaces even when nothing in the repo changed. The input half reads the day's envelopes and reports category-mix PSI (over 0.2 is meaningful), handoff rate, guardrail rate, embedding-centroid distance, and p95 latency. Alarms split in two: isolation leaks and missed emergencies above zero page, while faithfulness under 0.95, handoff rate outside its band, and PSI over 0.2 warn, and TreatMissingData=breaching turns a silently stopped job into a breach.

Hardening runs through a review queue, not the calendar. Capture routes a random sample, every low-confidence or handed-off case, and every coordinator overturn into an SQS queue; a reviewer's verdict appends the new case to the golden set as a permanent entry, the baseline version ticks forward, and the next scheduled run measures against a tougher bar. The steady-state machine behind the trigger is missing from [[a-decayed-golden-set-must-be-re-baselined-before-any-score-can-be-compared|the decay note]]: the triggers in that note fire once, and a one-off re-baseline does not repeat itself.

Own the cadence: nightly replay, weekly named-owner look at the moving signals (handoff rate, category PSI, guardrail interventions, latency, cost), monthly refresh of the golden set from the review queue and the input profile from a clean window of traffic. The autonomy rung climbs only when the numbers hold across a review period, never on a single good week (see: [[a-decayed-golden-set-must-be-re-baselined-before-any-score-can-be-compared|a decayed golden set is re-baselined before any score can be compared]]).

## Where it comes from

- [[notes-on-monitoring-a-bedrock-pilot-in-production|Monitoring a Bedrock Pilot in Production]]

## What this builds on

- [[a-decayed-golden-set-must-be-re-baselined-before-any-score-can-be-compared|A decayed golden set must be re-baselined before any score can be compared]]
