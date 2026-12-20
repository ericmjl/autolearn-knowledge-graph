---
type: "evergreen"
title: "A provider refresh re-opens the severity-scaled MCC pass line"
created_at: "2026-12-20T12:11:08Z"
updated_at: "2026-12-20T12:11:08Z"
inputs: ["notes-on-ai-evaluation-for-ml-engineers-calibration-judges-as-code-and-failure-mode-driven-test", "a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument"]
provenance_urls: ["https://scorable.ai/post/ai-evaluation-for-ml-engineers", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should a team know when a recorded judge pass line has stopped being honest for a pairing, and who carries the re-record?"]
---

# A provider refresh re-opens the severity-scaled MCC pass line

Agent synthesis

A recorded pass line belongs to one judge-model version, so a provider refresh re-opens the line rather than updating it. In [[notes-on-ai-evaluation-for-ml-engineers-calibration-judges-as-code-and-failure-mode-driven-test|the new source note]], judge calibration drifts with model updates: a new checkpoint from the judge provider can shift alignment overnight, and the recorded MCC no longer describes the judge being graded. The mechanic it prescribes is re-measure MCC on every judge-model change and downgrade gates to advisory until re-calibrated.

The thresholds are severity-scaled. For critical failure modes the gate blocks below MCC 0.7 and monitors below 0.4; high severity gates at 0.6; medium at 0.5, monitor-only below that. The slice is sized by statistical power, not vibes: below ~50 labelled examples MCC is noisy and stays directional, and a small slice may bootstrap a monitor-only evaluator with explicit uncertainty. Versioned prompts, classifier weights, rule definitions, and calibration datasets make any score change inspectable as one of exactly two causes, a candidate change or a judge-change, both hash-pinned.

In [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|the judge-gate note]], the refresh is treated as a new instrument: pin the judge by snapshot ID, run the old pinned judge and the new candidate in parallel on the same dataset, compare per-category agreement, and freeze the disagreeing categories as known drift zones. The re-record mechanics in [[notes-on-ai-evaluation-for-ml-engineers-calibration-judges-as-code-and-failure-mode-driven-test|the new source note]] sit underneath that shape: a severity bar for the MCC, an advisory downgrade on drift, and a power-sized calibration slice. The invariant stays the same: a judge that likes a transcript cannot excuse a ship.

Read together, the two notes tie the pass line to one snapshot, re-measured on refresh and gated by severity. Pin the judge by snapshot ID, run the old and new candidates in parallel, re-measure MCC, and hold the merge gate until the fresh slice clears the severity bar (see: [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|treat a provider refresh as a new instrument]]).

## Where it comes from

- [[notes-on-ai-evaluation-for-ml-engineers-calibration-judges-as-code-and-failure-mode-driven-test|AI Evaluation for ML Engineers: Calibration, Judges as Code, and Failure-Mode Driven Test Design]]

## What this builds on

- [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|A judge gate must treat a provider refresh as a new instrument]]
