---
type: "evergreen"
title: "Monthly gold-set re-scoring turns silent judge drift into an alert event"
created_at: "2026-12-22T23:11:58Z"
updated_at: "2026-12-22T23:11:58Z"
inputs: ["notes-on-llm-as-judge-calibration", "uncalibrated-judges-may-comment-but-must-never-block-the-merge"]
provenance_urls: ["https://eval.qa/learn/llm-judge-calibration", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you detect and recalibrate a judge that silently starts disagreeing with its calibration set in production, and what telemetry triggers the re-run?"]
---

# Monthly gold-set re-scoring turns silent judge drift into an alert event

Agent synthesis

A judge that passes its launch calibration still drifts, and a monthly re-score of a gold-rated validation set turns that drift into three breaches: Spearman below 0.65, bias up 20% month over month, or extreme-case agreement below 80%. The mechanism is a 50-100 example validation set with gold-standard human ratings re-scored every month, tracked on Spearman correlation, rank correlation, agreement on 5-star and 1-star outputs, and bias across response types, with a 0.70 Spearman floor as the healthy reference point.

The alert ladder is concrete. If Spearman drops below 0.65, the fixes are recalibration on newer data, a model swap, a revert to the previous version, or a mathematical correction function when correlation still holds at 0.65 or better. Ensembles of 3-5 diverse judges cancel individual bias: single-judge agreement runs 0.52-0.65 Spearman, three judges give 0.68-0.72, five give 0.71-0.76, and more judges cost 5x for little gain. Position and verbosity bias get measured before the gate trusts any score, with a 20-pair position test and a 50-pair length-matched test catching the bias the aggregate hides.

The mechanism complements [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|the calibration evergreen]]: merge power waits on an agreement-plus-probes gate fired by rubric edits, provider upgrades, and probe regression, and [[notes-on-llm-as-judge-calibration|the eval.qa page]] supplies the fixed-schedule telemetry that catches the drift those event triggers miss. Read together, the two mechanisms cover the same hole from opposite sides: the event-driven gate moves the score when something changes, and the monthly re-score catches what no event ever logged. According to [[notes-on-llm-as-judge-calibration|the eval.qa page]], judge-ensemble disagreement is the disambiguator: high disagreement routes ambiguous examples to human review instead of letting a confident majority pass. (see: [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|judges need calibration against human labels and re-calibration after upgrades]])

Pin the validation set by hash, re-score it monthly, wire the three thresholds into an alert with a rollback plan ready, and keep the ensemble disagreement score visible next to every score.

## Where it comes from

- [[notes-on-llm-as-judge-calibration|LLM-as-Judge Calibration]]

## What this builds on

- [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]]
