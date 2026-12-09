---
type: "evergreen"
title: "A vendor refresh is a pre-registered re-audit trigger, not a new baseline"
created_at: "2026-12-08T14:11:29Z"
updated_at: "2026-12-08T14:11:29Z"
inputs: ["notes-on-did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and", "a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument"]
provenance_urls: ["https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should a team re-calibrate a judge after a vendor refresh without re-running the whole eval corpus, and what is the right rollback threshold?"]
links: [{"to": "judge-validation-is-a-recurring-per-change-gate-not-a-launch-check", "rel": "extends", "why": "A builds on B’s recurring judge-validation gate and adds a vendor-refresh-specific pre-registered re-audit trigger, frozen set, paired re-test, and release rule."}, {"to": "a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic", "rel": "extends", "why": "A builds on B's judge-calibration/refresh concern and adds a pre-registered release rule, frozen paired re-test, and separate average/critical-failure reading."}, {"to": "agent-observability-is-a-lifecycle-not-a-dashboard", "rel": "extends", "why": "A builds on the gate/judge-pinning idea and adds a pre-registered release rule, threshold and paired re-test for vendor refreshes."}, {"to": "frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest", "rel": "extends", "why": "A builds on B’s trigger-based re-audit idea by adding a pre-registered release rule, frozen set, paired re-test, and triage thresholds."}]
---

# A vendor refresh is a pre-registered re-audit trigger, not a new baseline

Agent synthesis

A vendor refresh is a pre-registered re-audit trigger, not a new baseline. According to [[notes-on-did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and|the audit source]], the audit starts before the result lands: freeze a task set drawn from real work, roughly 60% high-frequency scenarios, 25% ambiguous boundary cases, and 15% mandatory correctness or safety gates, and freeze the scoring standard and the judge with it. The release rule is registered before any number moves, naming the smallest meaningful difference, the maximum critical failures, and the rollback trigger. The version number is only a trigger for review, never the evidence.

The audit is a paired re-test on the frozen set, not a fresh evaluation. Per [[notes-on-did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and|the audit source]], repeat calls per task, summarize each task as a majority pass or rate, and compare the same tasks before and after, treating the task as the analytical unit and never the generation. An illustrative retest of 120 frozen tasks, each run three times, shows 78 pass under both versions, 24 old-only, 10 new-only, and 8 fail under both, giving a paired 11.7-point decline with a McNemar p near 0.024 that the pooled average of 85.0% to 73.3% cannot separate from sampling noise. The triage reads average quality and critical failures separately: a clear decline inside the pre-set threshold means a small rollout with a rollback switch, a stable average with rising critical failures stops automated use in those contexts, and a judge conflict pauses the decision and sends it back for rubric recalibration before anything ships.

The pinning discipline comes from [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|the sampled gate note]]: the judge is a new instrument on every vendor refresh, and the gate re-checks it weekly on the same traces. What the pinning discipline leaves open is the release rule, the threshold a moved number is read against. Per [[notes-on-did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and|the audit source]], the frozen set plus the pre-registered rule turns any score delta into an auditable claim with a bounded scope and a named use contract. Read together, the instrument is pinned and the threshold is registered, and a refreshed judge becomes a controlled re-audit instead of a dashboard movement. Pre-register the release rule before the refresh lands, freeze the tasks and the judge, run the paired re-test, and read average and critical failures separately, instead of letting a number move the release.

## Where it comes from

- [[notes-on-did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and|Did an AI Model Upgrade Change Your Research Results? Audit Drift with Frozen Tasks and Paired Retests | WeJot Knowledge Base]]

## What this builds on

- [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|A judge gate must treat a provider refresh as a new instrument]]

## How it relates

- Extends [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]]: A builds on B’s recurring judge-validation gate and adds a vendor-refresh-specific pre-registered re-audit trigger, frozen set, paired re-test, and release rule.
- Extends [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]]: A builds on B's judge-calibration/refresh concern and adds a pre-registered release rule, frozen paired re-test, and separate average/critical-failure reading.
- Extends [[agent-observability-is-a-lifecycle-not-a-dashboard|Agent observability is a lifecycle, not a dashboard]]: A builds on the gate/judge-pinning idea and adds a pre-registered release rule, threshold and paired re-test for vendor refreshes.
- Extends [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Trigger-based re-audits, not calendar re-checks, keep judges honest]]: A builds on B’s trigger-based re-audit idea by adding a pre-registered release rule, frozen set, paired re-test, and triage thresholds.
