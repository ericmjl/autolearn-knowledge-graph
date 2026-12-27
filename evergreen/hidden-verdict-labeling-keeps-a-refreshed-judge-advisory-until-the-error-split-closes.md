---
type: "evergreen"
title: "Hidden-verdict labeling keeps a refreshed judge advisory until the error split closes"
created_at: "2026-12-27T02:11:22Z"
updated_at: "2026-12-27T02:11:22Z"
inputs: ["notes-on-judge-calibration-tracely-docs", "a-provider-refresh-re-opens-the-severity-scaled-mcc-pass-line"]
provenance_urls: ["https://doc.tracely-ai.com/product/calibration", "https://scorable.ai/post/ai-evaluation-for-ml-engineers", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does judge re-calibration look like when a model refresh moves the MCC pass line, and which severity levels should be re-checked first?"]
---

# Hidden-verdict labeling keeps a refreshed judge advisory until the error split closes

Agent synthesis

A judge refresh hands the eval a new instrument, so re-calibration starts with human labeling held at advisory, not with a re-run of the same thresholds. In [[notes-on-judge-calibration-tracely-docs|the Tracely calibration docs]], a reviewer picks an evaluator and labels runs pass or fail while the judge's verdict stays hidden, so the verdict cannot sway the call; each label keeps the verdict it was made against, so re-grading later does not rewrite history. The error split is the calibration signal: missing failures make the rubric too coarse and need a more specific failure definition, flagging good runs makes it too strict and needs a named acceptable example, and when both appear the judge must escalate to another level, because a judge that sees one step cannot know how the conversation ended. Until the numbers improve, the evaluator stays advisory.

The cadence and the bar come from [[a-provider-refresh-re-opens-the-severity-scaled-mcc-pass-line|the severity-scaled MCC note]]: a provider refresh re-opens the pass line, and re-measurement runs on every judge-model change with severity-scaled thresholds (critical below 0.7 blocks, high at 0.6, medium at 0.5). Read together, the refresh forces the re-check in two stages. First, run the hidden-verdict labeling loop and read the missing-failure versus flagging-good-runs split, then fix the rubric at the failing level. Second, re-measure MCC against every severity bar, critical severity first, since it is the one that blocks a merge; high and medium gates follow once critical clears. Below ~50 labelled examples, the MCC from that slice stays directional, so the labeling loop's split is a signal to start fixing, not a verdict to ship on.

Pin the judge by snapshot ID, run the labeling loop with the verdict hidden on the critical stratum first, and keep the evaluator advisory until the split closes and the severity bars clear (see: [[a-provider-refresh-re-opens-the-severity-scaled-mcc-pass-line|the refresh re-opens the pass line]]).

## Where it comes from

- [[notes-on-judge-calibration-tracely-docs|Judge calibration — Tracely docs]]

## What this builds on

- [[a-provider-refresh-re-opens-the-severity-scaled-mcc-pass-line|A provider refresh re-opens the severity-scaled MCC pass line]]
