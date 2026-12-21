---
type: "evergreen"
title: "A weekly drift cron is the standing floor for a judge audit"
created_at: "2026-12-21T01:17:00Z"
updated_at: "2026-12-21T01:17:00Z"
inputs: ["notes-on-evaluation-framework-implementation-vuihoc-ai", "judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument", "frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest"]
provenance_urls: ["https://vuihoc.ai/case-studies/eval-framework/implementation/", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://metix.ai/research/agent-performance-drift"]
refutation_status: "untested"
answers_questions: ["How do judge bias audits keep pace when providers update models silently, and what does re-running the audit floor cost per cycle?"]
---

# A weekly drift cron is the standing floor for a judge audit

Agent synthesis

A weekly drift cron is the standing floor for a judge audit: a cheap, always-on re-check that catches a judge drifting quietly between the trigger events a calendar cannot see. In [[notes-on-evaluation-framework-implementation-vuihoc-ai|the eval framework source]], the floor is a weekly launchd cron that re-verifies the production judge on a frozen holdout-30-sample subset, then pages on a Telegram P0 alert if accuracy slips by five or more percentage points.

The floor costs one audit pass, not a re-bake. According to [[notes-on-evaluation-framework-implementation-vuihoc-ai|the eval framework source]], every verdict is cached by (sha256 of the finding, case id), so a re-run across prompt iteration loops is free, and a Postgres index on (task, judge, run_type, finished_at) lets the cron pull the last-four-week median in milliseconds. The audit records a 95% bootstrap CI from 1000 resamples and a pairwise Cohen's kappa matrix, so a judge whose accuracy holds on holdout-99 while its correlation with the other judges moves is caught by the kappa, not by the score.

Per [[notes-on-evaluation-framework-implementation-vuihoc-ai|the eval framework source]], the calendar floor is the safety net, not the trigger: it fires whether or not an edit trigger reaches the judge. Per [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|the trigger-based re-audits note]], a calendar check freezes a baseline that silently stops being the right baseline. The two support each other: the trigger owns the suite-wide re-audit when an edit reaches the judge, and the weekly cron keeps that answer honest in the quiet weeks between events. The design-time judge choice and the quarterly re-check of the audit floor come from [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|the judge-bias audit note]]; the weekly cron is the floor that keeps that design-time answer current inside the quarter.

Wire the cron to a frozen holdout subset, alert on a five-point regression, cache verdicts, and let the trigger own the suite-wide re-audit. In [[notes-on-evaluation-framework-implementation-vuihoc-ai|the eval framework source]], the production judge runs at $0.61/mo at audit volume and the final decision stays a one-pass check against the frozen holdout with a tamper-evident log; the weekly floor keeps that decision honest in the weeks between finals. (see: [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|trigger-based re-audits, not calendar re-checks, keep judges honest]])

## Where it comes from

- [[notes-on-evaluation-framework-implementation-vuihoc-ai|Evaluation framework: Implementation | Vuihoc.AI]]

## What this builds on

- [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|Judge bias audits convert a biased oracle into a calibrated instrument]]
- [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Trigger-based re-audits, not calendar re-checks, keep judges honest]]
